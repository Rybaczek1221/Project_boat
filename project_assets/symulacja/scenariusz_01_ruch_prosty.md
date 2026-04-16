# scenariusz_01_ruch_prosty

## Cel

Weryfikacja zachowania systemu przy braku przeszkod.

## Wejscia

- distance_front_cm: stale 120 cm.
- NAV_SAFE_DISTANCE_CM: 80 cm.

## Przebieg krok po kroku

1. Sensor zwraca 120 cm.
2. Navigation porownuje 120 > 80.
3. Stan: Forward.
4. Servo ustawiane na 90 stopni (center).
5. Motor ustawiany na FORWARD + MOTOR_CRUISE_SPEED_PERCENT.

## Reakcja aktuatorow

- Serwo: brak skanowania, pozostaje na center.
- Silnik: ruch ciagly do przodu.

## Oczekiwany rezultat

Lodz porusza sie na wprost, bez zatrzyman i bez zmiany kursu.


