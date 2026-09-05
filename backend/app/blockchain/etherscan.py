import requests
import logging
from typing import Dict, Any, Optional
from app.core.config import settings

logger = logging.getLogger("blockchain.etherscan")

class EtherscanClient:
    def __init__(self, api_key: str = settings.ETHERSCAN_API_KEY, enabled: bool = False):
        self.api_key = api_key
        self.enabled = enabled
        self.base_url = "https://api.etherscan.io/api"

    def is_contract_verified(self, address: str) -> bool:
        """Check if the contract source code is verified on Etherscan."""
        if not self.enabled or not self.api_key:
            # Mock mode: return True for even-ending addresses, False for odd-ending addresses
            logger.info(f"Etherscan Mock Mode: checking verification status for {address}")
            return int(address[-1], 16) % 2 == 0

        try:
            params = {
                "module": "contract",
                "action": "getsourcecode",
                "address": address,
                "apikey": self.api_key
            }
            response = requests.get(self.base_url, params=params, timeout=10)
            data = response.json()
            if data.get("status") == "1" and len(data.get("result", [])) > 0:
                source_code = data["result"][0].get("SourceCode", "")
                return len(source_code) > 0
            return False
        except Exception as e:
            logger.error(f"Error checking Etherscan verification status: {e}")
            return False

    def get_contract_details(self, address: str) -> Dict[str, Any]:
        """Fetch general contract metrics (mocked or live)."""
        # In a real environment, this scans creator transactions and creation blocks.
        # Here we provide representative mock blockchain statistics for local dev.
        import random
        random.seed(address)
        
        token_age = random.randint(1, 365)
        is_renounced = random.choice([True, False])
        top_holder_pct = round(random.uniform(10.0, 90.0), 1)
        dev_holdings_pct = round(random.uniform(0.0, top_holder_pct * 0.8), 1)
        liquidity_locked = random.uniform(0.0, 100.0)
        
        # If lock pct is high, simulate locked liquidity
        is_locked = liquidity_locked > 50.0
        locked_pct = round(liquidity_locked, 1) if is_locked else 0.0

        return {
            "token_age_days": token_age,
            "is_renounced_ownership": is_renounced,
            "top_holders_pct": top_holder_pct,
            "developer_holdings_pct": dev_holdings_pct,
            "liquidity_locked_pct": locked_pct,
            "developer_wallet": f"0x{address[2:6].lower()}7d8b54d5dc17e0aadc383d2db43b0a0d{address[-4:].lower()}",
            "wallet_distribution_entropy": round(random.uniform(1.5, 9.5), 2),
            "buy_sell_ratio": round(random.uniform(0.5, 5.0), 2),
            "tx_count_24h": random.randint(10, 5000),
            "transfer_tax_pct": round(random.uniform(0.0, 15.0), 1) if is_locked else round(random.uniform(15.0, 90.0), 1),
            "is_proxy_contract": random.choice([True, False]) if not is_renounced else False,
            "honeypot_flag": True if not is_locked and dev_holdings_pct > 40.0 else False
        }
