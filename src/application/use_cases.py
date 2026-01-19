from __future__ import annotations

import asyncio
from dataclasses import dataclass
from typing import Iterable, List, Sequence

from src.application.ports import CollectResult, HttpClient, LawyerFactory, Parser, RegistryRepository


BASE_URL = "https://www.rejestradwokatow.pl/adwokat"  # dokumentacyjne, do ewentualnego rozwinięcia


@dataclass
class CollectLawyersUseCase:
    http_client: HttpClient
    parser: Parser
    repository: RegistryRepository
    factory: LawyerFactory

    async def run(self, cities: Sequence[str]) -> CollectResult:
        tasks = [self._process_city(city) for city in cities]
        await asyncio.gather(*tasks)
        return CollectResult(lawyers=self.repository.list_lawyers())

    async def _process_city(self, city: str) -> None:
        url = self._build_url_for_city(city)
        html = await self.http_client.fetch(url)
        raw_records = self.parser.parse(html)
        lawyers = self.factory.build_lawyers(raw_records)
        for lawyer in lawyers:
            self.repository.add_lawyer(lawyer)

    def _build_url_for_city(self, city: str) -> str:
        # W realnym projekcie tutaj byłoby kodowanie parametrów zapytania.
        return f"{BASE_URL}?miejscowosc={city}"
