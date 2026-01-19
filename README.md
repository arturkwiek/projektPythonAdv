# Projekt: Rejestr adwokatów (async + dataclasses)

## Architektura

- **Domain (src/domain/models.py)**: dataclasses (`frozen=True, slots=True`) dla encji:
  - Adwokat, IzbaAdwokacka, Kancelaria, Adres, StatusAdwokata (Enum).
- **Application (src/application)**:
  - ports.py – interfejsy `HttpClient`, `Parser`, `RegistryRepository`, `LawyerFactory` (SOLID: DIP, Ports & Adapters).
  - use_cases.py – `CollectLawyersUseCase`: async przepływ `pobierz → sparsuj → zwaliduj → zbuduj relacje → zwróć kolekcje`.
  - validation.py – walidacja danych wejściowych przez `pydantic.dataclasses` + mapowanie na modele domenowe.
- **Infrastructure (src/infrastructure)**:
  - http_client.py – adapter `HttpxAsyncClient` (async, httpx).
  - parser.py – `RejestrHtmlParser` (Strategy) do parsowania HTML.
  - repository.py – `InMemoryRegistryRepository` (Repository) z deduplikacją izb/kancelarii.

## Diagram klas (opis tekstowy)

**Domain**
- Adwokat
  - first_name, last_name, license_no, status: StatusAdwokata
  - izba: IzbaAdwokacka
  - kancelaria: Kancelaria | None
- IzbaAdwokacka
  - city, name
- Kancelaria
  - name, address: Adres
- Adres
  - street, postal_code, city, voivodeship | None
- StatusAdwokata (Enum)

**Application (porty + use-case)**
- HttpClient (Protocol) – fetch(url) -> str
- Parser (Protocol) – parse(html) -> list[RawLawyerRecordDict]
- RegistryRepository (Protocol) – add_lawyer(Adwokat), list_lawyers() -> list[Adwokat]
- LawyerFactory (Protocol) – build_lawyers(iterable[RawLawyerRecordDict]) -> list[Adwokat]
- CollectLawyersUseCase
  - zależy od: HttpClient, Parser, RegistryRepository, LawyerFactory

**Infrastructure (implementacje portów)**
- HttpxAsyncClient implements HttpClient
- RejestrHtmlParser implements Parser
- InMemoryRegistryRepository implements RegistryRepository
- DefaultLawyerFactory implements LawyerFactory

## Współbieżność

- `CollectLawyersUseCase.run()` jest async i wykorzystuje `asyncio.gather` do równoległego pobierania danych dla wielu miast.
- `HttpxAsyncClient` używa `httpx.AsyncClient` do asynchronicznych zapytań HTTP.

## Walidacja danych

- `src/application/validation.py`:
  - `RawLawyerRecord` jako `pydantic.dataclasses.dataclass` – waliduje surowe słowniki z parsera.
  - `DefaultLawyerFactory` buduje encje domenowe (`Adwokat`, `IzbaAdwokacka`, `Kancelaria`, `Adres`) z walidowanych rekordów.
  - Mapowanie statusów na `StatusAdwokata` (Enum) z obsługą wartości nieznanych.

## Testy

- `tests/test_parser.py` – test parsera HTML.
- `tests/test_validation_and_factory.py` – test mapowania statusu (Enum), walidacji pydantic oraz deduplikacji izby.
- `tests/test_use_case.py` – test ścieżki "happy path" dla use-case z async i mockami HTTP/Parser/Factory.

Uruchomienie testów:

```bash
pytest
```

## Uruchomienie programu

Po aktywacji wirtualnego środowiska i instalacji zależności:

```bash
python -m src.main Warszawa Krakow
```

Argumenty po `src.main` to lista miejscowości, dla których program spróbuje pobrać dane
z rejestru i wypisze podstawowe informacje o adwokatach na stdout.

## Typowanie

- W projekcie zastosowano adnotacje typów (PEP 484) w modelach, interfejsach i logice aplikacyjnej.
- Możliwe jest uruchomienie `mypy` / `pyright` dla dodatkowej weryfikacji statycznej (opcjonalnie).
