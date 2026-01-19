from __future__ import annotations

from typing import List

from bs4 import BeautifulSoup

from src.application.ports import Parser, RawLawyerRecordDict


class RejestrHtmlParser(Parser):
    """Przykładowy parser HTML dla rejestradwokatow.pl.

    Implementacja jest uproszczona i dopasowana do testowych próbek HTML,
    tak aby pokazać wzorzec Strategy i separację parsera od reszty systemu.
    """

    def parse(self, html: str) -> List[RawLawyerRecordDict]:
        soup = BeautifulSoup(html, "html.parser")
        rows = soup.select("table tr[data-row='lawyer']")
        results: List[RawLawyerRecordDict] = []
        for row in rows:
            record: RawLawyerRecordDict = {
                "first_name": (row.select_one("td.first-name") or {}).get_text(strip=True),
                "last_name": (row.select_one("td.last-name") or {}).get_text(strip=True),
                "license_no": (row.select_one("td.license-no") or {}).get_text(strip=True),
                "status": (row.select_one("td.status") or {}).get_text(strip=True),
                "bar_city": (row.select_one("td.bar-city") or {}).get_text(strip=True),
            }

            firm = row.select_one("td.firm-name")
            if firm:
                record["firm_name"] = firm.get_text(strip=True)

            street = row.select_one("td.street")
            if street:
                record["street"] = street.get_text(strip=True)

            postal_code = row.select_one("td.postal-code")
            if postal_code:
                record["postal_code"] = postal_code.get_text(strip=True)

            city = row.select_one("td.city")
            if city:
                record["city"] = city.get_text(strip=True)

            voivodeship = row.select_one("td.voivodeship")
            if voivodeship:
                record["voivodeship"] = voivodeship.get_text(strip=True)

            results.append(record)

        return results
