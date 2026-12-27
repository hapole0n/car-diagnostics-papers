[Strona tej pracy](README.pl.md) | [Tekst bez zmian](../../coursework/2026_intelligent_cars.pl.md) | Wersja do czytania: poprawiony język, uwagi z grudnia 2026 są w ramkach.

# Inteligentne samochody

Referat akademicki

Autorzy: Oleh Kropyva, Illia Lipsha

Politechnika Lubelska, kierunek Inżynierskie zastosowania informatyki w elektrotechnice, studia II stopnia, magisterskie. Przedmiot: Internet rzeczy. Rok akademicki 2025/2026, Lublin 2026

## 1. Wstęp

Inteligentne samochody należą do najbardziej złożonych i jednocześnie najbardziej widocznych zastosowań sztucznej inteligencji. W odróżnieniu od systemów działających wyłącznie w środowisku cyfrowym pojazd inteligentny jest systemem cyberfizycznym: odbiera sygnały z sensorów, interpretuje otoczenie, podejmuje decyzje pod presją czasu i uruchamia rzeczywiste elementy wykonawcze. Każda błędna klasyfikacja obiektu, opóźnienie w komunikacji lub luka w zabezpieczeniach może mieć konsekwencje nie tylko ekonomiczne, lecz także zdrowotne i prawne. Z tego powodu inteligentny samochód jest dobrym przykładem obszaru, w którym sztuczna inteligencja musi być projektowana razem z elektrotechniką, automatyką, informatyką, inżynierią bezpieczeństwa i regulacjami.

Aktualność tematu wynika z kilku nakładających się procesów. Po pierwsze, bezpieczeństwo ruchu drogowego pozostaje globalnym problemem publicznym. Światowa Organizacja Zdrowia szacuje, że w wypadkach drogowych ginie rocznie około 1,19 mln osób [42]. Po drugie, pojazdy stają się coraz bardziej elektryczne i programowalne: klasyczne układy mechaniczne są uzupełniane przez sterowniki elektroniczne, czujniki, magistrale komunikacyjne, przetwornice, falowniki napędowe, systemy zarządzania baterią oraz aktualizacje oprogramowania. Po trzecie, przemysł motoryzacyjny przechodzi od pojedynczych funkcji wspomagających kierowcę do zintegrowanych platform ADAS i ADS, które wymagają uczenia maszynowego, przetwarzania obrazu, lokalizacji, planowania ruchu i cyberbezpieczeństwa.

Dla kierunku Inżynierskie zastosowania informatyki w elektrotechnice temat ma szczególne znaczenie. Inteligentny samochód jest jednocześnie siecią czujników, układem zasilania, komputerem czasu rzeczywistego, urządzeniem komunikacyjnym i maszyną sterowaną algorytmami. Elektrotechnika dostarcza podstaw do rozumienia napędów elektrycznych, zakłóceń elektromagnetycznych, układów pomiarowych i niezawodności sprzętu. Informatyka odpowiada za algorytmy percepcji, modelowanie danych, architekturę oprogramowania i ochronę informacji. Transport zaś stawia wymagania dotyczące bezpieczeństwa, przepustowości, odpowiedzialności oraz integracji pojazdu z infrastrukturą.

Celem referatu jest przedstawienie inteligentnych samochodów jako klasy systemów technicznych, w których sztuczna inteligencja nie jest dodatkiem marketingowym, ale warstwą decyzyjną i diagnostyczną. Praca omawia definicję pojazdu inteligentnego, historię rozwoju ADAS i autonomicznej jazdy, poziomy automatyzacji SAE, sensory i computer vision, uczenie maszynowe, planowanie decyzji, komunikację V2X, cyberbezpieczeństwo, kwestie prawne i etyczne oraz przykłady rozwiązań firm Tesla, Waymo, Mercedes-Benz, BMW, Toyota, NVIDIA i Mobileye. Szczególna uwaga została poświęcona także diagnostyce pokładowej, ponieważ w praktyce inteligencja pojazdu obejmuje nie tylko percepcję drogi, ale również monitorowanie własnego stanu technicznego.

## 2. Definicja i zakres pojęcia inteligentnego samochodu

Inteligentny samochód można zdefiniować jako pojazd wyposażony w zintegrowane układy percepcji, komunikacji, diagnostyki, sterowania i podejmowania decyzji, które zwiększają bezpieczeństwo, efektywność oraz komfort jazdy. Definicja ta jest szersza niż pojęcie samochodu autonomicznego. Pojazd może być inteligentny, mimo że nadal wymaga kierowcy: przykładem są systemy automatycznego hamowania awaryjnego, adaptacyjnego tempomatu, monitorowania martwego pola, rozpoznawania znaków, monitorowania kierowcy lub predykcyjnej diagnostyki. Autonomia jest więc jednym z możliwych rezultatów rozwoju inteligentnych pojazdów, a nie jedynym kryterium ich inteligencji.

W literaturze i dokumentach technicznych rozróżnia się systemy wspomagania kierowcy ADAS oraz zautomatyzowane systemy prowadzenia pojazdu ADS. ADAS wspiera kierowcę, lecz nie przejmuje pełnej odpowiedzialności za dynamiczne zadanie jazdy. ADS wykonuje to zadanie w określonej domenie projektowej ODD, czyli w opisanym zestawie warunków, takich jak typ drogi, prędkość, pogoda, oznakowanie, region geograficzny i dostępność map [30]. To rozróżnienie jest kluczowe, ponieważ błędne utożsamienie asystenta z autonomią może prowadzić do nadmiernego zaufania kierowcy i niebezpiecznego korzystania z funkcji.

Inteligencja pojazdu ma charakter warstwowy. Pierwsza warstwa obejmuje percepcję otoczenia: kamery, radary, lidary, ultradźwięki, GNSS, IMU oraz mapy. Druga warstwa dotyczy rozpoznawania stanu samego pojazdu: parametrów napędu, baterii, układu hamulcowego, temperatur, napięć, komunikacji między sterownikami i zapisanych kodów usterek. Trzecia warstwa odpowiada za interpretację danych i decyzje: klasyfikację obiektów, predykcję trajektorii innych uczestników ruchu, planowanie manewru i dobór prędkości. Czwarta warstwa jest wykonawcza: obejmuje sterowanie układem kierowniczym, hamulcowym, napędowym i sygnalizacją. Piąta warstwa łączy pojazd z otoczeniem przez V2X, chmurę, aktualizacje OTA i systemy zarządzania flotą.

Tak ujęty inteligentny samochód jest przykładem systemu mechatronicznego o wysokim stopniu integracji. Jego zachowanie zależy od jakości czujników, architektury elektrycznej, oprogramowania czasu rzeczywistego, jakości danych treningowych, odporności na zakłócenia i poprawności interakcji z człowiekiem. Dlatego w ocenie inteligencji pojazdu nie wystarcza pytanie, czy pojazd potrafi sam jechać. Trzeba także pytać, czy poprawnie rozpoznaje ograniczenia własnych sensorów, czy potrafi bezpiecznie przejść do stanu minimalnego ryzyka, czy komunikuje kierowcy granice działania oraz czy jest możliwy do zdiagnozowania po wystąpieniu błędu.

W kontekście eksploatacyjnym ważne są prace dotyczące diagnostyki samochodowej prowadzone w Politechnice Lubelskiej. Słupski i Goleman [31] wskazują, że dobór parametrów eksploatacyjnych jest podstawą skutecznego poszukiwania usterek, a zoptymalizowana diagnostyka stanowi punkt wyjścia do projektowania systemów samodiagnozy. Z kolei Słupski, Kropyva, Metelska, Yurevich i Czerw [32] opisują wykorzystanie modułów pokładowych jako źródła parametrów potrzebnych przy trudnych usterkach. Takie podejście dobrze pokazuje, że inteligencja pojazdu obejmuje również zdolność do gromadzenia i interpretacji danych technicznych, nie tylko automatyczne prowadzenie.

## 3. Rozwój historyczny systemów wspomagania kierowcy i autonomicznej jazdy

Historia inteligentnych samochodów nie zaczyna się od współczesnych sieci neuronowych. Jej korzenie znajdują się w stopniowej elektronizacji pojazdów. System ABS ograniczał blokowanie kół podczas hamowania, kontrola trakcji poprawiała przenoszenie momentu na nawierzchnię, elektroniczny program stabilizacji toru jazdy pomagał utrzymać stabilność pojazdu, a tempomat odciążał kierowcę podczas jazdy ze stałą prędkością. Te systemy nie były autonomiczne, ale wprowadzały istotną zmianę: pojazd zaczął mierzyć własny ruch, porównywać go z pożądanym stanem i aktywnie korygować działanie układów wykonawczych.

Kolejnym etapem był rozwój ADAS. Adaptacyjny tempomat wykorzystał radar lub kamerę do utrzymania odstępu od poprzedzającego pojazdu, system ostrzegania przed niezamierzoną zmianą pasa zaczął analizować położenie linii, a automatyczne hamowanie awaryjne połączyło percepcję przeszkody z reakcją układu hamulcowego. NHTSA opisuje te funkcje jako technologie wspomagające kierowcę, które mogą ostrzegać, chwilowo interweniować albo wspierać sterowanie, lecz przy niższych poziomach automatyzacji kierowca pozostaje odpowiedzialny za monitorowanie drogi [24].

Przełomem dla autonomicznej jazdy były konkursy DARPA Grand Challenge. W 2004 r. żaden pojazd nie ukończył trasy pustynnej, co pokazało skalę trudności związanych z lokalizacją, percepcją i sterowaniem w nieustrukturyzowanym środowisku. W 2005 r. pojazdy autonomiczne przejechały już trasę, a w 2007 r. Urban Challenge wymagał jazdy w symulowanym ruchu miejskim, w tym wykonywania manewrów takich jak włączanie się do ruchu, wyprzedzanie, parkowanie i przejazd przez skrzyżowania [5; 6]. Konkursy te zintegrowały środowisko akademickie, przemysł i sektor technologiczny, a wielu uczestników później współtworzyło komercyjne projekty autonomicznych pojazdów.

W latach 2010-2020 nastąpiło przyspieszenie związane z głębokim uczeniem, GPU, dużymi zbiorami danych, taniejącymi czujnikami oraz rozwojem map wysokiej rozdzielczości. Algorytmy zaczęły osiągać znacznie lepsze wyniki w detekcji obiektów, segmentacji sceny i predykcji ruchu niż klasyczne metody oparte wyłącznie na ręcznie projektowanych cechach. Jednocześnie stało się jasne, że autonomiczna jazda nie jest pojedynczym problemem computer vision. Pojazd musi rozwiązywać ciąg zadań: lokalizację, fuzję sensorów, predykcję, planowanie, kontrolę, diagnostykę, bezpieczeństwo funkcjonalne i cyberbezpieczeństwo [44].

Współczesny etap rozwoju charakteryzuje się ostrożniejszym podejściem niż wcześniejsze prognozy marketingowe. Powszechnie dostępne są systemy poziomu 1 i 2, natomiast poziom 3 występuje tylko w ograniczonych warunkach i modelach, a poziom 4 jest wdrażany głównie w geograficznie ograniczonych usługach robotaxi lub w pojazdach testowych. Równolegle rośnie znaczenie regulacji: wymagań homologacyjnych, obowiązkowych systemów bezpieczeństwa, norm cyberbezpieczeństwa oraz przepisów dotyczących sztucznej inteligencji. Dojrzałość technologii jest więc mierzona nie tylko tym, czy pojazd potrafi przejechać demonstracyjną trasę, ale tym, czy można formalnie wykazać akceptowalne ryzyko w milionach powtarzalnych sytuacji.

## 4. Poziomy autonomii według SAE

Najczęściej używaną klasyfikacją automatyzacji jazdy jest taksonomia SAE J3016. Norma rozróżnia sześć poziomów, od 0 do 5, oraz precyzuje, kto wykonuje dynamiczne zadanie jazdy i kto monitoruje środowisko. Kluczowa granica przebiega między poziomem 2 i 3. Na poziomie 2 system może jednocześnie sterować torem jazdy i prędkością, ale kierowca nadal monitoruje otoczenie i musi być gotowy do natychmiastowego przejęcia kontroli. Na poziomie 3 system monitoruje otoczenie w określonej domenie ODD, lecz może zażądać przejęcia kontroli z odpowiednim wyprzedzeniem. Na poziomie 4 pojazd nie wymaga przejęcia przez człowieka w swojej domenie działania, a na poziomie 5 mógłby działać w każdych warunkach drogowych porównywalnych z człowiekiem [30].

Klasyfikacja SAE jest użyteczna, ale bywa nadmiernie upraszczana. Poziom nie opisuje jakości systemu, zakresu geograficznego, skuteczności w deszczu, strategii awaryjnej ani poziomu cyberbezpieczeństwa. Dwa systemy oznaczone jako poziom 2 mogą mieć bardzo różne zabezpieczenia monitorowania kierowcy i różną odporność na błędy. Podobnie system poziomu 4 może być bardzo bezpieczny w ograniczonym centrum miasta, lecz całkowicie niedostępny poza wyznaczoną strefą. Dlatego poziomy SAE należy traktować jako język odpowiedzialności i zakresu funkcji, a nie jako ranking jakości.

**Tabela 1. Poziomy automatyzacji jazdy według SAE J3016**

| Poziom | Nazwa | Kto monitoruje otoczenie? | Charakterystyka i przykłady |
|---|---|---|---|
| 0 | Brak automatyzacji | Kierowca | Ostrzeżenia lub chwilowe interwencje, np. ostrzeganie przed kolizją, AEB. |
| 1 | Wspomaganie kierowcy | Kierowca | System wspiera albo kierowanie, albo prędkość, np. adaptacyjny tempomat. |
| 2 | Częściowa automatyzacja | Kierowca | System wspiera jednocześnie kierowanie i prędkość; kierowca stale nadzoruje. |
| 3 | Warunkowa automatyzacja | System w ODD | System prowadzi w określonych warunkach i może zażądać przejęcia kontroli. |
| 4 | Wysoka automatyzacja | System w ODD | System nie wymaga kierowcy w swojej domenie, np. robotaxi w wyznaczonej strefie. |
| 5 | Pełna automatyzacja | System | Jazda w każdych warunkach drogowych możliwych dla człowieka; cel długoterminowy. |

*Źródło: opracowanie własne na podstawie [30] i [24].*

![Sześć poziomów: kto kieruje, kto obserwuje drogę, kto ratuje przy awarii](../../docs/assets/levels.pl.png)

*Rysunek nowy, z grudnia 2026.*

## 5. Architektura techniczna inteligentnego samochodu

### 5.1. Sensory i percepcja otoczenia

Podstawą inteligentnego samochodu jest zdolność do przekształcania sygnałów fizycznych w model sytuacji drogowej. Kamera dostarcza bogatej informacji semantycznej: barwy świateł, kształtów znaków, linii, gestów pieszych i kontekstu sceny. Radar mierzy odległość i prędkość względną obiektów, zachowując użyteczność w deszczu, mgle i przy ograniczonej widoczności. Lidar generuje trójwymiarową chmurę punktów, która pomaga ocenić geometrię otoczenia. Czujniki ultradźwiękowe są krótkiego zasięgu, ale przydatne podczas parkowania. GNSS, IMU, enkodery kół i mapy wysokiej rozdzielczości wspierają lokalizację. W nowoczesnych architekturach dochodzą także czujniki kabinowe, np. kamery monitorujące uwagę kierowcy.

Żaden czujnik nie jest idealny. Kamera może mieć problem z oślepieniem słońcem, zabrudzeniem obiektywu, nocą lub nietypowym oznakowaniem. Radar ma ograniczoną rozdzielczość kątową i może generować trudne do interpretacji odbicia. Lidar dostarcza precyzyjnej geometrii, ale bywa kosztowny, wrażliwy na warunki atmosferyczne i wymaga dużej przepustowości przetwarzania. GNSS nie zapewnia wystarczającej dokładności w tunelach i miejskich kanionach. Z tego powodu kluczowym pojęciem jest fuzja sensorów, czyli łączenie danych o różnej naturze, zasięgu, częstotliwości i niepewności. Przeglądy literatury podkreślają, że fuzja kamer, lidarów, radarów, GPS i IMU jest konieczna, aby zbudować stabilniejszy obraz otoczenia niż przy użyciu pojedynczej modalności [43; 29].

W praktyce fuzja sensorów może zachodzić na kilku poziomach. Fuzja niskiego poziomu łączy dane surowe lub prawie surowe, np. piksele i punkty lidarowe. Fuzja cech łączy reprezentacje wyekstrahowane przez sieci neuronowe, np. mapę BEV. Fuzja wysokiego poziomu łączy już rozpoznane obiekty, ich pozycje i prędkości. Im wcześniejszy poziom fuzji, tym większy potencjał wykorzystania informacji, ale też większe wymagania dotyczące kalibracji, synchronizacji czasowej i mocy obliczeniowej. W samochodzie, który porusza się z prędkością autostradową, opóźnienie przetwarzania jest parametrem bezpieczeństwa, a nie tylko wygody użytkownika.

**Tabela 2. Wybrane sensory i źródła danych w inteligentnym samochodzie**

| Źródło danych | Mocne strony | Ograniczenia | Typowe zastosowanie |
|---|---|---|---|
| Kamery | Bogata semantyka, znaki, linie, światła, piesi | Wrażliwość na oświetlenie, zabrudzenia i pogodę | Detekcja obiektów, segmentacja, rozpoznawanie znaków |
| Radar | Pomiar odległości i prędkości, odporność na mgłę i deszcz | Niższa rozdzielczość przestrzenna | ACC, AEB, śledzenie pojazdów |
| Lidar | Dokładna geometria 3D i pomiar odległości | Koszt, dane o dużej objętości, wpływ warunków atmosferycznych | Mapowanie, lokalizacja, detekcja 3D |
| Ultradźwięki | Niski koszt, skuteczność na krótkim dystansie | Mały zasięg i niska szczegółowość | Parkowanie, manewry przy małej prędkości |
| GNSS/IMU/enkodery | Lokalizacja i estymacja ruchu pojazdu | Dryft, zasłonięcie sygnału, błędy map | Nawigacja, lokalizacja, kontrola trajektorii |
| Moduły pokładowe | Dane eksploatacyjne, DTC, parametry rzeczywiste | Wymagają interpretacji i znajomości zależności między układami | Diagnostyka, predykcja usterek, samodiagnoza |
| V2X | Informacja spoza zasięgu sensorów pojazdu | Zależność od infrastruktury, standardów i zabezpieczeń | Ostrzeganie, kooperacyjne manewry, priorytet sygnalizacji |

*Źródło: opracowanie własne na podstawie [43], [29], [27] oraz Słupski et al. [32].*

![Czujniki z tabeli na jadącym samochodzie](../../docs/assets/sensors.pl.gif)

*Rysunek nowy, z grudnia 2026.*

### 5.2. Jednostki obliczeniowe i architektura elektryczno-elektroniczna

Rosnąca inteligencja pojazdu wymusza zmianę architektury elektryczno-elektronicznej. Tradycyjny samochód miał wiele rozproszonych sterowników ECU, połączonych magistralami CAN, LIN, FlexRay lub Automotive Ethernet. Pojazd inteligentny wymaga jednak znacznie większej przepustowości danych, synchronizacji czasu, akceleracji obliczeń AI, aktualizacji OTA i silnej separacji domen bezpieczeństwa. Dlatego producenci przechodzą w stronę architektur domenowych i zonalnych, w których lokalne kontrolery zbierają dane z czujników, a centralne komputery wykonują złożone obliczenia percepcji i planowania.

Współczesne platformy obliczeniowe wykorzystują CPU, GPU, akceleratory AI, układy bezpieczeństwa oraz systemy operacyjne czasu rzeczywistego. Przykładem jest NVIDIA DRIVE Hyperion, opisywana jako referencyjna platforma dla pojazdów przygotowanych do poziomu 4, łącząca zestaw kamer, radarów, lidar, ultradźwięki, komputery DRIVE i stos oprogramowania [27; 28]. Tego typu platforma pokazuje, że inteligentny samochód jest nie tylko pojazdem, lecz także mobilnym centrum danych pracującym na brzegu sieci.

Z punktu widzenia elektrotechniki istotne są także zasilanie, odprowadzanie ciepła, odporność elektromagnetyczna i niezawodność. Moduły AI pobierają znaczną moc i pracują w warunkach wibracji, zmian temperatury oraz zakłóceń. Ich awaria nie może prowadzić do utraty podstawowych funkcji bezpieczeństwa. W pojazdach elektrycznych dochodzi współpraca z systemem wysokiego napięcia, układem zarządzania baterią, przetwornicami DC/DC oraz strategią ładowania. Inteligencja pojazdu musi więc uwzględniać ograniczenia energetyczne i cieplne, nie tylko dokładność modelu neuronowego.

### 5.3. Lokalizacja, mapy wysokiej rozdzielczości i świadomość sytuacyjna

Sama detekcja obiektów nie wystarcza do bezpiecznej jazdy. Pojazd musi wiedzieć, gdzie znajduje się względem pasa ruchu, krawężników, skrzyżowań, sygnalizatorów, przejść dla pieszych i ograniczeń prędkości. Lokalizacja jest realizowana przez połączenie GNSS, pomiarów inercyjnych, odometrii, obserwacji punktów orientacyjnych oraz map wysokiej rozdzielczości. W prostych systemach nawigacyjnych błąd kilku metrów jest akceptowalny, ale dla automatyzacji jazdy różnica między pasami ruchu może decydować o poprawności manewru.

Mapy HD zawierają informacje niedostępne w klasycznej mapie drogowej: geometrię pasów, położenie znaków, sygnalizatorów, krawędzi jezdni, stref zatrzymania oraz elementów infrastruktury. Dzięki temu pojazd może porównywać obserwacje z oczekiwanym modelem świata. Jeżeli kamera rozpoznaje znak, a mapa wskazuje inne ograniczenie, system musi rozstrzygnąć konflikt. Jeżeli radar wykrywa obiekt w miejscu, gdzie mapa przewiduje barierę lub zaparkowany pojazd, percepcja musi ocenić, czy jest to przeszkoda dynamiczna, stała infrastruktura czy błąd pomiaru.

Mapy wysokiej rozdzielczości są szczególnie użyteczne dla systemów poziomu 4, ale jednocześnie wprowadzają zależność od aktualności danych. Roboty drogowe, tymczasowe objazdy, zmiana organizacji ruchu lub zasłonięty znak mogą sprawić, że mapa przestaje odpowiadać rzeczywistości. Dlatego inteligentny samochód nie może traktować mapy jako prawdy absolutnej. Powinien wykorzystywać ją jako warstwę kontekstu, a lokalne sensory jako aktualny dowód sytuacyjny. Technicznie oznacza to konieczność fuzji nie tylko sensorów, ale również modeli świata o różnej wiarygodności i czasie aktualizacji.

Świadomość sytuacyjna obejmuje także przewidywanie zachowań. Pojazd musi rozumieć, że dziecko przy krawężniku, autobus na przystanku i kierowca sygnalizujący zmianę pasa generują różne poziomy ryzyka. Modele predykcji trajektorii uczą się zależności między położeniem, prędkością, typem uczestnika ruchu i kontekstem drogowym. Jednak ich wyniki są probabilistyczne, dlatego system powinien planować manewry z marginesem bezpieczeństwa. W praktyce oznacza to, że najbardziej inteligentny manewr nie zawsze jest najkrótszy lub najszybszy, ale taki, który zachowuje rezerwę na błąd pomiaru i nietypową reakcję innego uczestnika.

## 6. Sztuczna inteligencja w percepcji, predykcji i sterowaniu

### 6.1. Computer vision i głębokie sieci neuronowe

Computer vision jest jedną z najważniejszych dziedzin AI w inteligentnych samochodach. Pojazd musi rozpoznawać pojazdy, pieszych, rowerzystów, motocykle, zwierzęta, znaki, sygnalizatory, pasy ruchu, krawężniki, przeszkody i wolną przestrzeń. Zadania te realizuje się przez detekcję obiektów, segmentację semantyczną, segmentację instancji, estymację głębi, śledzenie obiektów i predykcję ich przyszłego ruchu. W tradycyjnym podejściu stosowano ręcznie projektowane cechy obrazu, natomiast współczesne systemy wykorzystują głównie głębokie sieci neuronowe: CNN, transformery wizyjne, modele BEV oraz architektury multimodalne.

Uczenie głębokie jest atrakcyjne, ponieważ potrafi uczyć się z ogromnych zbiorów danych i rozpoznawać złożone wzorce, których trudno byłoby opisać ręcznymi regułami. Jednak w pojazdach autonomicznych sam wysoki wynik benchmarku nie wystarcza. Model musi działać w czasie rzeczywistym, zachowywać stabilność poza danymi treningowymi, informować o niepewności oraz nie generować niebezpiecznych decyzji w rzadkich przypadkach. Chen et al. [4] wskazują, że rośnie zainteresowanie podejściami end-to-end, w których model przekształca dane sensoryczne bezpośrednio w plan ruchu, ale takie rozwiązania stawiają szczególnie wysokie wymagania dotyczące interpretowalności, walidacji i bezpieczeństwa.

W praktyce przemysłowej często stosuje się architekturę hybrydową. Sieci neuronowe odpowiadają za percepcję i predykcję, natomiast planowanie i kontrola zawierają warstwy reguł bezpieczeństwa, ograniczeń fizycznych i formalnych mechanizmów nadzoru. Takie podejście zmniejsza ryzyko, że pojedynczy błąd klasyfikacji zostanie bezpośrednio przekształcony w niebezpieczny manewr. Jednocześnie rozwój generatywnych modeli wizyjnych, symulatorów i danych syntetycznych może ułatwić testowanie scenariuszy rzadkich, takich jak nietypowe zachowanie pieszego, prace drogowe lub chwilowe zasłonięcie znaku.

Istotnym problemem jest odporność na ataki i zakłócenia. Badania nad bezpieczeństwem computer vision pokazują, że sieci neuronowe mogą być podatne na przykłady adwersarialne, czyli celowo zmodyfikowane dane wejściowe prowadzące do błędnej klasyfikacji [22]. W kontekście samochodu może to dotyczyć nie tylko obrazów cyfrowych, lecz także fizycznych modyfikacji znaków, naklejek, świateł LED lub manipulacji danymi lidarowymi. Ibrahum, Hussain i Hong [14] podkreślają, że bezpieczeństwo głębokiego uczenia w pojazdach autonomicznych powinno być analizowane razem z podejściem SOTIF, ponieważ niebezpieczny może być zarówno błąd funkcjonalny, jak i sytuacja nieprzewidziana przez projektantów.

### 6.2. Systemy ADAS i sterowanie pojazdem

Systemy ADAS tworzą pomost między klasycznym pojazdem a pełną automatyzacją. Do najważniejszych należą: automatyczne hamowanie awaryjne AEB, ostrzeganie przed kolizją, adaptacyjny tempomat ACC, asystent utrzymania pasa ruchu, centrowanie na pasie, rozpoznawanie znaków, inteligentny asystent prędkości, monitorowanie martwego pola, asystent parkowania i monitorowanie zmęczenia lub uwagi kierowcy. NHTSA opisuje AEB jako system wykorzystujący czujniki do wykrycia zagrożenia z przodu i automatycznego hamowania, gdy kierowca nie reaguje [26].

ADAS nie jest tylko zestawem funkcji komfortu. W coraz większym stopniu staje się wymaganiem bezpieczeństwa. W Unii Europejskiej ogólne rozporządzenie dotyczące bezpieczeństwa pojazdów wprowadza obowiązkowe technologie, takie jak inteligentne wspomaganie prędkości, wykrywanie cofania, rejestrator danych zdarzenia i inne systemy bezpieczeństwa w nowych typach pojazdów [11]. W Stanach Zjednoczonych NHTSA sfinalizowała przepis wymagający automatycznego hamowania awaryjnego, w tym wykrywania pieszych, w nowych samochodach osobowych i lekkich ciężarówkach do września 2029 r. [26].

> **Uwaga, grudzień 2026.** Od 7 lipca 2024 roku wymagania unijne dotyczą wszystkich nowo rejestrowanych samochodów, a nie tylko nowych typów.

Sterowanie inteligentnym pojazdem obejmuje pętle podłużne i poprzeczne. Sterowanie podłużne reguluje prędkość, przyspieszenie i hamowanie, natomiast sterowanie poprzeczne odpowiada za tor jazdy, kąt skrętu i utrzymanie pasa. Warstwa planowania wyznacza trajektorię, a warstwa kontroli przekształca ją w sygnały do układów wykonawczych. W pojazdach drive-by-wire mechaniczne połączenie kierowcy z elementem wykonawczym jest wspierane lub zastępowane przez elektronikę, co zwiększa znaczenie redundancji, testów i norm bezpieczeństwa funkcjonalnego.

Jednym z problemów ADAS jest interakcja z człowiekiem. System częściowej automatyzacji może paradoksalnie zwiększyć ryzyko, jeżeli kierowca przestaje monitorować drogę, a system nie jest zaprojektowany do samodzielnego poradzenia sobie z sytuacją graniczną. Z tego powodu organizacje takie jak Euro NCAP i IIHS oceniają nie tylko skuteczność wspomagania, ale także zabezpieczenia przed nadużyciem, monitorowanie kierowcy i procedury awaryjne [8; 15]. Inteligentny samochód musi więc być projektowany jako układ człowiek-maszyna, a nie jako zamknięty algorytm.

### 6.3. Planowanie trasy i podejmowanie decyzji

Podejmowanie decyzji w inteligentnym samochodzie można podzielić na kilka poziomów. Planowanie globalne określa trasę od punktu początkowego do celu, podobnie jak klasyczna nawigacja. Planowanie zachowania wybiera manewr: jazdę za pojazdem, zmianę pasa, zatrzymanie, ustąpienie pierwszeństwa lub ominięcie przeszkody. Planowanie ruchu generuje trajektorię spełniającą ograniczenia geometryczne, dynamiczne i prawne. Kontrola wykonawcza przekształca trajektorię w sygnały sterujące.

Najtrudniejsza jest warstwa zachowania, ponieważ wymaga przewidywania intencji innych uczestników ruchu. Pieszy może wejść na przejście, pojazd obok może zmienić pas, rowerzysta może ominąć przeszkodę, a kierowca z drogi podporządkowanej może wymusić pierwszeństwo. System musi działać defensywnie, ale nie może być zbyt zachowawczy, ponieważ nadmiernie ostrożny pojazd blokowałby ruch i prowokował niebezpieczne zachowania innych. Z tego powodu decyzje są często oparte na modelach probabilistycznych, funkcjach kosztu, predykcji trajektorii i regułach ruchu drogowego.

Ważnym pojęciem jest manewr minimalnego ryzyka. Jeżeli system wykryje awarię, utratę lokalizacji, konflikt sensorów lub wyjście poza ODD, powinien przejść do stanu, który minimalizuje ryzyko dla pasażerów i otoczenia. Może to oznaczać bezpieczne zatrzymanie, włączenie świateł awaryjnych, zjazd na pobocze lub przekazanie kontroli kierowcy z odpowiednim czasem. Dla poziomu 3 kwestia przekazania kontroli jest szczególnie trudna, ponieważ kierowca może być formalnie zwolniony z monitorowania drogi, ale nadal musi odzyskać świadomość sytuacyjną w ograniczonym czasie.

Sztuczna inteligencja w planowaniu nie zastępuje praw fizyki. System musi uwzględniać przyczepność, masę pojazdu, opóźnienia elementów wykonawczych, stan opon, ograniczenia hamowania rekuperacyjnego, temperaturę baterii i warunki nawierzchni. Tutaj widoczne jest połączenie informatyki i elektrotechniki: algorytm decyzyjny może być poprawny logicznie, ale niebezpieczny, jeśli nie uwzględnia rzeczywistych ograniczeń napędu, układu hamulcowego lub zasilania.

### 6.4. Dane, symulacja i cykl życia modeli AI

Rozwój inteligentnego samochodu jest w dużym stopniu problemem danych. Pojazdy testowe i floty produkcyjne generują obrazy, chmury punktów, dane radarowe, logi magistral, trajektorie, interwencje kierowcy, zdarzenia awaryjne oraz informacje diagnostyczne. Surowe dane muszą zostać przefiltrowane, opisane, zanonimizowane i przypisane do scenariuszy. Największą wartość mają nie tylko godziny typowej jazdy, lecz przede wszystkim przypadki graniczne: nietypowy pieszy, nieczytelny znak, pojazd jadący pod prąd, zwierzę na drodze, odbicie radarowe lub błąd synchronizacji sensorów.

Uczenie modeli wymaga etykietowania danych, ale ręczne oznaczanie jest kosztowne i podatne na błędy. Dlatego stosuje się automatyczne etykietowanie wspierane przez modele, uczenie samonadzorowane, dane syntetyczne i symulację. Symulator pozwala powtarzać scenariusz wielokrotnie, zmieniać pogodę, oświetlenie, prędkości uczestników ruchu i parametry czujników. Nie zastępuje to jazdy rzeczywistej, ponieważ symulator jest uproszczeniem świata, ale pozwala szybciej badać scenariusze rzadkie oraz testować regresję po aktualizacji oprogramowania.

W cyklu życia modeli AI ważny jest MLOps, czyli zarządzanie wersjami danych, modeli, metryk, konfiguracji i wyników testów. Jeżeli producent aktualizuje model percepcji, musi wiedzieć, czy nowa wersja poprawia wykrywanie rowerzystów w deszczu, ale nie pogarsza wykrywania pieszych nocą. Tam, gdzie od modelu zależy bezpieczeństwo, nie wystarcza ogólna miara skuteczności. Potrzebne są metryki podzielone według scenariuszy, klas obiektów, warunków pogodowych, regionu, typu drogi i poziomu ryzyka.

Dodatkowym wyzwaniem jest dryft danych. Model trenowany na danych z jednego kraju może gorzej działać w innym, gdzie różnią się znaki, zachowania kierowców, oznakowanie pasów i typowe pojazdy. Model dobrze działający latem może mieć problemy zimą. Dlatego inteligentny samochód musi być rozwijany jako system uczący się organizacyjnie, ale nie może uczyć się w sposób niekontrolowany na drodze publicznej. Aktualizacje modeli powinny przechodzić kontrolowany proces walidacji, certyfikacji wewnętrznej i monitorowania po wdrożeniu.

## 7. Komunikacja V2X i pojazd jako element systemu transportowego

Inteligentny samochód nie musi polegać wyłącznie na własnych sensorach. Komunikacja V2X oznacza wymianę informacji między pojazdem a innymi pojazdami V2V, infrastrukturą V2I, pieszymi i urządzeniami mobilnymi V2P, siecią V2N oraz szerzej rozumianym otoczeniem. Dzięki temu pojazd może otrzymać informację o zagrożeniu znajdującym się poza linią widzenia, np. o gwałtownym hamowaniu pojazdu kilka aut dalej, nadjeżdżającej karetce, fazie sygnalizacji świetlnej lub śliskiej nawierzchni.

W Europie istotną rolę odgrywa ETSI Technical Committee on Intelligent Transport Systems, który rozwija standardy Cooperative ITS dla komunikacji pojazd-infrastruktura i pojazd-pojazd [7]. Równolegle rozwija się Cellular Vehicle-to-Everything C-V2X, wspierane przez 5GAA jako technologia mająca umożliwiać skalowalną łączność dla aplikacji bezpieczeństwa i kooperacyjnego transportu [1]. W komunikacji 5G NR-V2X ważne są niskie opóźnienia, wysoka niezawodność i możliwość komunikacji bezpośredniej w trybie sidelink, co jest istotne w gęstym ruchu i przy manewrach kooperacyjnych.

Zastosowania V2X obejmują ostrzeganie o awaryjnym hamowaniu, kooperacyjne włączanie się do ruchu, asystę na skrzyżowaniach, priorytet dla pojazdów uprzywilejowanych, dynamiczne ograniczenia prędkości, platooning oraz lepsze zarządzanie ruchem w mieście. W transporcie towarowym szczególnie interesujące są konwoje pojazdów ciężarowych, w których komunikacja między pojazdami pozwala utrzymywać mniejsze odstępy i stabilizować prędkość. Z punktu widzenia środowiska V2X może wspierać eco-driving, redukcję gwałtownych hamowań oraz lepsze wykorzystanie energii.

V2X nie powinno być jednak traktowane jako magiczne rozwiązanie problemu autonomii. Infrastruktura będzie wdrażana nierównomiernie, pojazdy różnych producentów muszą zachować interoperacyjność, a komunikaty muszą być zabezpieczone kryptograficznie. Pojazd nie może bezkrytycznie ufać sygnałowi zewnętrznemu, ponieważ fałszywy komunikat o przeszkodzie lub zielonym świetle mógłby spowodować zagrożenie. Dlatego V2X powinien rozszerzać percepcję i planowanie, ale decyzja końcowa musi uwzględniać spójność komunikatu z lokalnymi sensorami oraz regułami bezpieczeństwa.

Z punktu widzenia infrastruktury transportowej V2X zmienia rolę pojazdu. Samochód przestaje być wyłącznie odbiornikiem znaków i sygnałów, a staje się węzłem sieci, który może przesyłać informacje o warunkach ruchu, pogodzie, zdarzeniach, awariach i zajętości pasa. Dane te mogą zasilać systemy zarządzania ruchem miejskim, optymalizować czasy sygnalizacji i informować inne pojazdy o ryzyku. Wymaga to jednak jasnych zasad własności danych, anonimizacji oraz ograniczenia celu przetwarzania.

W przyszłości możliwa jest integracja inteligentnych pojazdów z inteligentną siecią energetyczną. Pojazdy elektryczne mogą planować ładowanie zależnie od obciążenia sieci, ceny energii, prognozy podróży i stanu baterii. W modelach vehicle-to-grid samochód może chwilowo oddawać energię do sieci, ale wymaga to kontroli degradacji baterii, zabezpieczeń elektrycznych i komunikacji z operatorem. Dla specjalności łączącej informatykę z elektrotechniką jest to obszar szczególnie istotny, ponieważ decyzje algorytmiczne wpływają na przepływ energii w rzeczywistych układach.

## 8. Diagnostyka, samodiagnoza i dane eksploatacyjne

W inteligentnym samochodzie diagnostyka jest równie ważna jak percepcja otoczenia. Pojazd ma dziesiątki lub setki sterowników, które monitorują napięcia, temperatury, ciśnienia, prądy, sygnały czujników, błędy komunikacji i parametry wykonawcze. Klasyczna diagnostyka OBD polega na odczycie kodów usterek i parametrów bieżących, ale w pojazdach inteligentnych rośnie znaczenie diagnostyki predykcyjnej, analizy trendów oraz automatycznej oceny, czy dany problem wpływa na dostępność funkcji ADAS lub ADS. Przykładowy odczyt parametrów z modułów pojazdu pokazano na rysunku 1.

![Tester z mapą modułów w samochodzie](../../docs/photos/tester_topology.webp)

**Rysunek 1. Odczyt parametrów pokładowych podczas diagnostyki pojazdu.**

*Źródło: opracowanie własne autorów.*

Słupski i Goleman [31] zwracają uwagę, że diagnostyka techniczna jest kluczowa zarówno dla napraw wykonywanych przez człowieka, jak i dla projektowania systemów samodiagnozy. Wybór właściwych parametrów eksploatacyjnych decyduje o tym, czy poszukiwanie usterki jest skuteczne. W praktyce samochodowej szczególnie trudne są usterki sporadyczne, zależne od temperatury, wilgoci, obciążenia elektrycznego lub stanu komunikacji między modułami. Odczyt samego kodu błędu może być niewystarczający, jeśli nie wiadomo, jakie parametry porównać i w jakich warunkach wykonać pomiar. Dostęp przez złącze OBD i tester serwisowy, widoczny na rysunku 2, stanowi punkt wyjścia do takiej analizy.

> **Uwaga, grudzień 2026.** Symulacja z tego repozytorium pokazuje taki przypadek. Przepływomierz, który zaniża, i nieszczelny dolot dają ten sam objaw: sterownik dodaje paliwa. Różnicę widać dopiero po zmianie warunków. Na biegu jałowym korekty wynoszą 25 % i 33 %, przy dużym przepływie powietrza 24 % i 2 %.

**Rysunek 2. Diagnostyka pojazdu przez złącze OBD i tester serwisowy.** *Zdjęcia tu nie ma, widać na nim twarze.*

*Źródło: opracowanie własne autorów.*

W pracy Słupski et al. [32] zaproponowano alternatywną metodę diagnostyczną, w której moduły pokładowe traktowane są jako miejsce pozyskiwania niezbędnych parametrów eksploatacyjnych przy trudnych usterkach. To podejście jest bliskie idei inteligentnego pojazdu: zamiast polegać wyłącznie na zewnętrznym przyrządzie, wykorzystuje się dane już dostępne w sieci pojazdu. Zbliżony problem opisują Słupski, Lipsha, Kril i Salo [33], zwracając uwagę na trudności interpretacji błędów generowanych przez systemy samodiagnozy w motoryzacji. Jeżeli dane z modułów nie wystarczają, analizę uzupełnia się pomiarami sygnałów elektrycznych, czego przykładem jest rysunek 3.

![Oscyloskop na otwartej komorze silnika](../../docs/photos/oscilloscope_engine_bay.webp)

**Rysunek 3. Pomiary oscyloskopowe sygnałów w komorze silnika.**

*Źródło: opracowanie własne autorów.*

Diagnostyka ma również wymiar bezpieczeństwa funkcjonalnego. Jeżeli kamera jest zasłonięta, radar zgłasza błąd, moduł hamulcowy pracuje w trybie awaryjnym albo komunikacja Ethernet traci pakiety, pojazd powinien ograniczyć dostępność funkcji automatyzacji. System inteligentny musi nie tylko działać, kiedy wszystko jest sprawne, ale także rozpoznawać degradację i informować użytkownika o ograniczeniach. W samochodzie poziomu 2 może to oznaczać wyłączenie centrowania na pasie, a w systemie poziomu 4 przejście do manewru minimalnego ryzyka. Dlatego weryfikacja instalacji elektrycznej i połączeń, pokazana na rysunku 4, pozostaje praktycznie ważna również w pojazdach nasyconych oprogramowaniem.

![Dłonie przy wiązce przewodów](../../docs/photos/wiring_check.webp)

**Rysunek 4. Prace przy instalacji elektrycznej i weryfikacja połączeń.**

*Źródło: opracowanie własne autorów.*

Diagnostyka generuje duże ilości danych, co otwiera możliwości dla AI, ale także problemy prywatności i cyberbezpieczeństwa. Dane eksploatacyjne mogą ujawniać styl jazdy, lokalizację, stan techniczny, historię napraw i zachowanie kierowcy. Dlatego inteligentna diagnostyka powinna być projektowana zgodnie z zasadą minimalizacji danych, kontroli dostępu i jednoznacznej odpowiedzialności za interpretację wyniku. W przeciwnym razie system predykcyjny może stać się czarną skrzynką, której wskazania są trudne do zweryfikowania przez serwis lub użytkownika.

## 9. Cyberbezpieczeństwo, niezawodność i bezpieczeństwo funkcjonalne

Im bardziej samochód jest połączony i programowalny, tym większa jest jego powierzchnia ataku. Potencjalne punkty wejścia obejmują interfejs OBD, system infotainment, Bluetooth, Wi-Fi, modem komórkowy, aplikację mobilną, aktualizacje OTA, komunikację V2X, czujniki percepcyjne oraz łańcuch dostaw oprogramowania. W przypadku inteligentnego samochodu cyberatak może mieć skutki fizyczne: zmianę danych z czujnika, blokadę funkcji, nieautoryzowany dostęp do pojazdu, zakłócenie hamowania lub błędną decyzję systemu.

Podstawową normą dotyczącą cyberbezpieczeństwa pojazdów jest ISO/SAE 21434:2021. Określa ona wymagania inżynierii cyberbezpieczeństwa dla systemów elektrycznych i elektronicznych w całym cyklu życia pojazdu: od koncepcji, przez rozwój, produkcję, eksploatację, konserwację, aż po wycofanie z użycia [16]. W praktyce oznacza to konieczność analizy zagrożeń i ryzyka, projektowania zabezpieczeń, testów bezpieczeństwa, monitorowania podatności oraz zarządzania aktualizacjami. UNECE R155 wymaga systemu zarządzania cyberbezpieczeństwem, a UNECE R156 dotyczy systemu zarządzania aktualizacjami oprogramowania [38; 39].

Cyberbezpieczeństwo pojazdu nie polega tylko na szyfrowaniu. Obejmuje separację domen, bezpieczny rozruch, podpisy cyfrowe aktualizacji, uwierzytelnianie komunikatów, monitoring anomalii, segmentację sieci, ochronę kluczy, procedury reagowania na incydenty i bezpieczne wycofywanie funkcji. Kifor i Popescu [18] wskazują, że szybki wzrost liczby publikacji o automotive cybersecurity wynika z rosnącej złożoności systemów cyberfizycznych, rozszerzającej się powierzchni ataku, integracji AI i wymagań regulacyjnych.

Niezależnie od cyberbezpieczeństwa istnieje obszar bezpieczeństwa funkcjonalnego. ISO 26262 dotyczy zagrożeń wynikających z awarii systemów elektrycznych i elektronicznych, natomiast ISO 21448 SOTIF dotyczy bezpieczeństwa zamierzonej funkcji, czyli ryzyka wynikającego z ograniczeń funkcji nawet wtedy, gdy nie ma klasycznej awarii [17]. Przykład SOTIF to sytuacja, w której kamera działa poprawnie technicznie, ale algorytm nie rozpoznaje nietypowego oznakowania lub pieszy jest częściowo zasłonięty. Dla pojazdów inteligentnych oba podejścia są komplementarne: trzeba zapobiegać awariom, ale także rozpoznawać ograniczenia poprawnie działających algorytmów.

> **Uwaga, grudzień 2026.** Pozycja [17] to ISO 21448. Norma ISO 26262 nie ma w bibliografii własnego wpisu.

Walidacja inteligentnego samochodu jest jednym z największych wyzwań. Nie da się przetestować wszystkich możliwych scenariuszy drogowych wyłącznie przez jazdę po drogach publicznych. Potrzebne są testy symulacyjne, testy na torach, analiza danych flotowych, scenariusze krytyczne, formalne wymagania bezpieczeństwa i procedury monitorowania po wdrożeniu. Dodatkowo modele AI mogą ulegać zmianom po aktualizacjach, co wymaga kontroli wersji, regresji testów i dokumentacji. Inteligentny samochód nie jest produktem zamkniętym w dniu sprzedaży; jest systemem rozwijanym przez cały cykl życia.

Szczególnie ważnym elementem są aktualizacje OTA. Pozwalają one usuwać podatności, poprawiać algorytmy i dodawać funkcje bez wizyty w serwisie, ale jednocześnie stwarzają ryzyko błędnego wdrożenia oprogramowania do dużej floty. Aktualizacja musi być podpisana, sprawdzona, możliwa do wycofania i zgodna z konfiguracją konkretnego pojazdu. W systemach krytycznych dla bezpieczeństwa nie można zakładać, że każda nowa wersja jest automatycznie lepsza. Potrzebny jest mechanizm stopniowego wdrażania, obserwacji metryk i szybkiego reagowania.

Odrębnym problemem jest bezpieczeństwo łańcucha dostaw. Inteligentny samochód składa się z komponentów wielu producentów: czujników, sterowników, bibliotek kryptograficznych, systemów operacyjnych, map, modemów i usług chmurowych. Podatność w jednym komponencie może wpłynąć na cały pojazd. Dlatego dokumentacja SBOM, analiza zależności, audyty dostawców i procedury zgłaszania podatności stają się częścią inżynierii motoryzacyjnej. W praktyce producent samochodu musi zarządzać nie tylko własnym kodem, ale również ekosystemem partnerów.

Cyberbezpieczeństwo łączy się z prywatnością. Samochód inteligentny może przetwarzać dane lokalizacji, obraz z kamer, nagrania z kabiny, styl jazdy, kontakty telefonu, historię ładowania i parametry techniczne. Nawet jeżeli dane są używane do poprawy bezpieczeństwa, muszą być przetwarzane proporcjonalnie. W europejskim kontekście oznacza to zgodność z zasadami ochrony danych osobowych: minimalizacją, ograniczeniem celu, przejrzystością i kontrolą dostępu. Użytkownik powinien wiedzieć, jakie dane są zbierane i kiedy są przesyłane poza pojazd.

**Tabela 3. Wybrane normy i regulacje ważne dla inteligentnych samochodów**

| Dokument | Zakres | Znaczenie dla pojazdów inteligentnych |
|---|---|---|
| SAE J3016 | Poziomy automatyzacji jazdy | Ujednolica pojęcia L0-L5, ODD i odpowiedzialność kierowcy/systemu. |
| ISO 26262 | Bezpieczeństwo funkcjonalne E/E | Analiza ryzyka awarii i wymagania dla systemów bezpieczeństwa. |
| ISO 21448 | SOTIF | Ryzyko ograniczeń funkcji i scenariuszy nieprzewidzianych mimo braku awarii. |
| ISO/SAE 21434 | Cybersecurity engineering | Zarządzanie ryzykiem cyberbezpieczeństwa w cyklu życia pojazdu. |
| UNECE R155/R156 | Cyberbezpieczeństwo i aktualizacje | Wymagania CSMS i SUMS dla producentów i homologacji. |
| UNECE R157 | ALKS | Regulacja dla zautomatyzowanego utrzymania pasa w określonych warunkach. |
| EU 2019/2144 i 2022/1426 | Bezpieczeństwo ogólne i ADS | Ramy homologacji funkcji automatyzacji i pojazdów w UE. |
| EU AI Act 2024/1689 | Regulacja AI oparta na ryzyku | Wymagania dla systemów wysokiego ryzyka, w tym bezpieczeństwa i nadzoru. |

*Źródło: opracowanie własne na podstawie [30], [16; 17], [38; 39; 40], [11; 12] oraz [9].*

## 10. Aspekty prawne i etyczne

Prawo dotyczące inteligentnych samochodów rozwija się wolniej niż technologia, ale w ostatnich latach nastąpił wyraźny postęp. W Unii Europejskiej rozporządzenie 2019/2144 stworzyło ramy dla obowiązkowych systemów bezpieczeństwa i dla pojazdów zautomatyzowanych. Rozporządzenie wykonawcze 2022/1426 określa procedury i wymagania homologacji typu dla systemów zautomatyzowanej jazdy w pojazdach w pełni zautomatyzowanych [9]. Oznacza to, że producent nie może opierać się wyłącznie na deklaracji marketingowej; musi wykazać spełnienie wymagań technicznych, bezpieczeństwa i dokumentacji.

Nowy wymiar wprowadza EU AI Act, czyli rozporządzenie 2024/1689 ustanawiające harmonizowane zasady dotyczące sztucznej inteligencji. Akt opiera się na podejściu ryzyka i obejmuje systemy wysokiego ryzyka, w tym AI stosowaną jako komponent bezpieczeństwa w obszarach krytycznych, takich jak transport [12; 10]. Dla inteligentnych samochodów oznacza to konieczność zarządzania ryzykiem, jakości danych, dokumentacji technicznej, nadzoru człowieka, odporności i monitorowania po wdrożeniu. Prawo AI nie zastępuje homologacji pojazdów, ale uzupełnia ją w zakresie algorytmów i danych.

> **Uwaga, grudzień 2026.** Dokładniej: do pojazdów z homologacją (rozporządzenie 2019/2144) akt o AI stosuje się wprost tylko w małej części, zob. art. 2 ust. 2 i załącznik I, sekcja B. Wymagania dla systemów wysokiego ryzyka mają trafić do nich przez przepisy o homologacji.

Jednym z najtrudniejszych problemów jest odpowiedzialność. W pojeździe poziomu 2 odpowiedzialność za nadzór ponosi kierowca, nawet jeśli system wykonuje część zadań. W pojeździe poziomu 3 odpowiedzialność przesuwa się częściowo na producenta w czasie, gdy system działa w ODD. W poziomie 4 pasażer może w ogóle nie być kierowcą. W razie wypadku pojawiają się pytania o winę: czy zawinił użytkownik, producent pojazdu, dostawca czujnika, dostawca mapy, twórca oprogramowania, operator floty, infrastruktura czy serwis? Odpowiedź wymaga rejestracji danych, audytu oprogramowania i jasnych procedur prawnych.

> **Uwaga, grudzień 2026.** Ten akapit nie ma źródeł. Kto odpowiada za wypadek na poziomie 3, zależy od prawa danego kraju.

Etyka autonomicznych pojazdów bywa sprowadzana do tzw. dylematów wagonika, ale w praktyce ważniejsze są bardziej codzienne kwestie: czy system równo rozpoznaje pieszych o różnym wyglądzie, czy nie faworyzuje płynności ruchu kosztem niechronionych uczestników, jak wyjaśnia decyzje, jak chroni prywatność, czy nie zachęca do większej liczby podróży samochodem oraz jak wpływa na pracę kierowców zawodowych. Badanie Moral Machine pokazało, że preferencje moralne dotyczące decyzji pojazdów autonomicznych różnią się między kulturami [2]. Wniosek nie jest taki, że samochód ma rozwiązywać filozoficzne eksperymenty, lecz że społeczna akceptacja wymaga przejrzystości, debaty i regulacji.

Ważnym aspektem etycznym jest komunikacja z użytkownikiem. Nazwa funkcji, grafika w interfejsie i komunikaty ostrzegawcze wpływają na to, co kierowca uważa za możliwe. Jeżeli system poziomu 2 jest przedstawiany jako niemal autonomiczny, kierowca może przecenić jego kompetencje. Dlatego producenci powinni unikać nazw i opisów sugerujących pełną autonomię tam, gdzie wymagany jest stały nadzór. Oficjalna strona Tesla opisuje Full Self-Driving (Supervised) jako funkcję działającą pod nadzorem kierowcy, co dobrze pokazuje napięcie między ambicją technologiczną a odpowiedzialnym opisem ograniczeń [35].

## 11. Przykłady firm i technologii

Rynek inteligentnych samochodów jest zróżnicowany. Niektóre firmy koncentrują się na systemach poziomu 2 dla samochodów prywatnych, inne rozwijają geograficznie ograniczone usługi robotaxi, a jeszcze inne dostarczają platformy obliczeniowe lub kompletne stosy oprogramowania. Porównanie firm wymaga ostrożności, ponieważ różnią się ODD, modelem biznesowym, odpowiedzialnością, zestawem sensorów i skalą wdrożenia.

Tesla jest najbardziej rozpoznawalnym przykładem strategii opartej na masowej flocie pojazdów konsumenckich i podejściu wizyjnym. Funkcja Full Self-Driving (Supervised) może wykonywać wiele manewrów pod nadzorem, ale producent podkreśla, że kierowca musi pozostawać odpowiedzialny i gotowy do interwencji [35]. Jest to więc przykład zaawansowanego ADAS poziomu 2, a nie pełnej autonomii konsumenckiej. Waymo reprezentuje inną strategię: poziom 4 w ograniczonych geograficznie obszarach, z usługą przewozu pasażerów bez kierowcy w wybranych miastach. Badanie [19] analizujące 56,7 mln mil jazdy bez kierowcy (rider-only) wskazuje statystycznie istotne redukcje wybranych kategorii zdarzeń w porównaniu z wynikami ludzi za kierownicą, przy czym wyniki należy interpretować w kontekście konkretnych miast, typów dróg i ODD.

Mercedes-Benz i BMW pokazują drogę producentów premium do poziomu 3. Mercedes DRIVE PILOT jest certyfikowany jako system SAE Level 3 w określonych warunkach, m.in. w wybranych jurysdykcjach USA i w Niemczech [21; 20]. BMW informowało w 2024 r. o połączeniu funkcji Level 2 Highway Assistant i Level 3 Personal Pilot L3 w BMW serii 7, co pokazuje trend współistnienia różnych poziomów automatyzacji w jednym pojeździe [3].

> **Uwaga, grudzień 2026.** To stan z maja 2026 roku. Oferta systemów poziomu 3 szybko się zmienia i nie została teraz sprawdzona ponownie.

Toyota rozwija zarówno systemy bezpieczeństwa Toyota Safety Sense, jak i koncepcję Guardian, w której automatyka działa jako zabezpieczenie wspierające kierowcę, oraz Chauffeur jako badawczy kierunek wyższej autonomii [37; 36]. NVIDIA i Mobileye są przykładami dostawców technologii. NVIDIA dostarcza platformy obliczeniowe i referencyjne architektury sensorów, natomiast Mobileye rozwija SuperVision i Chauffeur jako skalowalne rozwiązania ADAS i autonomii [27; 23].

Różnice między firmami pokazują, że nie istnieje jedna uniwersalna ścieżka do inteligentnego samochodu. Podejście konsumenckie pozwala szybciej zbierać dane z dużej floty, ale wymaga bardzo jasnego komunikowania, że kierowca nadal nadzoruje jazdę. Podejście robotaxi ogranicza obszar działania, lecz może mocniej kontrolować warunki eksploatacji, serwis, czyszczenie sensorów, aktualizacje i zdalne monitorowanie floty. Podejście dostawców platform skraca czas wejścia producentów na rynek, ale zwiększa znaczenie integracji i odpowiedzialności między podmiotami.

Warto również zauważyć, że producenci coraz częściej konkurują nie tylko mechaniką pojazdu, lecz także jakością oprogramowania. Funkcje ADAS, aktualizacje, interfejs człowiek-maszyna, stabilność aplikacji mobilnej i dostępność usług chmurowych wpływają na ocenę samochodu podobnie jak osiągi silnika. To przesunięcie zmienia kompetencje potrzebne w branży motoryzacyjnej: obok konstruktorów mechanicznych i elektryków potrzebni są specjaliści od AI, danych, cyberbezpieczeństwa, systemów wbudowanych i walidacji.

**Tabela 4. Przykłady firm i technologii inteligentnych samochodów**

| Firma | Przykład technologii | Charakterystyka |
|---|---|---|
| Tesla | Autopilot, FSD (Supervised) | Zaawansowane funkcje poziomu 2 wymagające stałego nadzoru kierowcy; silny nacisk na kamery i dane flotowe. |
| Waymo | Waymo Driver | Usługa robotaxi poziomu 4 w ograniczonych obszarach; wyznaczone strefy i intensywne testy bezpieczeństwa. |
| Mercedes-Benz | DRIVE PILOT | System SAE Level 3 dla określonych warunków i rynków; nacisk na certyfikację i odpowiedzialność systemu w ODD. |
| BMW | Highway Assistant, Personal Pilot L3 | Połączenie funkcji poziomu 2 i 3 w wybranych pojazdach, zależnie od warunków i homologacji. |
| Toyota | Toyota Safety Sense, Guardian | Strategia wspierania kierowcy i traktowania automatyki jako warstwy bezpieczeństwa. |
| NVIDIA | DRIVE Hyperion | Referencyjna platforma obliczeniowa i sensorowa dla ADAS/AV, z akceleracją AI i symulacją. |
| Mobileye | SuperVision, Chauffeur | Dostawca technologii ADAS i autonomii opartych na kamerach, mapach i modelach odpowiedzialnej jazdy. |

*Źródło: opracowanie własne na podstawie [35], [41], [19], [21], [3], [37], [27] i [23].*

## 12. Zalety, ograniczenia i wpływ na przyszłość transportu

Najczęściej wskazywaną zaletą inteligentnych samochodów jest potencjał poprawy bezpieczeństwa. System nie męczy się, nie korzysta z telefonu, może reagować szybciej niż człowiek i może obserwować kilka kierunków jednocześnie. Automatyczne hamowanie, ostrzeganie przed kolizją, monitorowanie martwego pola i utrzymanie pasa już dziś zmniejszają ryzyko określonych typów zdarzeń. W przypadku systemów poziomu 4 dodatkową korzyścią może być konsekwentne przestrzeganie ODD, ciągłe uczenie z danych flotowych i brak zachowań agresywnych typowych dla części kierowców.

Drugą zaletą jest dostępność mobilności. Pojazdy autonomiczne mogą w przyszłości pomóc osobom starszym, osobom z niepełnosprawnościami oraz mieszkańcom obszarów o słabszym transporcie publicznym. W logistyce mogą zwiększyć wykorzystanie pojazdów, ograniczyć przestoje i poprawić planowanie dostaw. W pojazdach elektrycznych inteligentne zarządzanie trasą, prędkością i energią może zmniejszać zużycie baterii, planować ładowanie i ograniczać obciążenia szczytowe.

Korzyści środowiskowe są jednak warunkowe. Przeglądy literatury wskazują, że pojazdy połączone i zautomatyzowane mogą obniżać zużycie energii dzięki eco-driving, płynniejszemu ruchowi, platooningowi i lepszemu planowaniu, ale efekty zależą od udziału pojazdów w ruchu, sposobu użytkowania, elektryfikacji, infrastruktury i popytu na podróże [34; 13]. Jeżeli autonomia obniży koszt czasu podróży i zachęci do dłuższych przejazdów pustymi pojazdami, część korzyści może zostać utracona. Inteligentny samochód nie zastępuje więc inteligentnej polityki transportowej.

Ograniczenia technologiczne są nadal poważne. Systemy percepcji mają trudności z rzadkimi przypadkami: robotami drogowymi, nietypowymi gestami policjanta, śniegiem zasłaniającym pasy, niejednoznacznym zachowaniem pieszych, tymczasową organizacją ruchu i obiektami, których nie było w danych treningowych. Pojazd musi także działać w długim ogonie scenariuszy, których częstość jest mała, ale konsekwencje mogą być wysokie. Problemem jest również koszt sensorów, energii obliczeniowej i walidacji, szczególnie dla pojazdów konsumenckich.

Istnieją także ograniczenia społeczne. Część użytkowników obawia się utraty kontroli, części przeszkadza monitorowanie kabiny i lokalizacji, a część nie ufa decyzjom algorytmów. Kierowcy zawodowi mogą traktować autonomię jako zagrożenie dla pracy. Miasta mogą obawiać się większego zatłoczenia, jeżeli robotaxi będą konkurować z transportem publicznym zamiast go uzupełniać. Przyszłość inteligentnych samochodów zależy więc nie tylko od dokładności detekcji obiektów, lecz także od regulacji, ekonomii, zaufania społecznego i integracji z systemem transportowym.

Najbardziej realistyczny scenariusz najbliższych lat to dalszy rozwój funkcji ADAS w pojazdach prywatnych, stopniowe rozszerzanie poziomu 3 w warunkach autostradowych oraz rozwój poziomu 4 w ograniczonych usługach flotowych. Pełny poziom 5 pozostaje celem długoterminowym, ponieważ wymagałby działania w praktycznie wszystkich warunkach drogowych i pogodowych.

Wpływ na bezpieczeństwo ruchu drogowego będzie zależał od tego, czy inteligentne funkcje będą projektowane jako systemy wspierające odpowiedzialne zachowanie, czy jako elementy budujące fałszywe poczucie nieomylności. System AEB może ograniczyć skutki nieuwagi, ale nie zastąpi właściwej prędkości. Asystent pasa może pomóc podczas długiej jazdy, ale nie powinien zachęcać do oderwania wzroku od drogi. Automatyzacja może zmniejszać liczbę błędów ludzkich, ale wprowadza nowe typy błędów: niewłaściwe ODD, złą kalibrację, nieczytelny interfejs i nieprzewidziane interakcje człowiek-system.

Wpływ środowiskowy również nie jest jednoznaczny. Inteligentne pojazdy mogą jeździć płynniej, dobierać ekonomiczną prędkość, unikać niepotrzebnego przyspieszania i planować ładowanie. Mogą jednak zwiększyć liczbę kilometrów przejechanych przez pojazdy, jeżeli przejazd stanie się tańszy lub wygodniejszy.

W przemyśle motoryzacyjnym inteligentne samochody przyspieszą przejście od produktu mechanicznego do usługi aktualizowanej cyfrowo. Pojazd będzie oceniany przez pryzmat funkcji dostępnych po zakupie, jakości aktualizacji, ochrony danych i zdolności producenta do reagowania na incydenty. To oznacza, że przewaga konkurencyjna będzie zależała od całego cyklu życia oprogramowania, a nie tylko od premiery modelu. Dla uczelni technicznych tworzy to zapotrzebowanie na absolwentów, którzy rozumieją jednocześnie hardware, software i odpowiedzialność społeczną systemów AI.

## 13. Zakończenie

Inteligentne samochody są jednym z najważniejszych przykładów zastosowania sztucznej inteligencji w systemach technicznych wysokiego ryzyka. Ich rozwój pokazuje, że AI nie działa w izolacji: jest powiązana z sensorami, układami elektrycznymi, komunikacją, diagnostyką, sterowaniem, cyberbezpieczeństwem, normami i odpowiedzialnością prawną. Najważniejszym wnioskiem jest to, że inteligencja pojazdu nie oznacza wyłącznie samodzielnego prowadzenia. Obejmuje także wspomaganie kierowcy, rozpoznawanie otoczenia, monitorowanie stanu technicznego, predykcję usterek, komunikację z infrastrukturą i bezpieczne reagowanie na awarie.

Potencjał rozwoju jest bardzo duży. ADAS już dziś poprawia komfort i może ograniczać część wypadków, a systemy poziomu 4 pokazują, że w ograniczonych domenach można budować usługi bez kierowcy. Rozwój głębokiego uczenia, fuzji sensorów, platform obliczeniowych, V2X i symulacji zwiększa możliwości techniczne. Jednocześnie najlepsze wyniki pojawiają się tam, gdzie zakres działania jest jasno zdefiniowany, a system jest projektowany wraz z procedurami bezpieczeństwa i nadzoru.

Największe wyzwania technologiczne to odporna percepcja w trudnych warunkach, walidacja rzadkich scenariuszy, interpretowalność modeli AI, zarządzanie aktualizacjami, diagnostyka degradacji sensorów oraz zapewnienie bezpieczeństwa funkcjonalnego i cyberbezpieczeństwa przez cały cykl życia pojazdu. Największe wyzwania prawne dotyczą odpowiedzialności, homologacji, dostępu do danych zdarzeń i zgodności z regulacjami AI. Największe wyzwania społeczne obejmują zaufanie, prywatność, wpływ na pracę i integrację z transportem publicznym.

W perspektywie kierunku Inżynierskie zastosowania informatyki w elektrotechnice inteligentny samochód jest szczególnie wartościowym tematem, ponieważ łączy programowanie, sztuczną inteligencję, elektronikę, elektrotechnikę, energetykę pojazdów, systemy pomiarowe i diagnostykę. Przyszłość tej dziedziny będzie należała do inżynierów, którzy potrafią myśleć jednocześnie o algorytmie, czujniku, zasilaniu, komunikacji, normie bezpieczeństwa i rzeczywistym użytkowniku drogi.

## Bibliografia

> **Uwaga, grudzień 2026.** Spis jest taki jak w oryginale. Pozycja [25] nie jest cytowana w tekście, a adres w [33] prowadzi do listy rozdziałów, nie do rozdziału. Więcej na [liście źródeł](../../reading-list.pl.md).

[1] 5G Automotive Association. (n.d.). 5G-V2X onward. Pobrano 31 maja 2026 r. z https://5gaa.org/5g-technology/

[2] Awad, E., Dsouza, S., Kim, R., Schulz, J., Henrich, J., Shariff, A., Bonnefon, J.-F., & Rahwan, I. (2018). The Moral Machine experiment. Nature, 563, 59-64. https://doi.org/10.1038/s41586-018-0637-6

[3] BMW Group. (2024, 25 czerwca). Road to autonomous driving: BMW is the first car manufacturer to receive approval for the combination of Level 2 and Level 3. https://www.bmwgroup.com/en/news/general/2024/automated-driving.html

[4] Chen, L., Wu, P., Chitta, K., Jaeger, B., Geiger, A., & Li, H. (2024). End-to-end autonomous driving: Challenges and frontiers. IEEE Transactions on Pattern Analysis and Machine Intelligence, 46(12), 10164-10183. https://doi.org/10.1109/TPAMI.2024.3435937

[5] DARPA. (n.d.). Grand Challenge. Pobrano 31 maja 2026 r. z https://www.darpa.mil/about/innovation-timeline/grand-challenge

[6] DARPA. (2007). DARPA Urban Challenge. https://www.darpa.mil/node/2028

[7] ETSI. (n.d.). Technical Committee Intelligent Transport Systems. Pobrano 31 maja 2026 r. z https://www.etsi.org/committee/its

[8] Euro NCAP. (2024). Assisted driving: Test and assessment protocol, version 2.0. https://www.euroncap.com/media/79863/euro-ncap-ad-test-and-assessment-protocol-v20.pdf

[9] European Commission. (2022). Commission Implementing Regulation (EU) 2022/1426 of 5 August 2022. EUR-Lex. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022R1426

[10] European Commission. (n.d.). AI Act. Pobrano 31 maja 2026 r. z https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai

[11] European Parliament and Council. (2019). Regulation (EU) 2019/2144 on type-approval requirements for motor vehicles and their trailers. Official Journal of the European Union.

[12] European Parliament and Council. (2024). Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence. Official Journal of the European Union.

[13] Faghihian, H., & Sargolzaei, A. (2023). Energy efficiency of connected autonomous vehicles: A review. Electronics, 12(19), 4086. https://doi.org/10.3390/electronics12194086

[14] Ibrahum, A. D. M., Hussain, M., & Hong, J.-E. (2025). Deep learning adversarial attacks and defenses in autonomous vehicles: A systematic literature review from a safety perspective. Artificial Intelligence Review, 58, Article 28. https://doi.org/10.1007/s10462-024-11014-8

[15] Insurance Institute for Highway Safety. (2024). Safeguards for partial driving automation: Test protocol and rating guidelines. https://www.iihs.org/media/d01ff4e0-50ba-4199-8e0f-c1ef8c3b18e1/ql-Ovw/Ratings/Protocols/current/automation_safeguards_test_and_rating_protocol_V1.pdf

[16] ISO. (2021). ISO/SAE 21434:2021 Road vehicles - Cybersecurity engineering. https://www.iso.org/standard/70918.html

[17] ISO. (2022). ISO 21448:2022 Road vehicles - Safety of the intended functionality. https://www.iso.org/standard/77490.html

[18] Kifor, C. V., & Popescu, A. (2024). Automotive cybersecurity: A survey on frameworks, standards, and testing and monitoring technologies. Sensors, 24(18), 6139. https://doi.org/10.3390/s24186139

[19] Kusano, K. D., Scanlon, J. M., Chen, Y.-H., McMurry, T. L., Gode, T., & Victor, T. (2025). Comparison of Waymo Rider-Only crash rates by crash type to human benchmarks at 56.7 million miles. Traffic Injury Prevention, 26(S1), S8-S20. https://doi.org/10.1080/15389588.2025.2499887

[20] Mercedes-Benz Group. (2024, 16 grudnia). DRIVE PILOT: Automated driving up to 95 km/h on German motorways. https://group.mercedes-benz.com/technologie/autonomes-fahren/fahren/drive-pilot-95-kmh.html

[21] Mercedes-Benz USA. (n.d.). DRIVE PILOT automated driving. Pobrano 31 maja 2026 r. z https://www.mbusa.com/en/drive-pilot

[22] Meyers, C., Löfstedt, T., & Elmroth, E. (2023). Safety-critical computer vision: An empirical survey of adversarial evasion attacks and defenses on computer vision systems. Artificial Intelligence Review, 56, 217-251. https://doi.org/10.1007/s10462-023-10521-4

[23] Mobileye. (n.d.). Mobileye Chauffeur. Pobrano 31 maja 2026 r. z https://www.mobileye.com/solutions/chauffeur/

[24] National Highway Traffic Safety Administration. (n.d.-a). Driver assistance technologies. Pobrano 31 maja 2026 r. z https://www.nhtsa.gov/vehicle-safety/driver-assistance-technologies

[25] National Highway Traffic Safety Administration. (n.d.-b). Automated vehicle safety. Pobrano 31 maja 2026 r. z https://www.nhtsa.gov/vehicle-safety/automated-vehicles-safety

[26] National Highway Traffic Safety Administration. (2024, 29 kwietnia). NHTSA finalizes rule on automatic emergency braking. https://www.nhtsa.gov/press-releases/nhtsa-fmvss-127-automatic-emergency-braking-reduce-crashes

[27] NVIDIA. (n.d.-a). NVIDIA DRIVE Hyperion. Pobrano 31 maja 2026 r. z https://www.nvidia.com/en-gb/solutions/autonomous-vehicles/drive-hyperion/

[28] NVIDIA. (n.d.-b). Hardware for self-driving cars. Pobrano 31 maja 2026 r. z https://www.nvidia.com/en-gb/self-driving-cars/drive-platform/hardware/

[29] Qian, H., Wang, M., Zhu, M., & Wang, H. (2025). A review of multi-sensor fusion in autonomous driving. Sensors, 25(19), 6033. https://doi.org/10.3390/s25196033

[30] SAE International. (2021). Taxonomy and definitions for terms related to driving automation systems for on-road motor vehicles (SAE Standard J3016_202104). https://www.sae.org/standards/content/j3016_202104/

[31] Słupski, S. M., & Goleman, R. (2023). Selection of operating parameters in technical equipment diagnostics using vehicle testing as an illustrative example. Przegląd Elektrotechniczny, 99(12), 343-346. https://doi.org/10.15199/48.2023.12.67

[32] Słupski, S. M., Kropyva, O., Metelska, S., Yurevich, V., & Czerw, D. (2025). Alternatywna metoda diagnostyczna wykorzystująca moduły pokładowe jako miejsce niezbędnych parametrów eksploatacyjnych w przypadku trudnych usterek w samochodach. W Problemy Współczesnej Inżynierii: Wybrane zagadnienia z zakresu elektrotechniki stosowanej (s. 75-82). https://pub.pollub.pl/publication/35107/

[33] Słupski, S. M., Lipsha, I., Kril, D., & Salo, O. (2025). Problemy z interpretacją błędów generowanych przez systemy samodiagnozy w motoryzacji. W Problemy Współczesnej Inżynierii: Wybrane zagadnienia z zakresu elektrotechniki stosowanej (s. 121-127). https://pub.pollub.pl/unit/9/chapters/

[34] Sofos, M., Bakaya, P., Mousa, S., Atkinson, C., & Heffner, R. (2024). Energy efficiency technologies of connected and automated vehicles: Findings from ARPA-E's NEXTCAR Program (SAE Technical Paper 2024-01-1990). SAE International. https://doi.org/10.4271/2024-01-1990

[35] Tesla. (n.d.). Full Self-Driving (Supervised). Pobrano 31 maja 2026 r. z https://www.tesla.com/support/fsd

[36] Toyota. (n.d.). Toyota Safety Sense 3.0. Pobrano 31 maja 2026 r. z https://www.toyota.com/content/dam/toyota/brochures/pdf/tss/CFA_TSS_3.pdf

[37] Toyota Research Institute. (2017, 27 września). Toyota Research Institute releases video showing first demonstration of Guardian and Chauffeur autonomous vehicle platform. https://pressroom.toyota.com/toyota-research-institute-video-first-demonstration-guardian-chauffeur-autonomous/

[38] UNECE. (2021a). UN Regulation No. 155 - Cyber security and cyber security management system. United Nations Economic Commission for Europe.

[39] UNECE. (2021b). UN Regulation No. 156 - Software update and software update management system. United Nations Economic Commission for Europe.

[40] UNECE. (2021c). UN Regulation No. 157 - Automated Lane Keeping Systems. United Nations Economic Commission for Europe.

[41] Waymo. (n.d.). Safety impact. Pobrano 31 maja 2026 r. z https://waymo.com/safety/impact/

[42] World Health Organization. (2023). Global status report on road safety 2023. https://www.who.int/teams/social-determinants-of-health/safety-and-mobility/global-status-report-on-road-safety-2023

[43] Yeong, D. J., Velasco-Hernandez, G., Barry, J., & Walsh, J. (2021). Sensor and sensor fusion technology in autonomous vehicles: A review. Sensors, 21(6), 2140. https://doi.org/10.3390/s21062140

[44] Yurtsever, E., Lambert, J., Carballo, A., & Takeda, K. (2020). A survey of autonomous driving: Common practices and emerging technologies. IEEE Access, 8, 58443-58469. https://doi.org/10.1109/ACCESS.2020.2983149
