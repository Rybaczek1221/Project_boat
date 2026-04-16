# DOKUMENT_GLOWNY

## 1. Wstep i cel projektu

Projekt dotyczy autonomicznego modelu lodzi sterowanej przez STM32L476RG.
System ma samodzielnie wykrywac przeszkody i zmieniac kierunek ruchu przez ster napedzany serwem.
Celem dokumentu jest przedstawienie kompletnego planu realizacji: elektronika, kod, mechanika, PCB, testy i zakupy.

## 2. Zalozenia funkcjonalne

- Lodz porusza sie autonomicznie do przodu.
- Czujnik odleglosci mierzy przestrzen przed dziobem.
- Po wykryciu przeszkody naped jest zatrzymywany.
- Ster wykonuje skan lewo/prawo.
- Algorytm wybiera kierunek o wiekszej wolnej przestrzeni.
- Lodz wraca do ruchu.

## 3. Architektura systemu

- Jednostka sterujaca: NUCLEO-L476RG.
- Sensor frontowy: HC-SR04.
- Aktuator kierunku: serwo RC (ster).
- Aktuator napedu: silnik DC + mostek H.
- Zasilanie: osobny tor logiczny i napedowy ze wspolna masa.

Szczegoly: [ARCHITEKTURA_SYSTEMU.md](ARCHITEKTURA_SYSTEMU.md).

## 4. Oprogramowanie i mapowanie kodu

Kod jest modularny:

- [main.c](../main.c): inicjalizacja zegara, GPIO, timerow i petli glownej.
- [sensor.c](../sensor.c): odczyt HC-SR04.
- [motor.c](../motor.c): sterowanie silnikiem.
- [servo.c](../servo.c): sterowanie sterem.
- [navigation.c](../navigation.c): logika omijania przeszkod.
- [config.h](../config.h): progi, czasy i stale.

Opis logiki: [LOGIKA_STEROWANIA.md](LOGIKA_STEROWANIA.md).

## 5. Algorytm sterowania (wersja raportowa)

1. Odczytaj dystans przed lodzia.
2. Jesli dystans > prog bezpieczenstwa: plyn prosto.
3. Jesli dystans <= prog: zatrzymaj naped.
4. Ustaw serwo w lewo i wykonaj pomiar.
5. Ustaw serwo w prawo i wykonaj pomiar.
6. Wybierz lepszy kierunek.
7. Wznow ruch i kontynuuj petle.

## 6. Elektronika i zasilanie

Parametry i zalozenia zasilania znajduja sie w [SYSTEM_ZASILANIA.md](SYSTEM_ZASILANIA.md).
Lista elementow i wymagania sa w [KOMPONENTY.md](KOMPONENTY.md).

Wersja realizacyjna wymaga:

- ochrony wejscia ECHO (5 V -> 3.3 V),
- bezpiecznika i zabezpieczenia odwrotnej polaryzacji,
- osobnego toru zasilania serwa/silnika,
- kondensatorow przy napedzie.

## 7. Mechanika i koncepcja kadluba

Dokumenty mechaniczne:

- [KONCEPCJA_MECHANICZNA.md](KONCEPCJA_MECHANICZNA.md)
- [koncepcja_kadluba.md](mechanika/koncepcja_kadluba.md)
- [punkty_montazowe.md](mechanika/punkty_montazowe.md)
- [komora_elektroniki.md](mechanika/komora_elektroniki.md)
- [mechanizm_steru.md](mechanika/mechanizm_steru.md)
- [plan_druku_3d.md](mechanika/plan_druku_3d.md)

Wymagane wykonania fizyczne:
- model CAD,
- wydruki 3D,
- montaz i uszczelnienie,
- kontrola tolerancji.

## 8. PCB - co jest realne teraz

W tym repo mozemy przygotowac komplet specyfikacji projektowej PCB, checklisty i workflow.
Nie moge tutaj automatycznie narysowac finalnego PCB produkcyjnego bez narzedzia CAD i biblioteki footprintow konkretnego producenta.

To juz przygotowane:
- [specyfikacja_projektu_pcb.md](plytka_pcb/specyfikacja_projektu_pcb.md)
- [workflow_kicad.md](plytka_pcb/workflow_kicad.md)
- [checklista_pcb.md](plytka_pcb/checklista_pcb.md)

## 9. Symulacja dzialania systemu (logiczna)

Symulacja scenariuszowa jest opisana w:

- [PLAN_SYMULACJI.md](PLAN_SYMULACJI.md)
- [README_SYMULACJA.md](symulacja/README_SYMULACJA.md)
- [scenariusz_01_ruch_prosty.md](symulacja/scenariusz_01_ruch_prosty.md)
- [scenariusz_02_wykrycie_przeszkody.md](symulacja/scenariusz_02_wykrycie_przeszkody.md)
- [scenariusz_03_skan_lewo_prawo.md](symulacja/scenariusz_03_skan_lewo_prawo.md)
- [scenariusz_04_skret_i_kontynuacja.md](symulacja/scenariusz_04_skret_i_kontynuacja.md)

## 10. BOM i zakupy

Dokumenty zakupowe:

- [PRZEWODNIK_BOM.md](PRZEWODNIK_BOM.md)
- [bom_szczegolowy.md](zakupy/bom_szczegolowy.md)
- [szablon_linkow_dostawcy.md](zakupy/szablon_linkow_dostawcy.md)
- [wymagane_datasheety.md](zakupy/wymagane_datasheety.md)

## 11. Plan wdrozenia i testow

- [KROKI_REALIZACJI.md](KROKI_REALIZACJI.md)
- [PLAN_TESTOW.md](PLAN_TESTOW.md)
- [STATUS_REALIZACJI.md](STATUS_REALIZACJI.md)

## 12. Co jest gotowe na ten moment

- Gotowa struktura kodu i logika sterowania.
- Gotowy pakiet dokumentacji projektowej.
- Gotowy zestaw scenariuszy symulacji logicznej.
- Gotowy pakiet pod mechanike i druk 3D.
- Gotowe szablony zakupow i datasheetow.
- Gotowe wytyczne PCB (specyfikacja i workflow).

## 13. Co musisz zrobic samodzielnie

1. Zrobic finalny projekt PCB w KiCad i wygenerowac Gerber.
2. Dobrac i kupic finalne modele czesci (z cenami i linkami).
3. Przygotowac i wydrukowac elementy mechaniczne.
4. Zmontowac prototyp i wykonac testy bench + wodne.
5. Uzupelnic raport o realne wyniki pomiarow i zdjecia.

## 14. Jak z tego zrobic finalna dokumentacje PDF

Opcja A (szybka): eksport Markdown -> PDF.
Opcja B (najlepsza akademicko): przepisanie sekcji do Twojego LaTeX-a.

Rekomendacja:

- ten plik traktuj jako glowny "spis tresci i rdzen",
- szczegoly techniczne bierz z plikow tematycznych,
- do LaTeX przenos sekcje 1:1, bez przepisywania od zera.


