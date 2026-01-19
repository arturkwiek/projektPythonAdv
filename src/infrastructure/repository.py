from __future__ import annotations

from typing import Dict, List

from src.application.ports import RegistryRepository
from src.domain.models import Adres, Adwokat, IzbaAdwokacka, Kancelaria


class InMemoryRegistryRepository(RegistryRepository):
    """Proste repozytorium w pamięci, pełniące rolę wzorca Repository."""

    def __init__(self) -> None:
        self._lawyers: List[Adwokat] = []
        self._bars_by_city: Dict[str, IzbaAdwokacka] = {}
        self._firms_by_name_city: Dict[tuple[str, str], Kancelaria] = {}

    def add_lawyer(self, lawyer: Adwokat) -> None:
        self._lawyers.append(lawyer)

    def list_lawyers(self) -> List[Adwokat]:
        return list(self._lawyers)

    def get_or_create_bar(self, city: str, name: str | None = None) -> IzbaAdwokacka:
        if city in self._bars_by_city:
            return self._bars_by_city[city]
        bar = IzbaAdwokacka(city=city, name=name or f"Izba adwokacka w {city}")
        self._bars_by_city[city] = bar
        return bar

    def get_or_create_firm(self, name: str, address: Adres) -> Kancelaria:
        key = (name, address.city)
        if key in self._firms_by_name_city:
            return self._firms_by_name_city[key]
        firm = Kancelaria(name=name, address=address)
        self._firms_by_name_city[key] = firm
        return firm
