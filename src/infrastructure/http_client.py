from __future__ import annotations

from typing import Any

import httpx

from src.application.ports import HttpClient


class HttpxAsyncClient(HttpClient):
    """Adapter na httpx.AsyncClient.

    Wydzielony jako osobna klasa, żeby spełnić wzorzec Adapter
    i umożliwić proste mockowanie w testach.
    """

    def __init__(self, **client_kwargs: Any) -> None:
        self._client_kwargs = client_kwargs

    async def fetch(self, url: str) -> str:
        async with httpx.AsyncClient(**self._client_kwargs) as client:
            response = await client.get(url)
            response.raise_for_status()
            return response.text
