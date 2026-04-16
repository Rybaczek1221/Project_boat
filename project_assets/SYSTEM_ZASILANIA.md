# SYSTEM_ZASILANIA

## Cel ukladu zasilania

Zasilanie musi utrzymac stabilna prace logiki STM32 i jednoczesnie obsluzyc impulsy pradowe silnika i serwa.
Glowna zasada: oddzielenie toru napedowego od toru logiki oraz wspolna masa referencyjna.

## Proponowana topologia

- Wejscie: akumulator 2S Li-Ion/LiPo (7.4 V nominalnie).
- Tor napedu:
  - akumulator -> bezpiecznik -> mostek H -> silnik DC.
- Tor 5 V:
  - akumulator -> przetwornica buck 5 V -> serwo + HC-SR04.
- Tor 3.3 V:
  - NUCLEO-L476RG z USB lub stabilizator 3.3 V dla wersji standalone.
- Masa:
  - wspolny punkt GND dla STM32, mostka H, serwa, czujnika.

## Bilans mocy (przyklad)

- STM32L476RG + logika: 80-150 mA.
- HC-SR04: do 15 mA.
- Serwo 9g:
  - srednio 150-300 mA,
  - pik 700-1000 mA.
- Silnik DC (maly modelarski):
  - nominalnie 0.5-1.5 A,
  - stall 2-5 A (zalezne od modelu).

Wniosek: mostek H i zrodlo musza byc dobrane do pradu stall + zapas.

## Zabezpieczenia

- Bezpiecznik polimerowy lub topikowy na linii akumulatora.
- Dioda lub MOSFET przeciw odwrotnej polaryzacji.
- Kondensator elektrolityczny 470-1000 uF blisko mostka H.
- Kondensatory 100 nF blisko kazdego modulu (STM32, HC-SR04, serwo driver).

## Kompatybilnosc poziomow logicznych

- Wyjscie ECHO z HC-SR04 to 5 V.
- Wejscie STM32 akceptuje 3.3 V.
- Nalezy zastosowac:
  - dzielnik napiecia (np. 10k/15k), lub
  - level shifter jednokanalowy.

## Co jest gotowe w kodzie

- Algorytm nie zaklada specjalnych funkcji zasilania,
- petla pracuje stabilnie przy stalej czestotliwosci odswiezania.

## Co trzeba wykonac przy realizacji

- Potwierdzic realny pobor pradu napedu i serwa,
- dobrac przekroje przewodow i zlacza,
- przeprowadzic test spadkow napiecia pod obciazeniem,
- sprawdzic temperature mostka H przy pracy ciaglej.


