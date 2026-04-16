# checklista_pcb

## Przed rozpoczeciem

- Potwierdz finalna liste komponentow z procurement.
- Potwierdz maksymalny prad silnika i serwa.
- Potwierdz dostepna przestrzen montazowa w kadlubie.

## Schemat

- Czy wszystkie sygnaly maja nazwy i kierunki?
- Czy ECHO ma dopasowanie 5V -> 3.3V?
- Czy zasilanie ma bezpiecznik i zabezpieczenie polaryzacji?
- Czy dodano kondensatory odsprzegajace przy krytycznych blokach?

## Layout

- Czy tory silnika sa krotkie i szerokie?
- Czy sygnaly pomiarowe sa z dala od toru wysokopradowego?
- Czy masa jest ciagla i logicznie poprowadzona?
- Czy sa testpointy serwisowe?

## Produkcja

- Czy Gerber i drill sa wygenerowane i sprawdzone podgladem?
- Czy BOM produkcyjny jest zgodny z footprintami?
- Czy plik assembly drawing zawiera orientacje elementow?

## Po zlozeniu

- Test zwarc i rezystancji miedzy zasilaniem a GND.
- Test zasilania bez podlaczonego silnika.
- Test sygnalow PWM na oscyloskopie.
- Test pojedynczo: sensor, serwo, motor.


