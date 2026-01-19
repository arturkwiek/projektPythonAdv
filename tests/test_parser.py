from __future__ import annotations

from src.infrastructure.parser import RejestrHtmlParser


SAMPLE_HTML = """
<table>
  <tr data-row="lawyer">
    <td class="first-name">Jan</td>
    <td class="last-name">Kowalski</td>
    <td class="license-no">12345</td>
    <td class="status">czynny</td>
    <td class="bar-city">Warszawa</td>
    <td class="firm-name">Kancelaria Kowalski</td>
    <td class="street">ul. Prosta 1</td>
    <td class="postal-code">00-001</td>
    <td class="city">Warszawa</td>
    <td class="voivodeship">mazowieckie</td>
  </tr>
</table>
"""


def test_parse_single_entry_html() -> None:
    parser = RejestrHtmlParser()
    records = parser.parse(SAMPLE_HTML)

    assert len(records) == 1
    record = records[0]
    assert record["first_name"] == "Jan"
    assert record["last_name"] == "Kowalski"
    assert record["license_no"] == "12345"
    assert record["status"] == "czynny"
    assert record["bar_city"] == "Warszawa"
    assert record["firm_name"] == "Kancelaria Kowalski"
    assert record["street"] == "ul. Prosta 1"
    assert record["postal_code"] == "00-001"
    assert record["city"] == "Warszawa"
    assert record["voivodeship"] == "mazowieckie"
