# PRZEWODNIK_BOM

## Cel

BOM ma umozliwic natychmiastowy zakup i montaz bez domyslow.
Kazdy element powinien miec parametry minimalne, ilosc, zamiennik i status dostepnosci.

## Struktura BOM

Dla kazdej pozycji wpisz:

- ID pozycji,
- nazwa czesci,
- producent/model,
- kluczowe parametry,
- ilosc,
- orientacyjna cena,
- dostawca,
- link,
- status (confirmed/alternative/pending),
- numer datasheet.

## Grupy elementow

- Sterowanie: NUCLEO-L476RG, przewody, zlacza.
- Sensory: HC-SR04 + konwerter poziomow logicznych.
- Naped: silnik DC, sruba, mostek H, elementy tlumiace.
- Ster: serwo, ciegnie, horn, elementy mocujace.
- Zasilanie: akumulator, BMS/bezpiecznik, przetwornice, wlacznik.
- Mechanika: kadlub, uszczelki, sruby nierdzewne, wydruki 3D.

## Minimalne parametry krytyczne

- Mostek H: prad ciagly >= 1.5x pradu nominalnego silnika.
- Serwo: moment wystarczajacy do wychylenia steru przy predkosci roboczej.
- Przetwornica 5 V: zapas min. 2x sredni pobor serwa.
- Akumulator: pojemnosc zapewniajaca min. 20-30 min testu.

## Czego unikac

- Braku parametrow elektrycznych i mechanicznych.
- Zakupu elementow bez datasheet.
- Braku informacji o zamiennikach.
- Mieszania gwintow i standardow montazowych bez opisu.

## Powiazanie z dokumentacja

- Szczegoly zakupowe: zakupy/bom_szczegolowy.md.
- Linki i ceny: zakupy/szablon_linkow_dostawcy.md.
- Wymagane datasheety: zakupy/wymagane_datasheety.md.


