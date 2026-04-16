# ARCHITEKTURA_SYSTEMU

## Architektura blokowa

System jest podzielony na bloki funkcjonalne:

- STM32L476RG: logika sterowania i petla czasu rzeczywistego.
- Sensor Front (HC-SR04): pomiar odleglosci przed lodzia.
- Actuator Rudder (Servo): ustawienie kata steru.
- Actuator Propulsion (DC Motor + H-bridge): ciag do przodu.
- Power Domain: zasilanie logiczne i napedowe.

## Interfejsy miedzy blokami

- HC-SR04 -> STM32:
  - TRIG: wyjscie GPIO (impuls 10 us),
  - ECHO: wejscie GPIO, czas impulsu mierzony timerem 1 MHz.

- STM32 -> Serwo:
  - PWM 50 Hz,
  - impuls sterujacy 1000-2000 us (zakres do kalibracji).

- STM32 -> Mostek H + silnik:
  - PWM predkosci,
  - dwa GPIO dla kierunku (IN1/IN2).

## Struktura oprogramowania

- main.c: inicjalizacja HAL, zegar, GPIO, TIM, uruchomienie modulow.
- sensor.c: akwizycja odleglosci i filtracja probek.
- motor.c: ustawienie kierunku i wypelnienia PWM.
- servo.c: mapowanie kat -> impuls PWM.
- navigation.c: algorytm decyzji ruchu.
- config.h: progi i stale czasowe.

## Przeplyw danych i decyzji

1. Sensor zwraca odleglosc front_distance_cm.
2. Navigation porownuje wynik z NAV_SAFE_DISTANCE_CM.
3. Jesli bezpiecznie: motor forward + servo center.
4. Jesli przeszkoda: motor stop, pomiar lewo, pomiar prawo.
5. Navigation wybiera wieksza odleglosc i ustawia serwo.
6. Motor wraca do ruchu do przodu.

## Ograniczenia i ryzyka architektury

- HC-SR04 ma ograniczenia na powierzchni wody i przy duzym nachyleniu.
- Brak czujnika IMU/GPS oznacza brak stabilizacji kursu i pozycjonowania.
- Jedno czujnikowe pole widzenia ogranicza wykrywanie przeszkod bocznych.

## Rozszerzenia architektury (kolejny etap)

- Dodanie IMU dla kompensacji przechylu.
- Dodanie drugiego czujnika odleglosci bocznej.
- Telemetria przez UART/BLE.
- Watchdog + fail-safe utraty zasilania napedu.


