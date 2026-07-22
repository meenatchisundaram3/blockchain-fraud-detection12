import requests
import logging
import random
import time
from typing import Dict, Any, Optional, List
from app.core.config import settings
from app.services.cache import search_cache

logger = logging.getLogger("blockchain.coingecko")

class CoinGeckoClient:
    def __init__(self, api_key: str = settings.COINGECKO_API_KEY, enabled: bool = False):
        self.api_key = api_key
        self.enabled = enabled
        self.base_url = "https://api.coingecko.com/api/v3"

    def get_token_market_data(self, address: str, platform: str = "ethereum") -> Dict[str, Any]:
        """Fetch market details for a given contract address (name, symbol, volume, liquidity) on a specific platform."""
        if not self.enabled:
            # Mock mode: generate deterministic parameters based on the address
            random.seed(address)
            
            names = ["CyberShield Token", "SafeYield Protocol", "DexOracle Token", "DogeAudit", "AlphaFinance", "RugBuster"]
            symbols = ["SHIELD", "SFY", "DEXO", "DOGEA", "ALPH", "BUSTS"]
            
            idx = random.randint(0, len(names) - 1)
            name = names[idx]
            symbol = symbols[idx]
            decimals = random.choice([9, 18])
            
            liquidity_usd = round(random.uniform(5000.0, 5000000.0), 2)
            volume_24h = round(random.uniform(100.0, liquidity_usd * 0.5), 2)
            holder_count = random.randint(50, 15000)
 
            logger.info(f"CoinGecko Mock Mode: returning data for {address}")
            return {
                "name": name,
                "symbol": symbol,
                "decimals": decimals,
                "liquidity_usd": liquidity_usd,
                "volume_24h": volume_24h,
                "holder_count": holder_count,
            }
 
        try:
            headers = {}
            if self.api_key:
                headers["x-cg-demo-api-key"] = self.api_key
            
            url = f"{self.base_url}/coins/{platform}/contract/{address}"
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                market_data = data.get("market_data", {})
                
                return {
                    "name": data.get("name"),
                    "symbol": data.get("symbol", "").upper(),
                    "decimals": 18,
                    "liquidity_usd": market_data.get("total_value_locked", {}).get("usd") or market_data.get("market_cap", {}).get("usd", 0.0),
                    "volume_24h": market_data.get("total_volume", {}).get("usd", 0.0),
                    "holder_count": 1000
                }
            
            return self._fallback_data(address)
        except Exception as e:
            logger.error(f"Error fetching CoinGecko market data: {e}")
            return self._fallback_data(address)

    def _fallback_data(self, address: str) -> Dict[str, Any]:
        """Provides a safe fallback mock structure when API fails or token is unlisted."""
        return {
            "name": "Audit Target",
            "symbol": "TGT",
            "decimals": 18,
            "liquidity_usd": 12000.0,
            "volume_24h": 5000.0,
            "holder_count": 80
        }

    # --- ADVANCED SEARCH EXTENSIONS ---

    def search_coins(self, query: str) -> Dict[str, Any]:
        """Search CoinGecko directory for matches matching query."""
        cache_key = f"search_{query.lower()}"
        cached = search_cache.get(cache_key)
        if cached:
            return cached

        if not self.enabled:
            # Mock mode: return popular coins list filtered by query
            mock_database = [
                {"id": "bitcoin", "name": "Bitcoin", "symbol": "BTC", "market_cap_rank": 1, "thumb": "https://assets.coingecko.com/coins/images/1/thumb/bitcoin.png"},
                {"id": "ethereum", "name": "Ethereum", "symbol": "ETH", "market_cap_rank": 2, "thumb": "https://assets.coingecko.com/coins/images/279/thumb/ethereum.png"},
                {"id": "solana", "name": "Solana", "symbol": "SOL", "market_cap_rank": 5, "thumb": "https://assets.coingecko.com/coins/images/4128/thumb/solana.png"},
                {"id": "binancecoin", "name": "BNB", "symbol": "BNB", "market_cap_rank": 4, "thumb": "https://assets.coingecko.com/coins/images/825/thumb/bnb-icon2_2x.png"},
                {"id": "pepe", "name": "Pepe", "symbol": "PEPE", "market_cap_rank": 22, "thumb": "https://assets.coingecko.com/coins/images/30283/thumb/pepe.png"},
            ]
            query_lower = query.lower()
            matches = []
            for coin in mock_database:
                if query_lower in coin["name"].lower() or query_lower in coin["symbol"].lower() or query_lower in coin["id"]:
                    matches.append(coin)
            
            res = {"coins": matches}
            search_cache.set(cache_key, res)
            return res

        try:
            headers = {}
            if self.api_key:
                headers["x-cg-demo-api-key"] = self.api_key
            
            response = requests.get(f"{self.base_url}/search?query={query}", headers=headers, timeout=10)
            if response.status_code == 200:
                res = response.json()
                search_cache.set(cache_key, res)
                return res
            return {"coins": []}
        except Exception as e:
            logger.error(f"Error calling CoinGecko search API: {e}")
            return {"coins": []}

    def get_coin_details(self, coin_id: str) -> Dict[str, Any]:
        """Fetch extensive information for a specific coin ID."""
        cache_key = f"details_{coin_id.lower()}"
        cached = search_cache.get(cache_key)
        if cached:
            return cached

        if not self.enabled:
            # Mock mode: return comprehensive details matching requested coin
            random.seed(coin_id)
            
            coin_map = {
                "bitcoin": {"name": "Bitcoin", "symbol": "BTC", "price": 65000.0, "rank": 1, "network": "Bitcoin Network", "addr": "N/A"},
                "ethereum": {"name": "Ethereum", "symbol": "ETH", "price": 3400.0, "rank": 2, "network": "Ethereum Mainnet", "addr": "N/A"},
                "solana": {"name": "Solana", "symbol": "SOL", "price": 140.0, "rank": 5, "network": "Solana Mainnet", "addr": "N/A"},
                "pepe": {"name": "Pepe", "symbol": "PEPE", "price": 0.0000085, "rank": 22, "network": "Ethereum ERC20", "addr": "0x6982508145454ce325ddbe47a25d4ec3d2311933"},
            }
            
            coin = coin_map.get(coin_id.lower(), {
                "name": coin_id.capitalize(),
                "symbol": coin_id[:3].upper(),
                "price": round(random.uniform(0.01, 100.0), 4),
                "rank": random.randint(10, 500),
                "network": "Ethereum ERC20",
                "addr": f"0x{coin_id[:4].lower()}3982508145454ce325ddbe47a25d4ec3d{coin_id[-4:].lower()}"
            })

            pct_changes = {
                "price_change_percentage_1h_in_currency": {"usd": round(random.uniform(-5.0, 5.0), 2)},
                "price_change_percentage_24h_in_currency": {"usd": round(random.uniform(-15.0, 15.0), 2)},
                "price_change_percentage_7d_in_currency": {"usd": round(random.uniform(-30.0, 30.0), 2)},
                "price_change_percentage_30d_in_currency": {"usd": round(random.uniform(-50.0, 50.0), 2)},
                "price_change_percentage_1y_in_currency": {"usd": round(random.uniform(-200.0, 500.0), 2)},
            }

            res = {
                "id": coin_id,
                "name": coin["name"],
                "symbol": coin["symbol"],
                "market_cap_rank": coin["rank"],
                "categories": ["Smart Contract Platform", "Meme Coins", "DeFi"],
                "links": {
                    "homepage": ["https://aegisshield.io"],
                    "whitepaper": "https://aegisshield.io/whitepaper.pdf",
                    "repos_url": {"github": ["https://github.com/frauddetect/aegis"]},
                    "twitter_screen_name": "AegisShieldAI",
                    "telegram_channel_identifier": "AegisShieldPortal",
                    "discord_channel_identifier": "AegisShield",
                    "subreddit_url": "https://www.reddit.com/r/AegisShield"
                },
                "image": {
                    "large": f"https://placehold.co/128x128/1e293b/ffffff?text={coin['symbol']}"
                },
                "asset_platform_id": "ethereum" if coin["network"] != "Bitcoin Network" else None,
                "platforms": {"ethereum": coin["addr"]} if coin["network"] != "Bitcoin Network" else {},
                "market_data": {
                    "current_price": {"usd": coin["price"]},
                    "market_cap": {"usd": coin["price"] * 10000000},
                    "fully_diluted_valuation": {"usd": coin["price"] * 21000000},
                    "total_volume": {"usd": coin["price"] * 500000},
                    "circulating_supply": 10000000.0,
                    "total_supply": 15000000.0,
                    "max_supply": 21000000.0 if coin["symbol"] == "BTC" else None,
                    "ath": {"usd": coin["price"] * 1.5},
                    "atl": {"usd": coin["price"] * 0.1},
                    **pct_changes
                }
            }
            search_cache.set(cache_key, res)
            return res

        try:
            headers = {}
            if self.api_key:
                headers["x-cg-demo-api-key"] = self.api_key
                
            url = f"{self.base_url}/coins/{coin_id}?localization=false&tickers=false&market_data=true&community_data=false&developer_data=false&sparkline=false"
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                res = response.json()
                search_cache.set(cache_key, res)
                return res
            
            # Simple fallback details mapping
            return {"id": coin_id, "name": coin_id.capitalize(), "symbol": coin_id[:3].upper()}
        except Exception as e:
            logger.error(f"Error fetching CoinGecko coin details: {e}")
            return {"id": coin_id, "name": coin_id.capitalize(), "symbol": coin_id[:3].upper()}

    def get_market_chart(self, coin_id: str, days: int) -> Dict[str, Any]:
        """Fetch historical chart entries (price, volume, market cap) for a coin."""
        cache_key = f"chart_{coin_id.lower()}_{days}"
        cached = search_cache.get(cache_key)
        if cached:
            return cached

        if not self.enabled:
            # Mock mode: return random walk price list spanning requested days
            random.seed(coin_id)
            current_time_ms = int(time.time() * 1000)
            day_ms = 24 * 60 * 60 * 1000
            
            start_prices = {"bitcoin": 65000.0, "ethereum": 3400.0, "solana": 140.0}
            base_price = start_prices.get(coin_id.lower(), 10.0)
            
            prices = []
            market_caps = []
            volumes = []
            
            for i in range(days, 0, -1):
                timestamp = current_time_ms - (i * day_ms)
                # Random walk percentage change
                change = random.uniform(-0.04, 0.05)
                base_price = base_price * (1.0 + change)
                
                prices.append([timestamp, base_price])
                market_caps.append([timestamp, base_price * 10000000])
                volumes.append([timestamp, base_price * 500000])

            res = {
                "prices": prices,
                "market_caps": market_caps,
                "total_volumes": volumes
            }
            search_cache.set(cache_key, res)
            return res

        try:
            headers = {}
            if self.api_key:
                headers["x-cg-demo-api-key"] = self.api_key
                
            url = f"{self.base_url}/coins/{coin_id}/market_chart?vs_currency=usd&days={days}"
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                res = response.json()
                search_cache.set(cache_key, res)
                return res
            return {"prices": [], "market_caps": [], "total_volumes": []}
        except Exception as e:
            logger.error(f"Error fetching CoinGecko market chart: {e}")
            return {"prices": [], "market_caps": [], "total_volumes": []}
