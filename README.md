# Autonomiczna lodz - STM32L476RG (HAL)

## Cel projektu

Projekt steruje modelem lodzi autonomicznej na mikrokontrolerze STM32L476RG.
Lodz jedzie do przodu, mierzy odleglosc czujnikiem HC-SR04 i omija przeszkody serwem steru.

## Moduly

- main.c - start programu i konfiguracja peryferiow.
- config.h - stale konfiguracyjne.
- sensor.c / sensor.h - odczyt odleglosci z HC-SR04.
- motor.c / motor.h - sterowanie silnikiem DC przez PWM i mostek H.
- servo.c / servo.h - sterowanie serwem przez PWM.
- navigation.c / navigation.h - logika omijania przeszkod.

## Algorytm

1. Mierzy odleglosc przed lodzia.
2. Jesli odleglosc jest bezpieczna, lodz plynie prosto.
3. Jesli odleglosc jest mala, silnik zatrzymuje sie.
4. Serwo ustawia ster w lewo i wykonywany jest pomiar.
5. Serwo ustawia ster w prawo i wykonywany jest pomiar.
6. Wybierany jest kierunek z wieksza przestrzenia.
7. Lodz wraca do ruchu.

## Konfiguracja sprzetowa uzyta w kodzie

- Plytka: NUCLEO-L476RG.
- HC-SR04: TRIG = PA0, ECHO = PA1.
- Silnik DC (driver H-bridge): IN1 = PB0, IN2 = PB1, PWM = TIM1_CH1 (PA8).
- Serwo: PWM = TIM2_CH1 (PA15), 50 Hz.
- Pomiar czasu dla HC-SR04: TIM3, licznik 1 MHz.

## Jak uruchomic

1. Otworz projekt w STM32CubeIDE dla STM32L476RG.
2. Dodaj wszystkie pliki z tego repozytorium.
3. Upewnij sie, ze wlaczone sa GPIOA, GPIOB, TIM1, TIM2, TIM3.
4. Zbuduj projekt i wgraj firmware.
5. Sprawdz dzialanie lodzi na stole testowym i na wodzie.

## Jak zweryfikowac dzialanie

1. Test czujnika: uruchom petle i obserwuj, czy odleglosc maleje przy przeszkodzie.
2. Test serwa: wywolaj Servo_TestSweep() i sprawdz ruch lewo-prawo-srodek.
3. Test silnika: wywolaj Motor_TestRamp() i sprawdz plynna zmiane wypelnienia PWM.
4. Test algorytmu: ustaw przeszkode na wprost i potwierdz, ze lodz zatrzymuje sie i wybiera strone.

## Uwagi praktyczne

- Uzyj osobnego zasilania dla serwa i silnika.
- Polacz mase zasilania silnika/serwa z masa NUCLEO.
- Jesli kierunek silnika jest odwrotny, zamien IN1 i IN2 miejscami.
- Progi w config.h mozna dostroic po pierwszych testach na wodzie.
