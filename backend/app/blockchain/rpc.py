import requests
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Tuple, Dict, Any, List, Optional
from app.services.cache import search_cache

logger = logging.getLogger("blockchain.rpc")

SUPPORTED_CHAINS = [
    {
        "id": "bsc",
        "name": "BNB Smart Chain",
        "symbol": "BNB",
        "rpcs": [
            "https://bsc-dataseed.binance.org/",
            "https://bsc.publicnode.com",
            "https://1rpc.io/bnb"
        ]
    },
    {
        "id": "ethereum",
        "name": "Ethereum Mainnet",
        "symbol": "ETH",
        "rpcs": [
            "https://ethereum-rpc.publicnode.com",
            "https://1rpc.io/eth",
            "https://cloudflare-eth.com"
        ]
    },
    {
        "id": "polygon",
        "name": "Polygon Mainnet",
        "symbol": "POL",
        "rpcs": [
            "https://polygon.publicnode.com",
            "https://polygon-rpc.com",
            "https://1rpc.io/matic"
        ]
    },
    {
        "id": "arbitrum",
        "name": "Arbitrum One",
        "symbol": "ETH",
        "rpcs": [
            "https://arb1.arbitrum.io/rpc",
            "https://arbitrum.publicnode.com"
        ]
    },
    {
        "id": "base",
        "name": "Base Mainnet",
        "symbol": "ETH",
        "rpcs": [
            "https://mainnet.base.org",
            "https://base.publicnode.com"
        ]
    }
]

class EthereumRPCClient:
    def __init__(self):
        self.chains = SUPPORTED_CHAINS
        self.session = requests.Session()
        adapter = requests.adapters.HTTPAdapter(pool_connections=20, pool_maxsize=20, max_retries=1)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

    def _call_rpc_with_failover(self, rpc_urls: List[str], method: str, params: list, timeout: float = 1.8) -> Any:
        """Attempt RPC call across list of redundant node URLs with fast timeout."""
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
            "id": 1
        }
        for url in rpc_urls:
            try:
                response = self.session.post(url, json=payload, timeout=timeout)
                if response.status_code == 200:
                    result = response.json()
                    if "result" in result and result["result"] is not None:
                        return result["result"]
            except Exception:
                continue
        return None

    def get_contract_bytecode(self, address: str) -> Tuple[Optional[str], Optional[str]]:
        """
        Fetch compiled smart contract runtime bytecode across all supported EVM chains concurrently.
        Returns: Tuple of (bytecode_hex, deployed_chain_name)
        """
        cache_key = f"contract_bytecode_{address.lower()}"
        cached = search_cache.get(cache_key)
        if cached:
            return cached

        def check_chain_bytecode(chain: dict) -> Tuple[Optional[str], Optional[str]]:
            code = self._call_rpc_with_failover(chain["rpcs"], "eth_getCode", [address, "latest"], timeout=1.8)
            if code and code != "0x" and len(code) > 2:
                return code, chain["name"]
            return None, None

        # Execute concurrent checks across all 5 chains
        with ThreadPoolExecutor(max_workers=5) as executor:
            future_to_chain = {executor.submit(check_chain_bytecode, c): c for c in self.chains}
            for future in as_completed(future_to_chain):
                try:
                    code, chain_name = future.result()
                    if code:
                        logger.info(f"Smart Contract Bytecode Detected for {address} on {chain_name} ({len(code)//2} bytes)")
                        search_cache.set(cache_key, (code, chain_name), ttl=300)
                        return code, chain_name
                except Exception:
                    continue

        return None, None

    def check_is_contract_deployed(self, address: str) -> Tuple[bool, Optional[str]]:
        """
        Verify if the given address contains compiled smart contract bytecode via eth_getCode.
        Returns: Tuple of (is_contract, deployed_chain_name)
        """
        bytecode, chain_name = self.get_contract_bytecode(address)
        return (bytecode is not None), chain_name

    def _query_single_chain_wallet(self, chain: dict, address: str) -> dict:
        """Scan balance and transaction count for a single chain in parallel."""
        bal_hex = self._call_rpc_with_failover(chain["rpcs"], "eth_getBalance", [address, "latest"], timeout=1.8)
        tx_hex = self._call_rpc_with_failover(chain["rpcs"], "eth_getTransactionCount", [address, "latest"], timeout=1.8)

        balance = 0.0
        tx_count = 0
        is_active = False

        if bal_hex is not None and bal_hex != "0x":
            try:
                balance = round(int(bal_hex, 16) / 1e18, 6)
            except Exception:
                balance = 0.0

        if tx_hex is not None and tx_hex != "0x":
            try:
                tx_count = int(tx_hex, 16)
            except Exception:
                tx_count = 0

        if tx_count > 0 or balance > 0:
            is_active = True

        return {
            "chain_id": chain["id"],
            "chain_name": chain["name"],
            "symbol": chain["symbol"],
            "balance": balance,
            "tx_count": tx_count,
            "is_active": is_active
        }

    def get_wallet_metrics(self, address: str) -> Dict[str, Any]:
        """
        Scan wallet balance and transaction count across all supported EVM blockchains concurrently.
        Returns aggregate metrics, primary chain, and chain breakdown with sub-second execution.
        """
        cache_key = f"wallet_metrics_{address.lower()}"
        cached = search_cache.get(cache_key)
        if cached:
            return cached

        chain_results = []
        total_txs = 0
        primary_chain = None
        max_activity_score = -1

        # Execute concurrent queries across all 5 EVM chains in parallel
        with ThreadPoolExecutor(max_workers=5) as executor:
            future_to_chain = {executor.submit(self._query_single_chain_wallet, c, address): c for c in self.chains}
            for future in as_completed(future_to_chain):
                try:
                    c_data = future.result()
                    chain_results.append(c_data)
                    total_txs += c_data["tx_count"]

                    activity_score = (c_data["tx_count"] * 100) + (10 if c_data["balance"] > 0 else 0)
                    if activity_score > max_activity_score:
                        max_activity_score = activity_score
                        primary_chain = c_data
                except Exception as e:
                    logger.warning(f"Failed query for wallet chain: {e}")

        # Fallback default if all nodes are offline or zero-activity address
        if not primary_chain or max_activity_score <= 0:
            primary_chain = chain_results[0] if chain_results else {
                "chain_id": "ethereum",
                "chain_name": "Ethereum Mainnet",
                "symbol": "ETH",
                "balance": 0.0,
                "tx_count": 0,
                "is_active": False
            }

        res = {
            "primary_chain": primary_chain,
            "total_tx_count": total_txs,
            "chain_breakdown": chain_results,
            "success": True
        }
        search_cache.set(cache_key, res, ttl=120)
        logger.info(f"Parallel Wallet Scan for {address}: Primary={primary_chain['chain_name']}, Total Txs={total_txs}")
        return res
