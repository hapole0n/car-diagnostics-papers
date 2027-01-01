[In English](README.md) | [Pełny tekst z uwagami](text.pl.md) | [Tekst taki jak w 2024 roku](../../coursework/2024_operating_parameters.pl.md) | [Powrót](../../README.pl.md)

# Parametry eksploatacyjne samochodów, maj 2024

„Interpretacja wyników analizy parametrów eksploatacyjnych w samochodach”. Autor: Oleh Kropyva, współpraca: Oleh Salo. Praca na studenckie sympozjum SNEiI 2024.

## W minutę

Samochód cały czas mierzy sam siebie: temperatury, ciśnienia, napięcia, prędkości. Praca porządkuje te wielkości. O każdą pyta na siedem sposobów, na przykład czy jest pilna, czy zmienia się w czasie jazdy i czy da się ją zmierzyć wprost. Potem omawia przyrządy warsztatowe, porównuje dawne testery (OBD1) z dzisiejszymi (OBD-II) i nazywa trzy rodzaje błędów pomiaru: stały, przypadkowy i zwykłą pomyłkę.

![Siedem pytań z pracy jako foldery w menedżerze plików, przy każdym klasy i przykład](../../docs/assets/parameters.pl.png)

## Jedno zdanie z pracy, sprawdzone

Praca mówi, że każdy parametr jest bezpośrednio związany ze swoim czujnikiem i że dzięki temu monitorowanie jest dokładniejsze. `obd-read` sprawdza to na 40 symulowanych samochodach, w których jeden czujnik stopniowo traci kalibrację. Dla czujnika temperatury cieczy zdanie się zgadza. Dla przepływomierza powietrza nie: jego własny odczyt pokazuje usterkę jako ostatni z pięciu parametrów.

![Osiem parametrów jednego symulowanego samochodu. Najpierw czerwienieją bilans powietrza i korekty paliwa, na końcu sam przepływomierz](../../docs/assets/race.gif)

Powód jest prosty. 8 g/s powietrza zamiast 10 g/s to normalny odczyt, tylko przy wolniejszej jeździe. Sterownik musi jednak dodać 25 % paliwa, żeby mieszanka się zgadzała, a to nie jest normalne przy żadnej prędkości.

## Sprawdzone ponownie w grudniu 2026

Twierdzenia zostały takie, jakie były, poprawiony jest tylko język. Każdy z tych punktów ma w tekście widoczną uwagę.

| Praca mówi | Co wyszło teraz |
|---|---|
| Każdy parametr jest bezpośrednio związany ze swoim czujnikiem. | W symulacji przepływomierza, który traci kalibrację, to nieprawda, zob. wyżej. |
| Średnia z wielu odczytów zmniejsza błędy przypadkowe. | Prawda. 100 odczytów zmniejsza błąd z 0,16 do 0,016 g/s. Czujnik, który zaniża o 10 %, dalej myli się o 1,0 g/s, średnia nic tu nie daje. |
| Nowe parametry diagnostyczne nie są znormalizowane. | Prawda w połowie. Podstawowe parametry bieżące i kody są w normach SAE J1979 i J2012, dodatki producentów nie. |
| Skanery OBD-II działają z autami po 1996 roku. | To przepis z USA. W Unii zaczęło się to w 2000 i 2001 roku dla aut benzynowych, w 2003 i 2004 dla aut z silnikiem Diesla. |
| Skaner OBD-II odczytuje stan hamulców. | Przez samo OBD-II nie. Hamulce i poduszki powietrzne wymagają usług producenta. |
| Lepsze są małe, niezależne systemy. | Opinia bez źródła. [Referat z 2026 roku](../2026-intelligent-cars/README.pl.md) opisuje odwrotny kierunek. |
| 54 % wiązki, 17 % czujniki, 17 % elementy wykonawcze, 12 % sterowniki. | Praca nie podaje, skąd są te liczby. Nie należy ich cytować. |
| Literatura | Spis był pusty. Zob. [listę źródeł](../../reading-list.pl.md). |
