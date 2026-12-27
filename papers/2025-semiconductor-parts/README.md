[Po polsku](README.pl.md) | [Text of the slides in Polish, with notes](text.pl.md) | [The slides as they were in 2025](../../coursework/2025_semiconductor_parts.pl.md) | [Back](../../README.md)

# Semiconductor parts, November 2025

"Zastosowanie podstawowych elementów półprzewodnikowych" (What the basic semiconductor parts are used for). A talk by Oleh Kropyva at a seminar at Lublin University of Technology, eight slides.

## In one minute

Pure silicon conducts badly. With a few foreign atoms in it the current is carried by electrons (type n) or by missing electrons, called holes (type p). A diode has one part of each type, and current passes it in one direction only. Four diodes turn alternating current into direct current. A transistor is a switch or an amplifier: a small voltage or current controls a large current. Thyristors and triacs do this at the mains, for example in a dimmer. An IGBT has the input of one kind of transistor and the output of the other, and drives large motors.

![Left: current runs through two of four diodes, the two change places with every half wave. Right: the gate of a transistor switches a lamp](../../docs/assets/parts.gif)

## Where these parts are in a car

This table was not on the slides, it was added in December 2026.

| Part | Where |
|---|---|
| Diode | in the generator, six of them make direct current out of three phases |
| Zener diode | at the input of a control unit, against peaks of the voltage |
| MOSFET | switches lamps, small motors and injectors |
| IGBT or MOSFET of silicon carbide | in the inverter of an electric car |
| Integrated circuit | in every control unit |

A control unit of a car that switches real lamps: [bcm-can-stand](https://github.com/hapole0n/bcm-can-stand).

## Checked again in December 2026

| The slides say | What I found now |
|---|---|
| Against its direction a diode passes no current. | Almost none. Above a certain voltage it does conduct, and a Zener diode works exactly there. |
| The bridge of four diodes rectifies best. | It uses both half waves, but the current passes two diodes. With 5 V at the output they take 1.4 of 6.4 V, that is 22 %. At low voltages transistors do it with less loss. |
| Field effect transistors: processors, memory, digital circuits. | Power MOSFETs are missing. In a car they are everywhere. |
| IGBTs are the key part of electric cars. | More and more inverters use MOSFETs of silicon carbide. |
| Sources | None on the slides. See the [reading list](../../reading-list.md). |
