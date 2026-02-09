import httpx
from backend.core.config import CANDLES_BASE_URL

client = httpx.AsyncClient(timeout=30)


async def get_candles(symbol: str, timeframe: str, start: str, end: str):
    r = await client.get(
        f"{CANDLES_BASE_URL}/candles/",
        params={
            "symbol": symbol,
            "timeframe": timeframe,
            "start": start,
            "end": end,
        },
    )
    r.raise_for_status()
    return r.json()
