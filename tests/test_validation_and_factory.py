from __future__ import annotations

from src.application.validation import DefaultLawyerFactory
from src.domain.models import StatusAdwokata
from src.infrastructure.repository import InMemoryRegistryRepository


def make_factory() -> DefaultLawyerFactory:
    repo = InMemoryRegistryRepository()
    return DefaultLawyerFactory(registry=repo)


def test_status_mapping_enum() -> None:
    factory = make_factory()
    status = factory._map_status("czynny")  # type: ignore[attr-defined]
    assert status is StatusAdwokata.CZYNNY

    status_unknown = factory._map_status("jakis inny status")  # type: ignore[attr-defined]
    assert status_unknown is StatusAdwokata.NIEZNANY


def test_pydantic_validation_rejects_empty_license() -> None:
    factory = make_factory()
    raw_records = [
        {
            "first_name": "Jan",
            "last_name": "Kowalski",
            "license_no": "",  # niepoprawne
            "status": "czynny",
            "bar_city": "Warszawa",
        }
    ]

    try:
        factory.build_lawyers(raw_records)
    except Exception:
        # Wystarczy, że pydantic podniesie wyjątek walidacyjny.
        return
    assert False, "Pydantic powinien zgłosić błąd walidacji dla pustego numeru legitymacji"


def test_repository_deduplicates_bar_association() -> None:
    repo = InMemoryRegistryRepository()
    factory = DefaultLawyerFactory(registry=repo)

    raw_records = [
        {
            "first_name": "Jan",
            "last_name": "Kowalski",
            "license_no": "123",
            "status": "czynny",
            "bar_city": "Warszawa",
        },
        {
            "first_name": "Anna",
            "last_name": "Nowak",
            "license_no": "124",
            "status": "czynny",
            "bar_city": "Warszawa",
        },
    ]

    lawyers = factory.build_lawyers(raw_records)
    assert len(lawyers) == 2
    assert lawyers[0].izba is lawyers[1].izba
