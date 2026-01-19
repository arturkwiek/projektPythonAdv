from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class StatusAdwokata(Enum):
    CZYNNY = "czynny"
    NIECZYNNY = "nieczynny"
    ZAWIESZONY = "zawieszony"
    SKRESLONY = "skreslony"
    NIEZNANY = "nieznany"


@dataclass(frozen=True, slots=True)
class IzbaAdwokacka:
    city: str
    name: str


@dataclass(frozen=True, slots=True)
class Adres:
    street: str
    postal_code: str
    city: str
    voivodeship: Optional[str] = None


@dataclass(frozen=True, slots=True)
class Kancelaria:
    name: str
    address: Adres


@dataclass(frozen=True, slots=True)
class Adwokat:
    first_name: str
    last_name: str
    license_no: str
    status: StatusAdwokata
    izba: IzbaAdwokacka
    kancelaria: Optional[Kancelaria] = None
