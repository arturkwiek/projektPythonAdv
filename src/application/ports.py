from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Optional, Protocol, TypedDict

from src.domain.models import Adwokat


class HttpClient(Protocol):
    async def fetch(self, url: str) -> str:  # pragma: no cover - interface only
        ...


class RawLawyerRecordDict(TypedDict, total=False):
    first_name: str
    last_name: str
    license_no: str
    status: str
    bar_city: str
    firm_name: Optional[str]
    street: Optional[str]
    postal_code: Optional[str]
    city: Optional[str]
    voivodeship: Optional[str]


class Parser(Protocol):
    def parse(self, html: str) -> List[RawLawyerRecordDict]:  # pragma: no cover - interface only
        ...


class RegistryRepository(Protocol):
    def add_lawyer(self, lawyer: Adwokat) -> None:  # pragma: no cover - interface only
        ...

    def list_lawyers(self) -> List[Adwokat]:  # pragma: no cover - interface only
        ...


@dataclass
class CollectResult:
    lawyers: List[Adwokat]


class LawyerFactory(Protocol):
    def build_lawyers(self, raw_records: Iterable[RawLawyerRecordDict]) -> List[Adwokat]:  # pragma: no cover - interface only
        ...
