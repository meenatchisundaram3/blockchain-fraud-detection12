import requests
import logging
from typing import Dict, Any, List, Optional
from app.core.config import settings

logger = logging.getLogger("blockchain.coinranking")

class CoinrankingClient:
    def __init__(self, api_key: str = settings.COINRANKING_API_KEY, enabled: bool = True):
        self.api_key = api_key
        self.enabled = enabled
        self.base_url = "https://api.coinranking.com/v2"

    def _get_headers(self) -> Dict[str, str]:
        headers = {}
        if self.api_key:
            headers["x-access-token"] = self.api_key
        return headers

    def search_coins(self, query: str) -> List[Dict[str, Any]]:
        """Search Coinranking for matches."""
        if not self.enabled:
            return []
        try:
            url = f"{self.base_url}/coins"
            params = {"search": query}
            response = requests.get(url, params=params, headers=self._get_headers(), timeout=10)
            if response.status_code == 200:
                data = response.json()
                coins = data.get("data", {}).get("coins", [])
                return coins
            return []
        except Exception as e:
            logger.error(f"Error searching coins on Coinranking: {e}")
            return []

    def get_coin_details(self, uuid: str) -> Optional[Dict[str, Any]]:
        """Fetch coin details by UUID."""
        if not self.enabled:
            return None
        try:
            url = f"{self.base_url}/coin/{uuid}"
            response = requests.get(url, headers=self._get_headers(), timeout=10)
            if response.status_code == 200:
                return response.json().get("data", {}).get("coin")
            return None
        except Exception as e:
            logger.error(f"Error fetching coin details on Coinranking: {e}")
            return None

    def get_coin_history(self, uuid: str, time_period: str = "30d") -> List[List[Any]]:
        """Fetch historical price points. Returns a list of [timestamp_ms, price]."""
        if not self.enabled:
            return []
        try:
            url = f"{self.base_url}/coin/{uuid}/history"
            params = {"timePeriod": time_period}
            response = requests.get(url, params=params, headers=self._get_headers(), timeout=10)
            if response.status_code == 200:
                history_data = response.json().get("data", {}).get("history", [])
                # Convert to [timestamp_ms, price] structure compatible with Recharts (ascending order)
                chart_points = []
                for pt in history_data:
                    ts = pt.get("timestamp")
                    price_str = pt.get("price")
                    if ts and price_str:
                        # Coinranking provides timestamps in seconds, UI expects ms
                        chart_points.append([ts * 1000, float(price_str)])
                # Coinranking returns descending order, reverse it to ascending for charts
                chart_points.reverse()
                return chart_points
            return []
        except Exception as e:
            logger.error(f"Error fetching price history on Coinranking: {e}")
            return []
