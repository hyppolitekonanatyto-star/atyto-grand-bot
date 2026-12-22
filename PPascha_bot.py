import os
import time
import httpx
from typing import Any, Optional
from telegram import Update
from telegram.ext import ContextTypes

# Configuration requise
API_SPORTS_KEY = os.getenv("API_SPORTS_KEY")
API_SPORTS_BASE_URL = "https://v3.football.api-sports.io"
CACHE_TTL_SECONDS = 300

_api_cache: dict[str, tuple[float, Any]] = {}

async def fetch_api_sports(
    endpoint: str,
    params: Optional[dict[str, Any]] = None,
    ttl: int = CACHE_TTL_SECONDS,
) -> dict[str, Any]:
    sorted_params = tuple(sorted((params or {}).items()))
    cache_key = f"{endpoint}:{sorted_params}"
    now = time.monotonic()

    if cache_key in _api_cache:
        expires_at, cached_data = _api_cache[cache_key]
        if now < expires_at:
            return cached_data

    headers = {"x-apisports-key": API_SPORTS_KEY}
    url = f"{API_SPORTS_BASE_URL}/{endpoint.lstrip('/')}"

    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()

        if not data.get("errors"):
            _api_cache[cache_key] = (now + ttl, data)

    return data
