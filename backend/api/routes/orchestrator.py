from fastapi import APIRouter
from backend.services import screener_client, fundamentals_client, candles_client
from backend.services import symbols_lookup

router = APIRouter(prefix="/orchestrator", tags=["Orchestrator"])

@router.get("/strategies")
async def discover_strategies():
    return await screener_client.list_strategies()

@router.post("/run")
async def run_strategy(strategy_number: int, top_n: int = 10):
    return await screener_client.run_strategy(strategy_number, top_n)

# ✅ ONLY query-based portfolio endpoint
@router.get("/portfolio/latest")
async def get_portfolio_latest(strategy_number: int):
    return await screener_client.get_portfolio_by_strategy_number(strategy_number)

@router.get("/portfolio/analysis")
async def get_portfolio_analysis(strategy_number: int):
    return await screener_client.get_portfolio_analysis(strategy_number)

@router.get("/fundamentals/{ticker}")
async def get_fundamentals(ticker: str):
    return await fundamentals_client.get_fundamentals(ticker)

@router.get("/investor-presentations")
async def get_investor_presentations(symbol: str, limit: int = 50, offset: int = 0):
    return await fundamentals_client.get_investor_presentations(symbol, limit, offset)

@router.get("/candles")
async def get_candles(symbol: str, timeframe: str, start: str, end: str):
    return await candles_client.get_candles(symbol, timeframe, start, end)


@router.get("/symbols")
async def search_symbols(query: str, limit: int = 10):
    return symbols_lookup.search_symbols(query=query, limit=limit)
