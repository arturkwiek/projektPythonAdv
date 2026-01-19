from __future__ import annotations

import asyncio
import sys
from typing import Sequence

from src.application.use_cases import CollectLawyersUseCase
from src.application.validation import DefaultLawyerFactory
from src.infrastructure.http_client import HttpxAsyncClient
from src.infrastructure.parser import RejestrHtmlParser
from src.infrastructure.repository import InMemoryRegistryRepository


async def _run_for_cities(cities: Sequence[str]) -> None:
    if not cities:
        print("Użycie: python -m src.main MIASTO [MIASTO2 ...]")
        return

    http_client = HttpxAsyncClient(timeout=10.0)
    parser = RejestrHtmlParser()
    repo = InMemoryRegistryRepository()
    factory = DefaultLawyerFactory(registry=repo)

    use_case = CollectLawyersUseCase(
        http_client=http_client,
        parser=parser,
        repository=repo,
        factory=factory,
    )

    result = await use_case.run(list(cities))

    print(f"Pobrano {len(result.lawyers)} adwokatów:")
    for lawyer in result.lawyers:
        kancelaria = f", kancelaria: {lawyer.kancelaria.name}" if lawyer.kancelaria else ""
        print(
            f"- {lawyer.first_name} {lawyer.last_name} "
            f"(leg. {lawyer.license_no}), izba: {lawyer.izba.city}{kancelaria}, "
            f"status: {lawyer.status.value}"
        )


def main(argv: Sequence[str] | None = None) -> None:
    if argv is None:
        argv = sys.argv[1:]
    asyncio.run(_run_for_cities(argv))


if __name__ == "__main__":  # pragma: no cover - ręczny start
    main()
