# PRZEGLAD_PROJEKTU

## Cel

Celem projektu jest przygotowanie kompletnego systemu sterowania modelem lodzi autonomicznej z mikrokontrolerem STM32L476RG.
System ma wykrywac przeszkody przed dziobem, zatrzymywac lub ograniczac ruch, skanowac lewa i prawa strone, a nastepnie wybierac bezpieczniejszy kierunek.

## Zakres techniczny

Projekt obejmuje trzy warstwy:

1. Elektronika:
- kontroler STM32L476RG,
- czujnik odleglosci HC-SR04,
- serwo steru,
- naped DC przez mostek H,
- zasilanie rozdzielone na logike i naped.

2. Oprogramowanie:
- modularny kod HAL w C,
- petla sterowania i algorytm unikania przeszkod,
- konfiguracja parametrow w jednym miejscu,
- funkcje testowe dla sensor/servo/motor.

3. Mechanika:
- kadlub z komora elektroniki,
- mocowanie silnika i steru,
- uchwyty pod PCB, akumulator i czujnik,
- elementy pod druk 3D.

## Co jest juz przygotowane

- Struktura kodu: main + moduly sensor, motor, servo, navigation.
- Konfiguracja logiczna algorytmu i progi bezpieczenstwa.
- Dokumentacja wykonawcza i plan symulacji scenariuszy.

## Co trzeba jeszcze wykonac fizycznie

- Dobor i zakup konkretnych komponentow z BOM.
- Wykonanie lub zakup kadluba.
- Wydruk elementow 3D i montaz napedu steru.
- Projekt i wykonanie PCB lub plyty montazowej.
- Integracja zasilania i testy szczelnosci.

## Kryterium realizowalnosci

Projekt uznaje sie za realizowalny, gdy:

- wszystkie elementy z BOM sa dostepne u dostawcow,
- geometria elementow mechanicznych jest opisana i mozliwa do druku,
- elektronika ma zdefiniowane interfejsy i parametry,
- kod da sie zbudowac i wgrac na STM32L476RG,
- plan testow prowadzi od uruchomienia stanowiskowego do testu na wodzie.


