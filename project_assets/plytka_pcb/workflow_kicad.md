# workflow_kicad

## Narzedzie

Rekomendowane: KiCad 8.x.

## Procedura krok po kroku

1. Utworz projekt KiCad w folderze pcb_project.
2. Narysuj schemat:
- STM32 header,
- HC-SR04 interfejs,
- mostek H,
- serwo,
- zasilanie i zabezpieczenia.
3. Przypisz footprinty i uruchom ERC.
4. Przenies schemat do PCB Editor.
5. Ustaw board outline pod dostepna przestrzen mechaniczna.
6. Zdefiniuj net classes.
7. Rozmiesc komponenty:
- sekcja zasilania blisko wejscia,
- sekcja sygnalowa z dala od toru silnika.
8. Prowadz sciezki i polygon GND.
9. Uruchom DRC i popraw bledy.
10. Wygeneruj Gerbery i drill files.

## Integracja z tym repo

Po wykonaniu PCB dodaj:

- export PDF schematu do folderu docs,
- zrzuty PCB do folderu docs,
- finalne Gerbery do folderu release,
- uaktualnienie BOM w procurement.

## Minimalna lista kontroli przed produkcja

- ERC = 0 critical errors,
- DRC = 0 critical errors,
- poprawna orientacja zlacz,
- potwierdzona polaryzacja zasilania,
- sprawdzony footprint wszystkich elementow.


