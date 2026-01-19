from __future__ import annotations

from typing import Iterable, List, Optional

from pydantic import constr
from pydantic.dataclasses import dataclass as pydantic_dataclass

from src.application.ports import LawyerFactory, RawLawyerRecordDict
from src.domain.models import Adres, Adwokat, IzbaAdwokacka, Kancelaria, StatusAdwokata
from src.infrastructure.repository import InMemoryRegistryRepository


@pydantic_dataclass
class RawLawyerRecord:
    first_name: str
    last_name: str
    # Wymagamy niepustego numeru legitymacji.
    license_no: constr(min_length=1)
    status: str
    bar_city: str
    firm_name: Optional[str] = None
    street: Optional[str] = None
    postal_code: Optional[str] = None
    city: Optional[str] = None
    voivodeship: Optional[str] = None


class DefaultLawyerFactory(LawyerFactory):
    """Factory budująca encje domenowe z walidowanych rekordów."""

    def __init__(self, registry: InMemoryRegistryRepository) -> None:
        self._registry = registry

    def build_lawyers(self, raw_records: Iterable[RawLawyerRecordDict]) -> List[Adwokat]:
        lawyers: List[Adwokat] = []
        for raw in raw_records:
            validated = RawLawyerRecord(**raw)
            status = self._map_status(validated.status)
            bar = self._registry.get_or_create_bar(city=validated.bar_city)

            address = None
            if validated.street and validated.postal_code and validated.city:
                address = Adres(
                    street=validated.street,
                    postal_code=validated.postal_code,
                    city=validated.city,
                    voivodeship=validated.voivodeship,
                )

            firm = None
            if validated.firm_name and address is not None:
                firm = self._registry.get_or_create_firm(
                    name=validated.firm_name,
                    address=address,
                )

            lawyer = Adwokat(
                first_name=validated.first_name,
                last_name=validated.last_name,
                license_no=validated.license_no,
                status=status,
                izba=bar,
                kancelaria=firm,
            )
            lawyers.append(lawyer)
        return lawyers

    def _map_status(self, raw_status: str) -> StatusAdwokata:
        normalized = raw_status.strip().lower()
        for status in StatusAdwokata:
            if status.value == normalized:
                return status
        return StatusAdwokata.NIEZNANY
