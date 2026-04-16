# scenariusz_02_wykrycie_przeszkody

## Cel

Weryfikacja reakcji zatrzymania po wykryciu przeszkody.

## Wejscia

- distance_front_cm: spada z 95 cm do 60 cm.
- NAV_SAFE_DISTANCE_CM: 80 cm.

## Przebieg krok po kroku

1. Poczatkowo 95 cm -> stan Forward.
2. Kolejny pomiar 60 cm -> warunek przeszkody spelniony.
3. Navigation wykonuje Motor_Stop().
4. Algorytm przechodzi do procedury skanowania bocznego.

## Reakcja aktuatorow

- Serwo: przygotowanie do skanu.
- Silnik: zatrzymanie (PWM = 0).

## Oczekiwany rezultat

Lodz nie kontynuuje jazdy na wprost przy przeszkodzie i przechodzi do etapu decyzji kierunku.


