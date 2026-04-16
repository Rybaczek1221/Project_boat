# scenariusz_04_skret_i_kontynuacja

## Cel

Weryfikacja powrotu do ruchu po decyzji kierunku.

## Wejscia

- Wynik skanu: NAV_DIRECTION_RIGHT.
- MOTOR_CRUISE_SPEED_PERCENT: 65.

## Przebieg krok po kroku

1. Navigation_ApplyDirection() dostaje RIGHT.
2. Servo ustawiane na 135 stopni.
3. Motor_Drive(FORWARD, 65%) uruchamia naped.
4. Petla glowna wraca do regularnych pomiarow front.
5. Po oddaleniu od przeszkody serwo wraca do center.

## Reakcja aktuatorow

- Serwo: ustawienie na strone prawa, potem stabilizacja kursu.
- Silnik: ponowne uruchomienie ruchu.

## Oczekiwany rezultat

Lodz omija przeszkode i kontynuuje ruch bez zatrzymania awaryjnego.


