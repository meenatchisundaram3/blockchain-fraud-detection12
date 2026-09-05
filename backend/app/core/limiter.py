from slowapi import Limiter
from slowapi.util import get_remote_address

# Dedicated Limiter instance to avoid circular imports across API routers
limiter = Limiter(key_func=get_remote_address, default_limits=["200/minute"])
