# PLAN_TESTOW

## Zakres

Plan obejmuje testy jednostkowe modulow, testy integracyjne elektroniki i testy funkcjonalne na wodzie.
Kazdy test powinien miec identyfikator, warunki wejsciowe, procedure, metryki i wynik.

## Testy jednostkowe (bench)

### T-01 Sensor range test
- Cel: potwierdzic poprawny odczyt odleglosci.
- Warunki: obiekt referencyjny 30 cm, 60 cm, 100 cm.
- Oczekiwane: blad sredni <= 10% dla zakresu roboczego.

### T-02 Servo angle test
- Cel: potwierdzic wychylenie katow.
- Warunki: komendy 45, 90, 135 stopni.
- Oczekiwane: ruch plynny, bez drgan, powtarzalnosc polozenia.

### T-03 Motor PWM test
- Cel: potwierdzic kontrole predkosci.
- Warunki: PWM 20/40/60/80%.
- Oczekiwane: monotoniczny wzrost predkosci i brak przegrzewania drivera.

## Testy integracyjne

### T-10 Obstacle response latency
- Cel: zmierzyc czas od wykrycia przeszkody do Motor_Stop().
- Metryka: latency_ms.
- Oczekiwane: <= 200 ms (do doprecyzowania po testach).

### T-11 Left-right scan correctness
- Cel: sprawdzic czy wykonywane sa oba pomiary boczne.
- Oczekiwane: poprawna kolejnosc: stop -> left scan -> right scan -> decyzja.

### T-12 Decision consistency
- Cel: potwierdzic wybor kierunku z wieksza wolna przestrzenia.
- Oczekiwane: zgodnosc decyzji >= 95% dla scenariuszy kontrolowanych.

## Testy terenowe

### T-20 Straight run stability
- Cel: utrzymanie ruchu do przodu bez przeszkod.
- Oczekiwane: brak nieplanowanych zatrzyman i stabilna trajektoria.

### T-21 Obstacle avoidance on water
- Cel: reakcja na przeszkody przy predkosci roboczej.
- Oczekiwane: skuteczne ominiÄ™cie i kontynuacja ruchu.

### T-22 Endurance
- Cel: sprawdzic czas pracy i temperature podzespolow.
- Oczekiwane: brak krytycznych awarii przez min. 20 min pracy.

## Szablon protokolu testowego

- ID testu:
- Data:
- Konfiguracja sprzetu:
- Wersja firmware:
- Procedura:
- Wynik pomiarow:
- Wniosek: PASS/FAIL.
- Dzialania korygujace:


