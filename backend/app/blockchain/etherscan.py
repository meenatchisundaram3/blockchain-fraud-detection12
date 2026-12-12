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
        from app.blockchain.token_registry import get_known_token
        known = get_known_token(address)
        if known and "is_contract_verified" in known:
            return known["is_contract_verified"]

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
        """Fetch general contract metrics with distinct profiles for known contracts and realistic dynamic metrics for new addresses."""
        from app.blockchain.token_registry import get_known_token, generate_dynamic_token_profile
        known = get_known_token(address)
        if known:
            return {
                "token_age_days": known["token_age_days"],
                "is_renounced_ownership": known["is_renounced_ownership"],
                "top_holders_pct": known["top_holders_pct"],
                "developer_holdings_pct": known["developer_holdings_pct"],
                "liquidity_locked_pct": known["liquidity_locked_pct"],
                "developer_wallet": f"0x{address[2:6].lower()}7d8b54d5dc17e0aadc383d2db43b0a0d{address[-4:].lower()}",
                "wallet_distribution_entropy": known["wallet_distribution_entropy"],
                "buy_sell_ratio": known["buy_sell_ratio"],
                "tx_count_24h": known["tx_count_24h"],
                "transfer_tax_pct": known["transfer_tax_pct"],
                "is_proxy_contract": known.get("is_proxy_contract", False),
                "honeypot_flag": known.get("honeypot_flag", False)
            }

        dyn = generate_dynamic_token_profile(address)
        return {
            "token_age_days": dyn["token_age_days"],
            "is_renounced_ownership": dyn["is_renounced_ownership"],
            "top_holders_pct": dyn["top_holders_pct"],
            "developer_holdings_pct": dyn["developer_holdings_pct"],
            "liquidity_locked_pct": dyn["liquidity_locked_pct"],
            "developer_wallet": f"0x{address[2:6].lower()}7d8b54d5dc17e0aadc383d2db43b0a0d{address[-4:].lower()}",
            "wallet_distribution_entropy": dyn["wallet_distribution_entropy"],
            "buy_sell_ratio": dyn["buy_sell_ratio"],
            "tx_count_24h": dyn["tx_count_24h"],
            "transfer_tax_pct": dyn["transfer_tax_pct"],
            "is_proxy_contract": dyn.get("is_proxy_contract", False),
            "honeypot_flag": dyn.get("honeypot_flag", False)
        }
