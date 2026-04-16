# scenariusz_03_skan_lewo_prawo

## Cel

Weryfikacja poprawnej sekwencji skanu lewo/prawo po zatrzymaniu.

## Wejscia

- distance_front_cm: 55 cm.
- left_scan_distance_cm: 140 cm.
- right_scan_distance_cm: 95 cm.
- SERVO_SETTLE_TIME_MS: 350 ms.

## Przebieg krok po kroku

1. Front 55 cm -> Motor_Stop().
2. Servo -> 45 stopni (lewo), odczekanie settle time.
3. Sensor odczytuje lewo: 140 cm.
4. Servo -> 135 stopni (prawo), odczekanie settle time.
5. Sensor odczytuje prawo: 95 cm.
6. Navigation porownuje: 140 >= 95.
7. Decyzja: NAV_DIRECTION_LEFT.

## Reakcja aktuatorow

- Serwo: center -> lewo -> prawo -> lewo.
- Silnik: zatrzymany podczas skanu.

## Oczekiwany rezultat

Algorytm wybiera strone lewa jako bezpieczniejsza.


