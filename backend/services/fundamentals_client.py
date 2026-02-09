import httpx
from backend.core.config import FUNDAMENTALS_BASE_URL

client = httpx.AsyncClient(timeout=30)

async def get_fundamentals(ticker: str):
    r = await client.get(f"{FUNDAMENTALS_BASE_URL}/fundamentals/{ticker}")
    r.raise_for_status()
    return r.json()

async def get_investor_presentations(symbol: str, limit: int = 50, offset: int = 0):
    r = await client.get(
        f"{FUNDAMENTALS_BASE_URL}/investor-presentations",
        params={"symbol": symbol, "limit": limit, "offset": offset},
    )
    r.raise_for_status()
    return r.json()
