# KROKI_REALIZACJI

## Etap 1: Finalizacja elektroniki i kodu

1. Potwierdz mapowanie pinow z kodu do rzeczywistego okablowania.
2. Zweryfikuj poziomy logiczne HC-SR04 (ECHO -> 3.3 V).
3. Przetestuj osobno:
   - sensor,
   - servo,
   - motor.
4. Ustal bezpieczne wartosci progow w config.h.

## Etap 2: Przygotowanie mechaniki

1. Zdefiniuj finalny kadlub i wymiary komory elektroniki.
2. Zaprojektuj uchwyty pod:
   - STM32/PCB,
   - akumulator,
   - serwo,
   - czujnik HC-SR04.
3. Wydrukuj elementy 3D i wykonaj pasowanie na sucho.

## Etap 3: Integracja napedu

1. Zamontuj silnik, wal i srube.
2. Sprawdz osiowosc i luzy.
3. Dodaj elementy antywibracyjne.
4. Przetestuj ciag na sucho (krĂłtkie serie).

## Etap 4: Integracja elektroniki

1. Wykonaj PCB pomocnicza lub plyte montazowa.
2. Rozdziel tory zasilania logika/naped.
3. Dodaj bezpiecznik i punkt awaryjnego odciecia.
4. Wykonaj porzadek przewodow i mocowania.

## Etap 5: Testy laboratoryjne

1. Test szczelnosci komory elektroniki.
2. Test stabilnosci zasilania pod obciazeniem.
3. Test pelnej logiki unikania przeszkod na stanowisku.

## Etap 6: Testy na wodzie

1. Krotkie plywanie w kontrolowanym akwenie.
2. Korekta kata steru i predkosci przelotowej.
3. Walidacja scenariuszy testowych i zapis wynikow.
4. Finalna aktualizacja dokumentacji i BOM.

## Kryteria zakonczenia etapu wdrozenia

- System uruchamia sie powtarzalnie.
- Algorytm omija przeszkody w min. 90% prob testowych.
- Brak krytycznych awarii zasilania i szczelnosci.
- Dokumentacja zawiera komplet danych do odtworzenia projektu.


