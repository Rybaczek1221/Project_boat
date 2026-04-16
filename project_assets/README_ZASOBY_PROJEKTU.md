# README_ZASOBY_PROJEKTU

Ten katalog zawiera komplet materialow pomocniczych do wykonania projektu lodzi autonomicznej na STM32L476RG.
Celem jest przejscie od kodu do realnej realizacji: zakup czesci, przygotowanie mechaniki, PCB, montaz i testy.

## Struktura i przeznaczenie

- DOKUMENT_GLOWNY.md: jeden scalony dokument raportowy (jak glowny dokument LaTeX).
- PRZEGLAD_PROJEKTU.md: zakres projektu i wymagania wykonawcze.
- ARCHITEKTURA_SYSTEMU.md: podzial systemu na bloki i interfejsy.
- KOMPONENTY.md: lista modulow elektronicznych i ich rola.
- SYSTEM_ZASILANIA.md: bilans mocy, napiecia, zabezpieczenia.
- LOGIKA_STEROWANIA.md: mapa kodu do zachowania urzadzenia.
- PLAN_SYMULACJI.md: plan walidacji algorytmu bez prototypu.
- KONCEPCJA_MECHANICZNA.md: koncepcja kadluba i ukladu podzespolow.
- PRZEWODNIK_BOM.md: jak przygotowac finalny BOM.
- KROKI_REALIZACJI.md: kolejnosc wdrozenia fizycznego.
- PLAN_TESTOW.md: plan testow laboratoryjnych i terenowych.
- STATUS_REALIZACJI.md: status realizacji elementow projektu.

Podkatalogi:
- symulacja/: scenariusze krok po kroku dla logiki sterowania.
- mechanika/: wytyczne konstrukcyjne i pod druk 3D.
- zakupy/: szczegolowy zakup, datasheety, linki do dostawcow.
- plytka_pcb/: specyfikacja, workflow i checklista projektu PCB.

## Punkt startowy

Najpierw otworz DOKUMENT_GLOWNY.md, a potem przechodz do dokumentow szczegolowych.

## Jak uzyc przy pisaniu dokumentacji PDF

1. Uzyj PRZEGLAD_PROJEKTU.md jako rozdzialu "Cel i zakres".
2. Uzyj ARCHITEKTURA_SYSTEMU.md i LOGIKA_STEROWANIA.md jako czesc "Projekt systemu".
3. Uzyj SYSTEM_ZASILANIA.md i KOMPONENTY.md jako czesc "Dobor elektroniki".
4. Uzyj mechanika/ jako czesc "Konstrukcja mechaniczna".
5. Uzyj symulacja/ i PLAN_TESTOW.md jako czesc "Weryfikacja".
6. Uzyj STATUS_REALIZACJI.md jako czesc "Stan realizacji".

## Jak uzyc przy przygotowaniu BOM

1. Zacznij od PRZEWODNIK_BOM.md i zakupy/bom_szczegolowy.md.
2. UzupeĹ‚nij zakupy/szablon_linkow_dostawcy.md konkretnymi URL i cenami.
3. Sprawdz zakupy/wymagane_datasheety.md i dodaj brakujace PDF.
4. Oznacz zamienniki i minimalne parametry dla krytycznych elementow.

## Jak uzyc przy projektowaniu mechaniki

1. Przeczytaj KONCEPCJA_MECHANICZNA.md.
2. Dla punktow montazowych i przestrzeni roboczych uzyj mechanika/punkty_montazowe.md.
3. Dla obudowy elektroniki i uszczelnienia uzyj mechanika/komora_elektroniki.md.
4. Dla steru i przeniesienia napedu uzyj mechanika/mechanizm_steru.md.
5. Przygotuj modele 3D wg mechanika/plan_druku_3d.md.

## Jak uzyc przy skladaniu finalnego ZIP-a na zaliczenie

Finalny ZIP powinien zawierac:

- kod z katalogu glownego repo,
- caly katalog project_assets,
- wygenerowany finalny BOM (CSV lub XLSX),
- export ustawien CubeMX/CubeIDE,
- PDF z dokumentacja projektowa,
- pliki CAD/STL/STEP jezeli sa gotowe.

Przed spakowaniem sprawdz:
- czy wszystkie sciezki i nazwy plikow sa zgodne,
- czy statusy w STATUS_REALIZACJI.md sa aktualne,
- czy testy z PLAN_TESTOW.md maja wypelnione wyniki lub plan wykonania.


