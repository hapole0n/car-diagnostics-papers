[In English](reading-list.md) | [Powrót](README.pl.md)

# Lista źródeł

Na czym opierają się trzy teksty, sprawdzone w grudniu 2026. `python tools/check_references.py` porównuje numery w nawiasach z bibliografią z 2026 roku. Same linki nie były przy tym otwierane.

## Co cytują teksty

| Tekst | Źródła |
|---|---|
| [Parametry eksploatacyjne, 2024](papers/2024-operating-parameters/README.pl.md) | Brak. Pod nagłówkiem „Literatura” stał wielokropek. |
| [Elementy półprzewodnikowe, 2025](papers/2025-semiconductor-parts/README.pl.md) | Na slajdach ich nie było. |
| [Inteligentne samochody, 2026](papers/2026-intelligent-cars/README.pl.md) | 44: 12 z numerem DOI, 27 tylko z linkiem, 5 bez linku. Każdy numer z tekstu ma swoją pozycję. |

## Pozycje z 2026 roku, które wymagają uwagi

| Pozycja | Uwaga |
|---|---|
| [17] ISO 21448 | Tekst powołuje się na nią także przy ISO 26262, która nie ma swojej pozycji. |
| [25] NHTSA, Automated vehicle safety | Jest w spisie, ale tekst jej nie cytuje. |
| [32] Rozdział z 2025 roku | Link ma numer rekordu 35107. [Rekord całej książki](https://pub.pollub.pl/publication/34833/) to 34833. |
| [33] Rozdział z 2025 roku | Adres prowadzi do listy rozdziałów jednostki, a nie do rozdziału. |
| [11], [12], [38], [39], [40] | Akty prawne bez linku. Dwa unijne mają w EUR-Lex numery 32019R2144 i 32024R1689. |
| 13 pozycji „n.d.” | Strony firm i urzędów bez daty, w stanie z 31 maja 2026 roku. Zmieniają się. |

## Od czego zacząć

Pozycje z bibliografii z 2026 roku, z tamtymi numerami.

- [31] S. M. Słupski, R. Goleman (2023), Selection of operating parameters in technical equipment diagnostics using vehicle testing as an illustrative example, https://doi.org/10.15199/48.2023.12.67. Temat pracy z 2024 roku.
- [43] D. J. Yeong i inni (2021), Sensor and sensor fusion technology in autonomous vehicles: a review, https://doi.org/10.3390/s21062140.
- [30] SAE J3016 (2021), definicja poziomów automatyzacji.
- [19] K. D. Kusano i inni (2025), wypadki aut Waymo bez kierowcy w porównaniu z ludźmi, https://doi.org/10.1080/15389588.2025.2499887.
- [18] C. V. Kifor, A. Popescu (2024), Automotive cybersecurity: a survey, https://doi.org/10.3390/s24186139.

## Czego brakuje we wszystkich trzech tekstach

Uwagi i program `obd-read` opierają się na tych normach. Są tu wymienione z ogólnej wiedzy, ich tekst nie jest cytowany.

| Norma | Co zawiera |
|---|---|
| SAE J1979, ISO 15031-5 | usługi OBD-II i wzory parametrów bieżących |
| SAE J2012, ISO 15031-6 | kody usterek, na przykład P0171 |
| ISO 15765-4 | jak OBD-II korzysta z magistrali CAN |
| ISO 14229 (UDS) | diagnostyka poza spalinami: hamulce, poduszki powietrzne, nadwozie |
| ISO 26262 | bezpieczeństwo układów elektrycznych i elektronicznych |
| Dyrektywa 98/69/WE | diagnostyka pokładowa w Unii (EOBD) |
