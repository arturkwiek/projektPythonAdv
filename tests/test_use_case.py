from __future__ import annotations

import asyncio
from typing import List

from src.application.ports import CollectResult, HttpClient, LawyerFactory, Parser, RawLawyerRecordDict
from src.application.use_cases import CollectLawyersUseCase
from src.domain.models import Adwokat, IzbaAdwokacka, StatusAdwokata
from src.infrastructure.repository import InMemoryRegistryRepository


class DummyHttpClient(HttpClient):
    def __init__(self, html_by_url: dict[str, str]) -> None:
        self._html_by_url = html_by_url

    async def fetch(self, url: str) -> str:
        return self._html_by_url[url]


class DummyParser(Parser):
    def __init__(self, records: List[RawLawyerRecordDict]) -> None:
        self._records = records

    def parse(self, html: str) -> List[RawLawyerRecordDict]:  # type: ignore[override]
        return list(self._records)


class DummyFactory(LawyerFactory):
    def build_lawyers(self, raw_records: List[RawLawyerRecordDict]) -> List[Adwokat]:
        bar = IzbaAdwokacka(city="Warszawa", name="Izba w Warszawie")
        return [
            Adwokat(
                first_name=r["first_name"],
                last_name=r["last_name"],
                license_no=r["license_no"],
                status=StatusAdwokata.CZYNNY,
                izba=bar,
            )
            for r in raw_records
        ]


def test_use_case_collects_from_multiple_cities_async() -> None:
    html_by_url = {
        "https://www.rejestradwokatow.pl/adwokat?miejscowosc=Warszawa": "<html></html>",
        "https://www.rejestradwokatow.pl/adwokat?miejscowosc=Krakow": "<html></html>",
    }

    http_client = DummyHttpClient(html_by_url=html_by_url)
    parser = DummyParser(
        records=[
            {
                "first_name": "Jan",
                "last_name": "Kowalski",
                "license_no": "123",
                "status": "czynny",
                "bar_city": "Warszawa",
            }
        ]
    )
    repo = InMemoryRegistryRepository()
    factory = DummyFactory()

    use_case = CollectLawyersUseCase(
        http_client=http_client,
        parser=parser,
        repository=repo,
        factory=factory,
    )

    result: CollectResult = asyncio.run(use_case.run(["Warszawa", "Krakow"]))

    assert len(result.lawyers) == 2
    assert all(l.status is StatusAdwokata.CZYNNY for l in result.lawyers)
