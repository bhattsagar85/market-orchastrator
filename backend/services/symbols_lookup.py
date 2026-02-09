from __future__ import annotations

import csv
from functools import lru_cache
from pathlib import Path
from typing import List, Dict, Any


ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT_DIR / "data" / "bse_nse_map.csv"


@lru_cache(maxsize=1)
def _load_symbols() -> List[Dict[str, Any]]:
    if not DATA_PATH.exists():
        return []

    entries: List[Dict[str, Any]] = []
    with DATA_PATH.open(newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            symbol = (row.get("nse_symbol") or "").strip()
            bse_name = (row.get("bse_company_name") or "").strip()
            nse_name = (row.get("nse_company_name") or "").strip()
            name = nse_name or bse_name

            if not symbol or not name:
                continue

            entries.append(
                {
                    "symbol": symbol,
                    "name": name,
                    "isin": (row.get("isin") or "").strip(),
                    "scrip_code": (row.get("scrip_code") or "").strip(),
                    "symbol_lower": symbol.lower(),
                    "name_lower": name.lower(),
                }
            )
    return entries


def search_symbols(query: str, limit: int = 10) -> List[Dict[str, str]]:
    trimmed = query.strip().lower()
    if not trimmed:
        return []

    matches = []
    for item in _load_symbols():
        symbol = item["symbol_lower"]
        name = item["name_lower"]

        if symbol.startswith(trimmed):
            score = 0
        elif name.startswith(trimmed):
            score = 1
        elif trimmed in symbol or trimmed in name:
            score = 2
        else:
            continue

        matches.append((score, item))

    matches.sort(key=lambda entry: (entry[0], entry[1]["symbol"]))

    results: List[Dict[str, str]] = []
    for _, item in matches[: max(limit, 1)]:
        results.append(
            {
                "symbol": item["symbol"],
                "name": item["name"],
                "isin": item["isin"],
                "scrip_code": item["scrip_code"],
            }
        )

    return results