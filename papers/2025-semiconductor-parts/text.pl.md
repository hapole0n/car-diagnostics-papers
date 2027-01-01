[Strona tej pracy](README.pl.md) | [Tekst bez zmian](../../coursework/2025_semiconductor_parts.pl.md) | Wersja do czytania: poprawiony język, uwagi z grudnia 2026 są w ramkach.

# Zastosowanie podstawowych elementów półprzewodnikowych

Prezentacja, Oleh Kropyva

## 1. Czym są półprzewodniki?

**Definicja:** materiały, których przewodnictwo elektryczne mieści się między przewodnictwem przewodników (np. miedzi) a izolatorów (np. szkła), nazywamy półprzewodnikami.

**Typy:** wyróżniamy półprzewodniki czyste (samoistne, bez domieszek) oraz domieszkowane.

**Domieszkowanie typu N (negative):** dodanie domieszek powoduje, że nośnikami prądu stają się elektrony (ładunek ujemny).

**Domieszkowanie typu P (positive):** dodanie domieszek powoduje powstawanie dziur (brak elektronów), które stają się nośnikami prądu (ładunek dodatni).

## 2. Podstawowe elementy półprzewodnikowe

- Diody: działają jak zawory, puszczają prąd tylko w jedną stronę.
- Tranzystory: to klucze sterujące lub wzmacniacze sygnału.
- Układy scalone: to całe systemy zamknięte w jednej obudowie.
- Elementy mocy: służą do sterowania dużym prądem.

## 3. Diody: zasada działania i zastosowanie

**Zasada działania:**

- Element przepuszcza prąd tylko w jednym kierunku (polaryzacja przewodzenia).
- W kierunku zaporowym prąd nie płynie (izolator).

> **Uwaga, grudzień 2026.** Prawie nie płynie. Zostaje mały prąd wsteczny, a powyżej napięcia przebicia dioda przewodzi także w tym kierunku. Tak pracuje dioda Zenera, którą ten slajd pokazywał na rysunku.

**Główne zastosowanie, prostownik:**

- Zamiana prądu przemiennego (AC) na prąd stały (DC).
- Niezbędny element każdego zasilacza i ładowarki.

**Mostek Graetza:** układ 4 diod wykorzystujący obie połówki napięcia przemiennego (najefektywniejsze prostowanie).

> **Uwaga, grudzień 2026.** Mostek wykorzystuje obie połówki, ale prąd zawsze płynie przez dwie diody. Przy 5 V na wyjściu i 0,7 V na każdej diodzie ginie w nich 1,4 z 6,4 V, czyli 22 %. Dlatego przy niskich napięciach diody zastępuje się tranzystorami (prostownik synchroniczny).

## 4. Tranzystory: rodzaje i zastosowanie

**Funkcja:** elementy aktywne sterujące przepływem prądu.

**Tranzystory bipolarne:**

- Sterowane prądem.
- Zastosowanie: wzmacniacze sygnałów, proste układy sterujące.

**Tranzystory unipolarne:**

- Sterowane napięciem (polem elektrycznym).
- Zastosowanie: procesory, pamięci, elektronika cyfrowa.

> **Uwaga, grudzień 2026.** Brakuje tu tranzystorów MOSFET mocy. W samochodzie to one włączają żarówki, silniczki i wtryskiwacze.

**Tryby pracy:**

- Klucz (stan 0/1): elektronika cyfrowa.
- Wzmacniacz (wzmocnienie sygnału): audio, radio.

![Mostek z czterech diod i tranzystor, który włącza żarówkę](../../docs/assets/parts.gif)

*Rysunek nowy, z grudnia 2026.*

## 5. Układy scalone: miniaturyzacja

- Definicja: połączenie tysięcy (lub miliardów) tranzystorów i diod w jednej strukturze krzemowej.

**Rodzaje:**

- Cyfrowe: procesory, mikrokontrolery, pamięci (logika 0/1).
- Analogowe: wzmacniacze operacyjne, układy radiowe.
- Mieszane: przetworniki A/C (analogowo-cyfrowe).

**Zalety:** małe rozmiary, wysoka niezawodność, niski koszt produkcji.

## 6. Elementy mocy: tyrystory i triaki

**Zadanie:** sterowanie dużymi prądami i napięciami (energetyka, AGD).

- Tyrystor działa jak sterowana dioda (prąd płynie w jedną stronę po impulsie).
- Zastosowanie: prostowniki sterowane.
- Triak działa dwukierunkowo (steruje prądem przemiennym AC).
- Zastosowanie:
  - ściemniacze oświetlenia,
  - regulacja obrotów silników (wiertarki, odkurzacze),
  - układy miękkiego startu.

## 7. Nowoczesne elementy mocy: IGBT

**IGBT (Insulated Gate Bipolar Transistor):**

- Hybryda łącząca zalety tranzystora MOSFET (szybkość, sterowanie napięciowe) i bipolarnego (duży prąd).

**Dlaczego to najważniejszy element na rynku?**

- Wypiera tradycyjne tyrystory w większości zastosowań.
- Kluczowy element w samochodach elektrycznych (falowniki), pociągach i OZE (fotowoltaika, wiatraki).

> **Uwaga, grudzień 2026.** W falownikach nowych samochodów elektrycznych coraz częściej są tranzystory MOSFET z węglika krzemu (SiC) zamiast IGBT. Zdania o wypieraniu tyrystorów slajd nie popiera źródłem.

**Tradycyjne tyrystory i triaki:**

- Obecnie stosowane głównie w systemach o najwyższych mocach (energetyka zawodowa) lub w prostym sprzęcie AGD.

> **Uwaga, grudzień 2026.** Na slajdach nie było żadnych źródeł.
