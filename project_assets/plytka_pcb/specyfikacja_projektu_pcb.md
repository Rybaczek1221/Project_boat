# specyfikacja_projektu_pcb

## Cel plytki

Plytka ma uporzadkowac polaczenia miedzy STM32L476RG (Nucleo), sensoryka i aktuatorami.
Moze byc wykonana jako:

- plytka glowna z gniazdami,
- shield/adapter na Nucleo,
- plytka posrednia (breakout + zasilanie).

## Bloki funkcjonalne PCB

1. Wejscia/wyjscia sterowania:
- TRIG (GPIO out),
- ECHO (GPIO in przez dzielnik/level shifter),
- PWM serwa,
- PWM silnika,
- IN1/IN2 mostka H.

2. Zasilanie:
- wejscie VIN z akumulatora,
- rozdzial na 5 V i 3.3 V,
- filtracja i zabezpieczenia.

3. Zlacza:
- zlacze do silnika,
- zlacze do serwa,
- zlacze do HC-SR04,
- zlacze SWD/UART serwisowe.

## Wymagania elektryczne

- ECHO musi byc obnizone do 3.3 V.
- Szerokie sciezki dla pradow silnika.
- Wspolna masa gwiazdowa lub dobrze prowadzona masa pelna.
- Ochrona zasilania: bezpiecznik + reverse polarity.

## Rekomendowane net classes (startowe)

- SIGNAL:
  - szerokosc sciezki: 0.25 mm,
  - clearance: 0.20 mm.
- POWER_5V:
  - szerokosc sciezki: 0.50 mm,
  - clearance: 0.25 mm.
- MOTOR_POWER:
  - szerokosc sciezki: 1.20 mm (lub wiecej po kalkulacji),
  - clearance: 0.30 mm.

## DFM i serwis

- Dodaj testpointy: GND, 5V, 3V3, TRIG, ECHO, PWM_SERVO, PWM_MOTOR.
- Dodaj opis orientacji zlacz i biegunowosci na silkscreen.
- Zachowaj odstepy mechaniczne pod sruby i dystanse.

## Wyjscia produkcyjne

- Gerber RS-274X,
- drill files,
- pick and place (jesli SMT),
- BOM produkcyjny,
- PDF schematu i assembly drawing.


