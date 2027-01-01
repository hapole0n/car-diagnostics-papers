[Po polsku](reading-list.pl.md) | [Back](README.md)

# Reading list

What the three texts are based on, checked in December 2026. `python tools/check_references.py` compares the numbers in brackets with the bibliography of 2026. The links themselves were not opened for this check.

## What the texts cite

| Text | Sources |
|---|---|
| [Operating parameters, 2024](papers/2024-operating-parameters/README.md) | None. Under the heading "Literatura" stood three dots. |
| [Semiconductor parts, 2025](papers/2025-semiconductor-parts/README.md) | None on the slides. |
| [Intelligent cars, 2026](papers/2026-intelligent-cars/README.md) | 44: 12 with a DOI, 27 with a link only, 5 without a link. Every number in the text has an entry. |

## Entries of 2026 that need a remark

| Entry | Remark |
|---|---|
| [17] ISO 21448 | The text also uses it for ISO 26262, which has no entry. |
| [25] NHTSA, Automated vehicle safety | In the list, but never cited. |
| [32] Chapter of 2025 | The link has the record number 35107. The [record of the whole book](https://pub.pollub.pl/publication/34833/) is 34833. |
| [33] Chapter of 2025 | The address is a list of chapters of a department, not the chapter. |
| [11], [12], [38], [39], [40] | Laws without a link. In EUR-Lex the two of the EU have the numbers 32019R2144 and 32024R1689. |
| 13 entries "n.d." | Pages of companies and offices without a date, as they were on 31 May 2026. They change. |

## Good places to start

Entries of the bibliography of 2026, with their numbers there.

- [31] S. M. Słupski, R. Goleman (2023), Selection of operating parameters in technical equipment diagnostics using vehicle testing as an illustrative example, https://doi.org/10.15199/48.2023.12.67. The subject of the paper of 2024.
- [43] D. J. Yeong and others (2021), Sensor and sensor fusion technology in autonomous vehicles: a review, https://doi.org/10.3390/s21062140.
- [30] SAE J3016 (2021), the definition of the levels of automation.
- [19] K. D. Kusano and others (2025), crash rates of driverless Waymo cars compared with people, https://doi.org/10.1080/15389588.2025.2499887.
- [18] C. V. Kifor, A. Popescu (2024), Automotive cybersecurity: a survey, https://doi.org/10.3390/s24186139.

## Missing in all three texts

The notes and the program `obd-read` rest on these standards. They are named here from general knowledge, their text is not quoted.

| Standard | What is in it |
|---|---|
| SAE J1979, ISO 15031-5 | services of OBD-II and the formulas of the running values |
| SAE J2012, ISO 15031-6 | trouble codes such as P0171 |
| ISO 15765-4 | how OBD-II uses the CAN bus |
| ISO 14229 (UDS) | diagnostics beyond the emissions: brakes, airbags, body |
| ISO 26262 | safety of electric and electronic systems |
| Directive 98/69/EC | on-board diagnostics in the EU (EOBD) |
