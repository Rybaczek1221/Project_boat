# KOMPONENTY

## 1. Jednostka sterujaca

- Element: NUCLEO-L476RG (STM32L476RG).
- Rola: wykonuje algorytm sterowania, generuje PWM, obsluguje GPIO i timery.
- Wymagania:
  - min. 2 kanaly PWM (silnik, serwo),
  - 1 timer 1 MHz do pomiaru czasu ECHO,
  - stabilne zasilanie 3.3 V.

## 2. Czujnik odleglosci

- Element: HC-SR04.
- Rola: pomiar odleglosci od przeszkody przed lodzia.
- Wymagania montazowe:
  - os czujnika rownolegle do osi kadluba,
  - ochrona przed bryzgami,
  - odsuniecie od silnych zrodel drgan.
- Uwaga elektryczna:
  - ECHO z HC-SR04 jest 5 V, STM32 jest 3.3 V.
  - Konieczny dzielnik napiecia lub konwerter poziomow logicznych.

## 3. Naped glownego ruchu

- Element: silnik DC + sruba napedowa + mostek H.
- Rola: generowanie ciagu lodzi.
- Wymagania:
  - mostek H dopasowany pradowo z zapasem minimum 30%,
  - oddzielny tor zasilania napedu,
  - filtracja EMI przy silniku (kondensatory).

## 4. Ster kierunku

- Element: serwomechanizm RC (np. metal gear, 9g lub standard).
- Rola: zmiana kata steru i kierunku lodzi.
- Wymagania:
  - PWM 50 Hz,
  - mechaniczne ograniczniki, by nie przeciazac serwa,
  - sztywne mocowanie i minimalny luz na ciegnie.

## 5. Zasilanie

- Elementy:
  - akumulator (Li-Ion/LiPo),
  - regulator 5 V dla serwa i czujnika,
  - regulator 3.3 V dla logiki (jesli nie uzywa sie z NUCLEO USB),
  - bezpiecznik i zabezpieczenie odwrotnej polaryzacji.
- Rola: zapewnienie stabilnej pracy w chwilowych skokach pradu.

## 6. Mechanika i obudowa

- Kadlub z komora elektroniki,
- mocowanie silnika i walu,
- ster z zawiasem lub rurka sterowa,
- przezroczysta pokrywa i uszczelnienie,
- wydruki 3D: uchwyty, dystanse, prowadzenie przewodow.

## 7. Co jest juz zawarte w kodzie

- Obsluga HC-SR04,
- sterowanie PWM dla serwa,
- sterowanie PWM + kierunek dla silnika,
- algorytm omijania przeszkod.

## 8. Co wymaga konfiguracji sprzetowej

- Konkretne piny i mapowanie alternate function,
- dostrojenie zakresu impulsu serwa,
- kalibracja progow odleglosci,
- potwierdzenie zgodnosci poziomow logicznych i zasilania.


