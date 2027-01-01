[English](README.md) | **Polski**

![Pulpit z 1995 roku. Na środku ekran testera z parametrami bieżącymi, kolejne wiersze czerwienieją. Po prawej praca z 2024 roku z zaznaczonym zdaniem](docs/assets/banner.gif)

[![CI](https://github.com/hapole0n/car-diagnostics-papers/actions/workflows/ci.yml/badge.svg)](https://github.com/hapole0n/car-diagnostics-papers/actions/workflows/ci.yml)
[![Kod: MIT](https://img.shields.io/badge/kod-MIT-000080)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-008080)](pyproject.toml)

# Diagnostyka samochodowa: dwie prace, prezentacja i jeden test

Dwie prace o samochodach i prezentacja o elementach półprzewodnikowych, wszystkie z lat 2024-2026. Każda ma stronę, która w minutę mówi, o czym jest. Teksty są po polsku, strony po polsku i angielsku. W grudniu 2026 przeczytałem je jeszcze raz: 20 uwag pokazuje, co jest błędne, nieaktualne albo bez źródła.

Jedno zdanie z 2024 roku dało się sprawdzić: że każdy parametr jest bezpośrednio związany ze swoim czujnikiem. Dla 40 symulowanych samochodów z rozkalibrowanym przepływomierzem powietrza to nieprawda. **Korekty paliwa pokazują usterkę, gdy czujnik myli się o 9 %, a jego własny odczyt dopiero przy 16 %, jako ostatni z pięciu parametrów.**

![Trzy zdjęcia: oscyloskop na otwartej komorze silnika, tester z mapą modułów Forda, prace przy wiązce przewodów](docs/assets/photo_workshop.webp)

*Zdjęcia z referatu z 2026 roku, opracowanie własne jego autorów.*

## Teksty

| | | |
|---|---|---|
| [![Parametry eksploatacyjne samochodów, maj 2024](docs/assets/card_2024.png)](papers/2024-operating-parameters/README.pl.md) | [![Elementy półprzewodnikowe, listopad 2025](docs/assets/card_2025.png)](papers/2025-semiconductor-parts/README.pl.md) | [![Inteligentne samochody, maj 2026](docs/assets/card_2026.png)](papers/2026-intelligent-cars/README.pl.md) |
| Jak uporządkować parametry samochodu, czym się je odczytuje i jakie mają błędy. Współpraca: Oleh Salo, sympozjum SNEiI 2024. | Co robią diody, tranzystory, tyrystory i IGBT. Osiem slajdów na seminarium. | Czujniki, poziomy automatyzacji, diagnostyka, bezpieczeństwo, prawo. Referat na przedmiot Internet rzeczy, współautor: Illia Lipsha. 19 stron, 44 źródła. |

Poza tym repozytorium:

- [rozdział w książce z 2025 roku](papers/2025-book-chapter/README.pl.md) o modułach samochodu jako źródle parametrów przy trudnych usterkach, autorzy: Stanisław Mikołaj Słupski, Oleh Kropyva, Sofiia Metelska, Valeryia Yurevich i Dawid Czerw. Prawa do tekstu ma wydawnictwo, więc jest tu tylko cytat bibliograficzny,
- wystąpienie 10 kwietnia 2025 na XV Sympozjum SNEiI w Lublinie, z Valeryią Yurevich i Sofiią Metelską: *Ewolucja zastosowania sztucznej inteligencji w diagnostyce samochodowej, wprowadzana przez firmę Launch*,
- udział jako prelegent w targach ENERGETICS w Lublinie, 18-20 listopada 2025.

[Lista źródeł](reading-list.pl.md) mówi, na czym opierają się teksty i które pozycje wymagają uwagi.

## Który parametr pierwszy pokazuje dryf czujnika?

![Osiem parametrów jednego symulowanego samochodu. Najpierw czerwienieją bilans powietrza i korekty paliwa, na końcu sam przepływomierz](docs/assets/race.gif)

`obd-read` to mały program, który nie potrzebuje sprzętu. Zna wzory 20 parametrów bieżących OBD-II (usługa 01) i symuluje 20 minut jazdy przez miasto i szybką drogą. Po pięciu minutach jeden czujnik zaczyna tracić kalibrację. Każdy parametr jest porównywany z 60 sprawnymi samochodami według tej samej reguły.

| Parametr | PID | Alarm przy błędzie czujnika | W ilu z 40 aut |
|---|---|---|---|
| Przepływ powietrza zmierzony / obliczony z obrotów, ciśnienia i temperatury | 10, 0C, 0B, 0F | 8,3 % | 40 |
| Obie korekty paliwa razem | 06 + 07 | 9,2 % | 40 |
| Długoterminowa korekta paliwa | 07 | 9,3 % | 40 |
| Obliczone obciążenie silnika | 04 | 13,8 % | 40 |
| **Przepływ powietrza, sam czujnik** | 10 | **15,6 %** | 37 |

*Mediany. Korekta krótkoterminowa dała alarm w 15 z 40 aut, pozostałe dziewięć parametrów łącznie trzy alarmy. Prosta reguła, która nie potrzebuje sprawnych aut, czyli obie korekty razem powyżej 10 %, zadziałała przy błędzie 9,6 %.*

![Powietrze płynie przez czujnik do silnika. Czujnik pokazuje coraz mniej, sterownik dodaje paliwa, mieszanka pozostaje poprawna i tylko korekta paliwa pokazuje usterkę](docs/assets/loop.gif)

Powód: 8 g/s powietrza zamiast 10 g/s to normalny odczyt, tylko przy wolniejszej jeździe. Spaliny robią się jednak ubogie, więc sterownik dodaje 25 % paliwa, a to nie jest normalne przy żadnej prędkości. Korekty nie mierzy żaden czujnik, sterownik ją oblicza, a mówi ona o przepływomierzu więcej niż on sam.

Dla czujnika temperatury cieczy zdanie z 2024 roku się zgadza. Przy innych usterkach jest inaczej:

| Usterka | Pierwszy parametr | Odczyt samego czujnika |
|---|---|---|
| Czujnik temperatury cieczy pokazuje za mało | on sam, przy 5,2 °C | pierwszy |
| Czujnik ciśnienia w kolektorze pokazuje za dużo | przepływ zmierzony / obliczony, przy 3,2 kPa | drugi, przy 7,7 kPa |
| Napięcie sondy lambda spada, na końcu o 0,35 V | żaden w więcej niż 13 z 40 aut | sterownik sprowadza jego średnią z powrotem do 0,45 V |
| Wąż za przepływomierzem wpuszcza powietrze | sześć parametrów w ciągu pół minuty, gdy auto staje (0,38 g/s) | wąż nie ma czujnika |

### Stara usterka

W tej jeździe dryf jest szybki. W prawdziwym aucie trwa zwykle miesiące i sterownik zdąży nauczyć się korekty. Dlatego w drugim teście usterka ma przez całą jazdę tę samą wielkość.

![Najmniejszy błąd, który pokazuje każdy parametr. W porównaniu z innymi autami korekty potrzebują około 7 %, sam czujnik 14 %. W porównaniu z tym samym autem 1,5 % i 11 %](docs/assets/sizes.png)

Korektom znowu wystarcza mniej więcej połowa błędu. Najwięcej daje porównanie auta z nim samym: gdy znane są jego wartości z wcześniejszej wizyty, długoterminowa korekta pokazuje błąd 1,5 %, a w porównaniu z innymi autami tego modelu dopiero 6,9 %.

### Czy to zależy od założeń?

To, jak bardzo różnią się sprawne auta, jest założone, a nie zmierzone. Dlatego test został powtórzony z innymi założeniami, za każdym razem z 40 sprawnymi autami do wyznaczenia granic i 30 z usterką. Liczby to błąd przepływomierza w chwili alarmu w %, pogrubiony jest pierwszy parametr, kreska oznacza, że alarm był w mniej niż połowie aut.

| Założenie | Zmierzony / obliczony | Obie korekty | Długoterminowa | Krótkoterminowa | Obciążenie | Sam czujnik |
|---|---|---|---|---|---|---|
| jak wyżej, z mniejszą liczbą aut | **6,9** | 8,9 | 9,2 | - | 13,8 | 15,7 |
| inni kierowcy, inna pogoda, inne auta | **7,1** | 9,2 | 9,8 | - | 14,8 | 15,6 |
| auta jednego modelu różnią się o połowę mniej | **5,9** | 7,3 | 7,5 | - | 13,7 | 15,6 |
| auta jednego modelu różnią się dwa razy bardziej | **10,8** | 15,7 | 15,7 | - | 15,2 | - |
| bez oparów paliwa ze zbiornika | 6,9 | 7,7 | 8,4 | **2,0** | 13,8 | 15,7 |
| dwa razy więcej oparów | **6,9** | 13,3 | 13,3 | - | 13,8 | 15,7 |
| korekta długoterminowa uczy się cztery razy wolniej | 6,9 | 9,1 | 12,0 | **5,7** | 13,8 | 15,7 |
| pierwsza wersja modelu, zob. niżej | 7,2 | 7,6 | 8,4 | **1,3** | 13,8 | 15,6 |

Pierwsze miejsce się zmienia, ale sam czujnik w medianie nigdy nie wyprzedza bilansu powietrza, obu korekt razem ani korekty długoterminowej: w siedmiu przypadkach jest ostatni, a w ósmym alarm z niego jest w mniej niż połowie aut.

### Czujnik czy wąż?

![Korekty paliwa na biegu jałowym i przy dużym przepływie powietrza dla sprawnego auta, zaniżającego czujnika i nieszczelnego węża](docs/assets/pattern.png)

Na biegu jałowym rozkalibrowany czujnik i nieszczelny wąż wyglądają tak samo, a w samochodzie oba mogą zapisać ten sam kod P0171, mieszanka zbyt uboga. Rozróżnia je dopiero spojrzenie na korekty pod obciążeniem. Referat z 2026 roku mówi, że sam kod może nie wystarczyć, i to jest taki przypadek.

## Jak to działa

```mermaid
flowchart LR
  A[trasa, kierowca, pogoda] --> B[silnik: powietrze, ciśnienie, rozgrzewanie]
  B --> C[czujniki, jeden dryfuje]
  C --> D[sterownik: paliwo = powietrze x korekty]
  D --> E[sonda lambda: bogata lub uboga]
  E -->|korekty| D
  C --> F[bajty usługi 01]
  D --> F
  F --> G[tester: 13 parametrów na sekundę]
  G --> H[odległość od 60 sprawnych aut]
  H --> I[pierwszy alarm]
```

**Jedna reguła dla wszystkich parametrów.** Wynik zależy od tego, gdzie leży granica dla każdego parametru, dlatego żadna granica nie jest dobrana dowolnie. Każdy parametr jest uśredniany z 60 sekund. Jego odległość od średniej 60 sprawnych aut w tej samej sekundzie trasy liczy się w odchyleniach standardowych tych aut. Granicą jest największa odległość, jaką przez 10 sekund utrzymało którekolwiek z 60 *innych* sprawnych aut. Regułę sprawdza trzecia grupa 60 sprawnych aut: przy 13 parametrach i dwóch obliczonych było 10 fałszywych alarmów na 900 możliwych, z tego pięć z przepustnicy.

**Bajty są takie jak w aucie.** Każda symulowana wartość przechodzi przez wzór swojego PID w obie strony, więc korekta ma kroki 0,78 %, a temperatura 1 °C, tak jak na testerze.

## Co poszło nie tak i co zmieniłem

| Co było źle | Co zrobiłem |
|---|---|
| Pierwsze sprawne auta były zbyt idealne: bez oparów paliwa ze zbiornika i z przepływomierzem równie dokładnym na biegu jałowym i przy dużym przepływie. Pierwsza była korekta krótkoterminowa, przy błędzie 1,3 %. | Model ma teraz jedno i drugie. Korekty sprawnego auta zmieniają się bardziej i korekta krótkoterminowa nie jest już pierwsza. Dawny wynik jest w ostatnim wierszu tabeli założeń. |
| Przy starej usterce program interpolował poniżej najmniejszego sprawdzonego błędu i podawał 0,5 %. | Teraz podaje najmniejszy sprawdzony błąd, 1 %, a wykres dodaje „or less”, czyli „lub mniej”. |
| Gdy plik PDF z 2026 roku stawał się tekstem, cztery akapity połączyły się z poprzednimi. | Poprawiony został krok, który znajduje początek akapitu, a słowa z PDF i z pliku tekstowego zostały policzone i porównane. |
| Bibliografia z 2024 roku była pusta, a z 44 pozycji z 2026 roku jedna nie jest nigdzie cytowana. | Uwagi w tekstach i [lista źródeł](reading-list.pl.md). |

## Uruchomienie

```bash
git clone https://github.com/hapole0n/car-diagnostics-papers
cd car-diagnostics-papers
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

obd-read decode "41 0C 1A F8"     # Engine speed: 1726.0 rpm
obd-read live --fault maf         # ekran testera, wiersze czerwienieją
obd-read first --fault leak       # kolejność dla jednej usterki
obd-read drive --fault map --csv drive.csv
obd-read reproduce                # liczy results.json od nowa i porównuje
pytest
```

`obd-read pids` wypisuje tabelę 20 parametrów ze wzorami. `pip install -e ".[pictures]"` oraz `python tools/films.py` i `python tools/pictures.py` rysują od nowa wszystkie obrazy z tej strony. Filmy są też w [wydaniu](https://github.com/hapole0n/car-diagnostics-papers/releases/latest) jako mp4.

## Struktura

```text
papers/        folder na każdy tekst: strona po polsku i angielsku, pełny tekst z uwagami
coursework/    te same teksty bez zmian
reading-list   źródła, sprawdzone
src/obd_read/  pids, frames, engine, detect, report, cli
tests/         wzory, bajty, fizyka modelu, liczby w tekstach
tools/         obrazy, filmy, sprawdzanie bibliografii
results.json   wszystkie liczby z tej strony
```

## Ograniczenia

- Każda jazda jest symulowana. Na potrzeby tego repozytorium nie był mierzony żaden samochód, a program nie łączy się z autem.
- Samochód to założony silnik benzynowy 1,6 litra z jedną sondą lambda, przepływomierzem i czujnikiem ciśnienia. Wiele aut ma tylko jeden z dwóch ostatnich i wtedy bilansu powietrza zmierzonego i obliczonego nie da się policzyć.
- To, jak bardzo różnią się sprawne auta, jest moim założeniem (1,5 do 2 % dla przepływomierza i wtryskiwaczy). Tabela założeń pokazuje, co to zmienia.
- Prawdziwy sterownik ma własne testy, na przykład sondy lambda. W modelu ich nie ma.
- Wzory pochodzą z ogólnej wiedzy o normie SAE J1979 i zostały porównane z opublikowanymi przykładami, a nie z samą normą.
- Linki do 44 źródeł nie były ponownie otwierane.

## O autorze i repozytorium

<img src="docs/assets/prive_2023.webp" width="420" alt="Członkowie koła PRIvE w żółtych koszulkach przy czarnym Fordzie z otwartą maską, na targach motoryzacyjnych">

*Koło naukowe PRIvE na targach motoryzacyjnych w 2023 roku. Zdjęcie: PRIvE, WEiI Politechnika Lubelska.*

Od października 2022 do października 2026 naprawiałem i diagnozowałem w Lublinie elektronikę samochodową, w niepełnym wymiarze. Od października 2024 prowadzę na Politechnice Lubelskiej koło naukowe PRIvE, gdzie uczę też diagnostyki samochodowej. Trzy teksty powstały w czasie studiów. Symulacja, rysunki i uwagi są z grudnia 2026.

Pliki w `coursework/` trafiły do gita w grudniu 2026, każdy commit ma datę zapisaną w swoim pliku źródłowym. Czego w nich nie ma (adres e-mail, nazwiska prowadzących, logo, cudze rysunki), mówią opisy commitów. Cała reszta ma datę dnia, w którym powstała.

Kod: [MIT](LICENSE). Prawa do tekstów i zdjęć mają ich autorzy: teksty wolno czytać, linkować i cytować z nazwiskami.

Kontakt: mail@kropyva.com
