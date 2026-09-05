from fastapi import APIRouter
from app.api.v1 import auth, dashboard, tokens, wallets, reports, admin, search, alerts, tasks

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
api_router.include_router(tokens.router, prefix="/tokens", tags=["Token Analysis"])
api_router.include_router(wallets.router, prefix="/wallets", tags=["Wallet Analysis"])
api_router.include_router(reports.router, prefix="/reports", tags=["Reports"])
api_router.include_router(admin.router, prefix="/admin", tags=["Admin Panel"])
api_router.include_router(search.router, prefix="/search", tags=["Global Search"])
api_router.include_router(alerts.router, prefix="/alerts", tags=["Watchlist Alerts"])
api_router.include_router(tasks.router, prefix="/tasks", tags=["Background Tasks"])
