# LOGIKA_STEROWANIA

## Wejscia i wyjscia algorytmu

Wejscie glowne:
- distance_front_cm z modulu sensor.

Wyjscia sterujace:
- motor_direction i motor_speed_percent,
- servo_angle_deg.

## Stany funkcjonalne

1. Forward
- Warunek: distance_front_cm > NAV_SAFE_DISTANCE_CM.
- Akcja:
  - Servo_Center(),
  - Motor_Drive(FORWARD, MOTOR_CRUISE_SPEED_PERCENT).

2. ObstacleDetected
- Warunek: distance_front_cm <= NAV_SAFE_DISTANCE_CM.
- Akcja:
  - Motor_Stop(),
  - przejscie do skanowania.

3. ScanLeft
- Akcja:
  - Servo_SetAngle(SERVO_LEFT_SCAN_ANGLE_DEG),
  - odczekanie SERVO_SETTLE_TIME_MS,
  - pomiar left_distance_cm.

4. ScanRight
- Akcja:
  - Servo_SetAngle(SERVO_RIGHT_SCAN_ANGLE_DEG),
  - odczekanie SERVO_SETTLE_TIME_MS,
  - pomiar right_distance_cm.

5. DecideDirection
- Warunek decyzyjny:
  - jesli left_distance_cm >= right_distance_cm -> wybor lewo,
  - inaczej wybor prawo,
  - jesli oba pomiary niepoprawne -> powrot do center.

6. ResumeMotion
- Akcja:
  - ustawienie steru wg decyzji,
  - Motor_Drive(FORWARD, MOTOR_CRUISE_SPEED_PERCENT).

## Parametry, ktore nalezy stroic

- NAV_SAFE_DISTANCE_CM: bezpieczny dystans przed przeszkoda.
- NAV_CRITICAL_DISTANCE_CM: dystans krytyczny dla dodatkowego zatrzymania.
- SENSOR_SAMPLE_COUNT: liczba probek uzywana do filtracji.
- SERVO_LEFT_SCAN_ANGLE_DEG, SERVO_RIGHT_SCAN_ANGLE_DEG: zakres skanowania.
- MOTOR_CRUISE_SPEED_PERCENT: predkosc przelotowa.

## Jak logika mapuje sie na kod

- sensor.c: Sensor_ReadDistanceFilteredCm().
- navigation.c:
  - Navigation_Update(),
  - Navigation_ScanBestDirection(),
  - Navigation_ApplyDirection().
- motor.c i servo.c: warstwa wykonawcza aktuatorow.

## Ograniczenia obecnej logiki

- Brak histerezy odleglosci moze powodowac przechodzenie miedzy stanami przy szumie.
- Brak filtru predykcyjnego i informacji o predkosci lodzi.
- Brak uwzglednienia bocznego dryfu na wodzie.

## Rekomendowane ulepszenia

- Dodac histereze progow (wejscie/wyjscie ze stanu przeszkody).
- Dodac limit czasu ruchu z odchylonym sterem.
- Dodac watchdog stanu czujnika (fallback przy braku pomiaru).
- Dodac telemetryczne logi decyzji przez UART.


