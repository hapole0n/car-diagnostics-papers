[In English](README.md) | [Tekst slajdów z uwagami](text.pl.md) | [Slajdy takie jak w 2025 roku](../../coursework/2025_semiconductor_parts.pl.md) | [Powrót](../../README.pl.md)

# Elementy półprzewodnikowe, listopad 2025

„Zastosowanie podstawowych elementów półprzewodnikowych”. Prezentacja na seminarium na Politechnice Lubelskiej, autor: Oleh Kropyva, osiem slajdów.

## W minutę

Czysty krzem słabo przewodzi. Gdy ma domieszkę obcych atomów, prąd przenoszą elektrony (typ n) albo ich braki, czyli dziury (typ p). Dioda ma po jednej części każdego typu i przepuszcza prąd tylko w jedną stronę. Cztery diody robią z prądu przemiennego stały. Tranzystor jest przełącznikiem albo wzmacniaczem: małe napięcie lub mały prąd steruje dużym prądem. Tyrystory i triaki robią to przy napięciu sieci, na przykład w ściemniaczu. IGBT ma wejście jednego rodzaju tranzystora i wyjście drugiego, steruje dużymi silnikami.

![Po lewej prąd płynie przez dwie z czterech diod, pary zmieniają się co pół okresu. Po prawej bramka tranzystora włącza żarówkę](../../docs/assets/parts.gif)

## Gdzie te elementy są w samochodzie

Tej tabeli na slajdach nie było, została dodana w grudniu 2026.

| Element | Gdzie |
|---|---|
| Dioda | w alternatorze, sześć diod robi prąd stały z trzech faz |
| Dioda Zenera | na wejściu sterownika, przeciw skokom napięcia |
| MOSFET | włącza żarówki, silniczki i wtryskiwacze |
| IGBT albo MOSFET z węglika krzemu | w falowniku samochodu elektrycznego |
| Układ scalony | w każdym sterowniku |

Sterownik z samochodu, który włącza prawdziwe żarówki: [bcm-can-stand](https://github.com/hapole0n/bcm-can-stand).

## Sprawdzone ponownie w grudniu 2026

| Slajdy mówią | Co wyszło teraz |
|---|---|
| W kierunku zaporowym prąd przez diodę nie płynie. | Prawie nie płynie. Powyżej pewnego napięcia dioda przewodzi i właśnie tak pracuje dioda Zenera. |
| Mostek z czterech diod prostuje najefektywniej. | Wykorzystuje obie połówki, ale prąd płynie przez dwie diody. Przy 5 V na wyjściu zabierają one 1,4 z 6,4 V, czyli 22 %. Przy niskich napięciach mniejsze straty mają tranzystory. |
| Tranzystory unipolarne: procesory, pamięci, elektronika cyfrowa. | Brakuje tranzystorów MOSFET mocy, a w samochodzie są one wszędzie. |
| IGBT to kluczowy element samochodów elektrycznych. | W falownikach coraz częściej są tranzystory MOSFET z węglika krzemu. |
| Źródła | Na slajdach ich nie było. Zob. [listę źródeł](../../reading-list.pl.md). |
