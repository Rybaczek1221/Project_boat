# Symulacja 3D - Autonomiczna Lodz

Ten folder zawiera prosta, edukacyjna symulacje 3D dzialania algorytmu omijania przeszkod.
Symulacja jest demonstracyjna: pokazuje logike sterowania, a nie realistyczna fizyke lodzi.

Model zostal rozszerzony o zamkniety obszar nawigacji oraz slaby nurt, dzieki czemu lodz nie wyplywa poza scene.

## Struktura plikow

- main.py - petla symulacji i automat stanow.
- boat.py - model lodzi i ruch/obrot.
- sensor.py - pomiar odleglosci i wizualizacja linii czujnika.
- environment.py - scena (woda + przeszkody) i proste wykrywanie kolizji ray-cast.
- config.py - parametry sceny, algorytmu i ruchu.

## Wymagania

- Python 3.10+ (zalecane)
- biblioteka VPython

## Instalacja biblioteki

W terminalu uruchom:

```bash
pip install vpython
```

## Uruchomienie symulacji

Przejdz do folderu simulation_3d i uruchom:

```bash
python main.py
```

## Co pokazuje symulacja

1. Lodz plynie do przodu.
2. Czujnik mierzy odleglosc przed lodzia.
3. Przy wykryciu przeszkody lodz:
   - przechodzi w STOP,
   - wykonuje skan lewo i prawo,
   - porownuje wolna przestrzen,
   - wybiera kierunek,
   - wraca do FORWARD.

Widoczne elementy:

- powierzchnia wody,
- lodz jako prostopadloscian,
- przeszkody 3D,
- strzalka kierunku ruchu,
- linia czujnika,
- zmiana koloru lodzi (niebieski -> czerwony przy alarmie),
- panel tekstowy stanu: FORWARD, STOP, SCANNING, TURN LEFT, TURN RIGHT.

## Tryb akwenu

W pliku config.py mozesz wybrac:

- ENV_MODE = "RIVER" (domyslnie): brzegi rzeki, przeszkody i slaby nurt.
- ENV_MODE = "LAKE": zamkniety obszar jeziora z przeszkodami.

Niezaleznie od trybu, obszar jest zamkniety granicami i traktowany jako przeszkoda przez czujnik.

## Ograniczenia symulacji

- Brak realistycznej fizyki hydrodynamicznej.
- Brak fal, dryfu, bezwladnosci i modelu napedu sruby.
- Sensor jest uproszczony do probkowania linii w przod.
- Przeszkody sa modelowane jako proste bryly AABB.

To narzedzie sluzy do demonstracji logiki algorytmu, nie do walidacji parametrow dynamicznych rzeczywistej lodzi.
