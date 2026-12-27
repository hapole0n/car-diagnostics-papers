[In English](README.md) | [Pełny tekst z uwagami](text.pl.md) | [Tekst taki jak w maju 2026](../../coursework/2026_intelligent_cars.pl.md) | [Powrót](../../README.pl.md)

# Inteligentne samochody, maj 2026

Referat na przedmiot Internet rzeczy na Politechnice Lubelskiej, autorzy: Oleh Kropyva i Illia Lipsha. 19 stron, 44 źródła.

## W minutę

Samochód jest inteligentny, gdy mierzy, rozumie i reaguje, nawet jeśli nadal potrzebuje kierowcy. Referat opisuje pięć warstw: obserwację drogi, znajomość własnego stanu, podejmowanie decyzji, kierowanie i hamowanie oraz łączność z innymi autami i z drogą. Wyjaśnia sześć poziomów automatyzacji i to, dlaczego najważniejsza jest granica między poziomem 2 i 3: tam obowiązek obserwowania drogi przechodzi z kierowcy na samochód. Jeden rozdział dotyczy diagnostyki, bo auto, które jeździ samo, musi zauważyć, że któryś z jego czujników się myli. Reszta to bezpieczeństwo, prawo, firmy i to, co nadal jest trudne.

![Samochód na drodze. Po kolei kamera, radar, lidar, ultradźwięki, satelity, moduły pokładowe i łączność radiowa, każde z dobrymi i słabymi stronami](../../docs/assets/sensors.pl.gif)

![Tabela sześciu poziomów: kto kieruje, kto obserwuje drogę, kto ratuje przy awarii i gdzie to działa](../../docs/assets/levels.pl.png)

## Rozdział o diagnostyce

Zdjęcia pochodzą z referatu. Czwartego tu nie ma, bo widać na nim twarze.

![Trzy zdjęcia: oscyloskop na otwartej komorze silnika, tester z mapą modułów Forda, prace przy wiązce przewodów](../../docs/assets/photo_workshop.webp)

Referat mówi, że sam kod usterki może nie wystarczyć, bo trzeba wiedzieć, które parametry porównać i w jakich warunkach. Symulacja z tego repozytorium pokazuje taki przypadek. Rozkalibrowany przepływomierz i nieszczelny wąż dają ten sam skutek: sterownik dodaje paliwa. Na biegu jałowym obie usterki wyglądają źle. Przy dużym przepływie powietrza nieszczelność prawie znika, a błąd czujnika zostaje.

![Słupki: korekty paliwa na biegu jałowym i przy dużym przepływie dla sprawnego auta, zaniżającego czujnika i nieszczelnego węża](../../docs/assets/pattern.png)

## Sprawdzone ponownie w grudniu 2026

| Referat mówi | Co wyszło teraz |
|---|---|
| Asystent prędkości i inne systemy są w Unii obowiązkowe w nowych typach aut. | Od 7 lipca 2024 roku we wszystkich nowo rejestrowanych. |
| ISO 26262 dotyczy awarii układów elektrycznych i elektronicznych [17]. | Zdanie jest poprawne, ale [17] to ISO 21448. ISO 26262 nie ma własnego wpisu. |
| Akt o AI nakłada obowiązki na inteligentne samochody. | Do aut z homologacją stosuje się wprost tylko mała część (art. 2 ust. 2, załącznik I, sekcja B). Reszta ma przyjść przez przepisy o homologacji. |
| Na poziomie 3 odpowiedzialność przechodzi częściowo na producenta. | Bez źródła, zależy to od prawa danego kraju. |
| Mercedes-Benz i BMW sprzedają poziom 3. | Stan z maja 2026, nie sprawdzony ponownie. |
| Bibliografia, 44 pozycje | [25] nie jest cytowana, adres w [33] to lista, a nie rozdział. Zob. [listę źródeł](../../reading-list.pl.md). |
