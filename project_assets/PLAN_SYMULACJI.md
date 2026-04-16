# PLAN_SYMULACJI

## Cel symulacji dokumentacyjnej

Celem nie jest fizyka CFD, tylko walidacja logiki sterowania i scenariuszy decyzji.
Symulacja ma wykazac, ze algorytm reaguje poprawnie dla okreslonych danych wejsciowych.

## Metoda

- Definiujemy scenariusze z sekwencja pomiarow odleglosci.
- Dla kazdego kroku zapisujemy:
  - wartosci wejsciowe,
  - decyzje navigation,
  - ustawienie serwa,
  - ustawienie silnika,
  - oczekiwany rezultat.
- Wyniki zapisujemy jako trace krok po kroku.

## Zakres scenariuszy

- scenariusz_01_ruch_prosty.md
- scenariusz_02_wykrycie_przeszkody.md
- scenariusz_03_skan_lewo_prawo.md
- scenariusz_04_skret_i_kontynuacja.md

## Narzedzia (opcjonalnie)

- Prosty skrypt Python lub arkusz kalkulacyjny do odtwarzania krokow.
- Debug log z UART po stronie STM32 dla porownania.
- Tabela CSV ze stemplami czasu i decyzjami.

## Kryteria zaliczenia symulacji

1. Forward: brak falszywego zatrzymania dla dystansu bezpiecznego.
2. ObstacleDetected: natychmiastowe zatrzymanie przy dystansie <= prog.
3. ScanLeft/ScanRight: oba pomiary wykonywane po stabilizacji serwa.
4. DecideDirection: wybor strony o wiekszym dystansie.
5. ResumeMotion: wznowienie ruchu po ustawieniu wybranego kata steru.

## Mapowanie na testy fizyczne

- Scenariusze dokumentacyjne sa baza do testow z PLAN_TESTOW.md.
- Ten sam numer scenariusza powinien byc uzyty w protokole testowym.


