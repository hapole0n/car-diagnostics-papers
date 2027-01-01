[Po polsku](README.pl.md) | [Full text in Polish, with notes](text.pl.md) | [The text as it was in 2024](../../coursework/2024_operating_parameters.pl.md) | [Back](../../README.md)

# Operating parameters of cars, May 2024

"Interpretacja wyników analizy parametrów eksploatacyjnych w samochodach" (Interpreting the operating parameters of cars). By Oleh Kropyva, in cooperation with Oleh Salo, written for the student symposium SNEiI 2024.

## In one minute

A car measures itself all the time: temperatures, pressures, voltages, speeds. The paper puts these values in order. It asks seven questions about each of them, for example if it is urgent, if it changes while driving and if it can be measured directly. Then it goes through the instruments of a workshop, compares old testers (OBD1) with present ones (OBD-II) and names three kinds of measuring errors: a constant one, a random one and a plain mistake.

![The seven questions of the paper as folders in a file manager, each with its classes and an example](../../docs/assets/parameters.en.png)

## One sentence of the paper, tested

The paper says that every parameter is directly tied to its sensor, and that this makes monitoring more precise. `obd-read` tests it with 40 simulated cars in which one sensor drifts. For the coolant sensor the sentence holds. For the air flow sensor it does not: its own value is the last of five to show the drift.

![Eight running values of one simulated car. The calculated air balance and the fuel trims turn red first, the air flow sensor itself last](../../docs/assets/race.gif)

The reason is simple. 8 g/s of air instead of 10 g/s is a normal reading, only for a slower drive. But the control unit has to add 25 % of fuel to keep the mixture right, and that is not normal at any speed.

## Checked again in December 2026

The statements stay as they were, only language mistakes were corrected. Each of these points has a visible note in the text.

| The paper says | What I found now |
|---|---|
| Every parameter is directly tied to its sensor. | Not in the simulation of a drifting air flow sensor, see above. |
| The mean of many readings makes random errors smaller. | True. 100 readings cut the error from 0.16 to 0.016 g/s. A sensor that reads 10 % too little stays 1.0 g/s off, the mean does not help. |
| New diagnostic parameters are not standardised. | Half true. The basic running values and codes are in SAE J1979 and J2012, what a manufacturer adds is not. |
| OBD-II testers work with cars made after 1996. | That is the rule of the USA. In the EU it began in 2000 and 2001 for petrol cars, in 2003 and 2004 for diesel cars. |
| An OBD-II scanner reads the state of the brakes. | Not over plain OBD-II. Brakes and airbags need the services of the manufacturer. |
| Small independent systems are better. | An opinion without a source. The [paper of 2026](../2026-intelligent-cars/README.md) describes the opposite trend. |
| 54 % wiring, 17 % sensors, 17 % actuators, 12 % control units. | The paper does not say where the numbers come from. Do not quote them. |
| Bibliography | It was empty. See the [reading list](../../reading-list.md). |
