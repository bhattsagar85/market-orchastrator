import httpx
from backend.core.config import FUNDAMENTALS_BASE_URL

client = httpx.AsyncClient(timeout=30)

async def get_fundamentals(ticker: str):
    r = await client.get(f"{FUNDAMENTALS_BASE_URL}/fundamentals/{ticker}")
    r.raise_for_status()
    return r.json()
