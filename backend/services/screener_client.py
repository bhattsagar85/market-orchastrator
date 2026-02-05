import httpx
from backend.core.config import SCREENER_BASE_URL

print("🔥 SCREENER_BASE_URL =", repr(SCREENER_BASE_URL))

client = httpx.AsyncClient(timeout=30)

async def list_strategies():
    r = await client.get(f"{SCREENER_BASE_URL}/strategies")
    r.raise_for_status()
    return r.json()

async def run_strategy(strategy_number: int, top_n: int = 10):
    r = await client.post(
        f"{SCREENER_BASE_URL}/run",
        json={
            "strategy_number": strategy_number,
            "top_n": top_n
        }
    )
    r.raise_for_status()
    return r.json()

async def get_portfolio(strategy_number: int):
    r = await client.get(f"{SCREENER_BASE_URL}/portfolio/{strategy_number}")
    r.raise_for_status()
    return r.json()


async def get_portfolio_by_strategy_number(strategy_number: int):
    r = await client.get(
        f"{SCREENER_BASE_URL}/portfolio/latest",
        params={"strategy_number": strategy_number},
    )
    r.raise_for_status()
    return r.json()

async def get_portfolio_analysis(strategy_number: int):
    r = await client.get(
        f"{SCREENER_BASE_URL}/portfolio/analysis",
        params={"strategy_number": strategy_number},
    )
    r.raise_for_status()
    return r.json()
