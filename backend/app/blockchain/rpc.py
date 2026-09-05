import requests
import logging
from typing import Tuple, Dict, Any, List, Optional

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
            "https://eth.blockrazor.xyz"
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

    def _call_rpc_with_failover(self, rpc_urls: List[str], method: str, params: list) -> Any:
        """Attempt RPC call across list of redundant node URLs."""
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
            "id": 1
        }
        for url in rpc_urls:
            try:
                response = requests.post(url, json=payload, timeout=4)
                if response.status_code == 200:
                    result = response.json()
                    if "result" in result and result["result"] is not None:
                        return result["result"]
            except Exception:
                continue
        return None

    def check_is_contract_deployed(self, address: str) -> Tuple[bool, Optional[str]]:
        """
        Verify if the given address contains compiled smart contract bytecode via eth_getCode.
        Returns: Tuple of (is_contract, deployed_chain_name)
        """
        for chain in self.chains:
            code = self._call_rpc_with_failover(chain["rpcs"], "eth_getCode", [address, "latest"])
            if code and code != "0x" and len(code) > 2:
                logger.info(f"Smart Contract Bytecode Detected for {address} on {chain['name']}")
                return True, chain["name"]
        return False, None

    def get_wallet_metrics(self, address: str) -> Dict[str, Any]:
        """
        Scan wallet balance and transaction count across all supported EVM blockchains.
        Returns aggregate metrics, primary chain, and chain breakdown.
        """
        chain_results = []
        total_txs = 0
        primary_chain = None
        max_activity_score = -1

        for chain in self.chains:
            bal_hex = self._call_rpc_with_failover(chain["rpcs"], "eth_getBalance", [address, "latest"])
            tx_hex = self._call_rpc_with_failover(chain["rpcs"], "eth_getTransactionCount", [address, "latest"])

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
                total_txs += tx_count

            chain_data = {
                "chain_id": chain["id"],
                "chain_name": chain["name"],
                "symbol": chain["symbol"],
                "balance": balance,
                "tx_count": tx_count,
                "is_active": is_active
            }
            chain_results.append(chain_data)

            # Determine primary active chain (prioritizing transaction activity and balance)
            activity_score = (tx_count * 100) + (10 if balance > 0 else 0)
            if activity_score > max_activity_score:
                max_activity_score = activity_score
                primary_chain = chain_data

        if not primary_chain or max_activity_score <= 0:
            primary_chain = chain_results[0] if chain_results else {
                "chain_id": "ethereum",
                "chain_name": "Ethereum Mainnet",
                "symbol": "ETH",
                "balance": 0.0,
                "tx_count": 0,
                "is_active": False
            }

        logger.info(f"Multi-Chain Wallet Scan for {address}: Primary={primary_chain['chain_name']}, Total Txs={total_txs}")

        return {
            "primary_chain": primary_chain,
            "total_tx_count": total_txs,
            "chain_breakdown": chain_results,
            "success": True
        }
