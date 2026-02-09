import os

SCREENER_BASE_URL = os.getenv(
    "SCREENER_BASE_URL",
    "http://localhost:8001"
)

FUNDAMENTALS_BASE_URL = os.getenv(
    "FUNDAMENTALS_BASE_URL",
    "http://localhost:8002"
)

CANDLES_BASE_URL = os.getenv(
    "CANDLES_BASE_URL",
    "http://localhost:18000"
)
