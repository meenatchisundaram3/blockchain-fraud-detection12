import requests
import logging
from typing import Tuple, Any

logger = logging.getLogger("blockchain.rpc")

class EthereumRPCClient:
    def __init__(self, rpc_url: str = "https://cloudflare-eth.com"):
        self.rpc_url = rpc_url

    def _call_rpc(self, method: str, params: list) -> Any:
        """Helper to make JSON-RPC calls over HTTP."""
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
            "id": 1
        }
        try:
            response = requests.post(self.rpc_url, json=payload, timeout=8)
            if response.status_code == 200:
                result = response.json()
                if "result" in result:
                    return result["result"]
                elif "error" in result:
                    logger.error(f"RPC Error returned from {method}: {result['error']}")
            return None
        except Exception as e:
            logger.error(f"HTTP error calling RPC {method}: {e}")
            return None

    def get_wallet_metrics(self, address: str) -> Tuple[float, int, bool]:
        """
        Fetch balance (in ETH), total transaction count (nonce), and active status.
        Returns (balance_eth, transaction_count, is_successful).
        """
        # Call eth_getBalance
        balance_hex = self._call_rpc("eth_getBalance", [address, "latest"])
        # Call eth_getTransactionCount
        tx_count_hex = self._call_rpc("eth_getTransactionCount", [address, "latest"])

        if balance_hex is not None and tx_count_hex is not None:
            try:
                # Convert hex to integer (Wei) and then to ETH
                balance_wei = int(balance_hex, 16)
                balance_eth = round(balance_wei / 1e18, 4)
                
                # Convert hex to integer
                tx_count = int(tx_count_hex, 16)
                
                return balance_eth, tx_count, True
            except Exception as e:
                logger.error(f"Error parsing hex RPC response: {e}")
        
        return 0.0, 0, False
