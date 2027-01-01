**English** | [Polski](README.pl.md)

![A desktop from 1995. In the middle the screen of a car tester with running values, one after the other turns red. On the right the paper of 2024, one sentence in it is marked](docs/assets/banner.gif)

[![CI](https://github.com/hapole0n/car-diagnostics-papers/actions/workflows/ci.yml/badge.svg)](https://github.com/hapole0n/car-diagnostics-papers/actions/workflows/ci.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-000080)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-008080)](pyproject.toml)

# Car diagnostics: papers, a talk and one test

Two papers about cars and a talk about semiconductor parts, 2024 to 2026, each with a page that says in one minute what is in it. They are in Polish, the pages are in English and Polish. In December 2026 I read them again: 20 notes mark what is wrong, out of date or without a source.

One sentence of 2024 could be tested: every parameter is directly tied to its sensor. In 40 simulated cars with a drifting air flow sensor it is not. **The fuel trims show the drift when the sensor is 9 % off, its own value only at 16 %, as the last of five.**

![Three photos: an oscilloscope on an open engine bay, a tester with the map of the control units of a Ford, work on a wiring harness](docs/assets/photo_workshop.webp)

*Photos from the paper of 2026, own work of its authors.*

## The texts

| | | |
|---|---|---|
| [![Operating parameters of cars, May 2024](docs/assets/card_2024.png)](papers/2024-operating-parameters/README.md) | [![Semiconductor parts, November 2025](docs/assets/card_2025.png)](papers/2025-semiconductor-parts/README.md) | [![Intelligent cars, May 2026](docs/assets/card_2026.png)](papers/2026-intelligent-cars/README.md) |
| How to sort the running values of a car, which instruments read them, which errors they have. With Oleh Salo, for the symposium SNEiI 2024. | What diodes, transistors, thyristors and IGBTs do. Eight slides for a seminar. | Sensors, levels of automation, diagnostics, security, law. With Illia Lipsha, for the course Internet of Things. 19 pages, 44 sources. |

Not in this repository:

- [a chapter in a book of 2025](papers/2025-book-chapter/README.md) about the control units of a car as a source of parameters for difficult faults, by Stanisław Mikołaj Słupski, Oleh Kropyva, Sofiia Metelska, Valeryia Yurevich and Dawid Czerw. The text belongs to the publisher, so there is only the citation,
- a talk on 10 April 2025 at the XV Symposium SNEiI in Lublin, with Valeryia Yurevich and Sofiia Metelska: *Ewolucja zastosowania sztucznej inteligencji w diagnostyce samochodowej, wprowadzana przez firmę Launch* (How the use of artificial intelligence in car diagnostics develops at the company Launch),
- speaker at the trade fair ENERGETICS in Lublin, 18 to 20 November 2025.

The [reading list](reading-list.md) says what the texts are based on and which entries need a remark.

## Which value shows a drifting sensor first?

![Eight running values of one simulated car. The calculated air balance and the fuel trims turn red first, the air flow sensor itself last](docs/assets/race.gif)

`obd-read` is a small program without hardware. It knows the formulas of 20 running values of OBD-II (service 01) and simulates a drive of 20 minutes through a town and over a fast road. After five minutes a sensor begins to drift. Every value is compared with 60 healthy cars by the same rule.

| Value | PID | Alarm when the sensor is off by | In how many of 40 cars |
|---|---|---|---|
| Air flow, measured / calculated from speed, pressure and temperature | 10, 0C, 0B, 0F | 8.3 % | 40 |
| Both fuel trims together | 06 + 07 | 9.2 % | 40 |
| Long term fuel trim | 07 | 9.3 % | 40 |
| Calculated engine load | 04 | 13.8 % | 40 |
| **Air flow, the sensor itself** | 10 | **15.6 %** | 37 |

*Medians. The short term trim raised an alarm in 15 of the 40 cars, the other nine values three alarms altogether. A rule of thumb that needs no healthy cars, both trims together above 10 %, comes at an error of 9.6 %.*

![Air flows through a sensor into an engine. The sensor reads less and less, the control unit adds fuel, the mixture stays right and only the fuel trim shows the drift](docs/assets/loop.gif)

The reason: 8 g/s of air instead of 10 g/s is a normal reading, only for a slower drive. But the exhaust becomes lean, so the control unit adds 25 % of fuel, and that is not normal at any speed. No sensor measures the trim, it is calculated, and it says more about the air flow sensor than the sensor does.

The sentence of 2024 holds for the coolant sensor. With the other faults it is different:

| Fault | First value | Value of the sensor itself |
|---|---|---|
| Coolant sensor reads too cold | its own value, at 5.2 °C | first |
| Pressure sensor of the manifold reads too high | air flow, measured / calculated, at 3.2 kPa | second, at 7.7 kPa |
| Voltage of the oxygen sensor sinks, at the end by 0.35 V | none in more than 13 of 40 cars | the control unit pulls its mean back to 0.45 V |
| A hose behind the air flow sensor lets in air | six values within half a minute, when the car stops (0.38 g/s) | a hose has no sensor |

### An old fault

In the drive above the drift is fast. A real one usually takes months, and by then the control unit has learned the correction. So the second test gives the fault the same size during the whole drive.

![Smallest error that each value shows. Compared with other cars the trims need about 7 %, the sensor itself 14 %. Compared with the same car 1.5 % and 11 %](docs/assets/sizes.png)

The trims again need about half the error. It helps most to compare a car with itself: with its own healthy values from an earlier visit the long term trim shows an error of 1.5 %, compared with other cars of its model 6.9 %.

### Does it depend on the assumptions?

How much healthy cars differ from each other is assumed, not measured. So the test was run again with other assumptions, each time with 40 healthy cars for the limits and 30 with the fault. The numbers are the error of the air flow sensor at the alarm in %, bold is the first value, a dash means that fewer than half of the cars raised an alarm.

| Assumption | Measured / calculated | Both trims | Long term trim | Short term trim | Load | Sensor itself |
|---|---|---|---|---|---|---|
| as above, with fewer cars | **6.9** | 8.9 | 9.2 | - | 13.8 | 15.7 |
| other drivers, weather and cars | **7.1** | 9.2 | 9.8 | - | 14.8 | 15.6 |
| cars of a model differ half as much | **5.9** | 7.3 | 7.5 | - | 13.7 | 15.6 |
| cars of a model differ twice as much | **10.8** | 15.7 | 15.7 | - | 15.2 | - |
| no petrol vapour from the tank | 6.9 | 7.7 | 8.4 | **2.0** | 13.8 | 15.7 |
| twice the vapour | **6.9** | 13.3 | 13.3 | - | 13.8 | 15.7 |
| long term trim learns four times slower | 6.9 | 9.1 | 12.0 | **5.7** | 13.8 | 15.7 |
| first version of the model, see below | 7.2 | 7.6 | 8.4 | **1.3** | 13.8 | 15.6 |

The first place changes, but the sensor itself in the median never comes before the air balance, both trims together or the long term trim: in seven cases it is last, and in the eighth fewer than half of the cars show anything in it.

### Sensor or hose?

![Fuel trims at idle and at a large air flow for a healthy car, a sensor that reads too little, and a leaking hose](docs/assets/pattern.png)

A drifting sensor and a leaking hose look the same at idle, and in a car both can end in the same code, P0171, mixture too lean. A look at the trims under load separates them. The paper of 2026 says that a code alone may not be enough, here is a case.

## How it works

```mermaid
flowchart LR
  A[route, driver, weather] --> B[engine: air, pressure, warm-up]
  B --> C[sensors, one drifts]
  C --> D[control unit: fuel = air x trims]
  D --> E[oxygen sensor: rich or lean]
  E -->|trims| D
  C --> F[bytes of service 01]
  D --> F
  F --> G[tester: 13 values a second]
  G --> H[distance from 60 healthy cars]
  H --> I[first alarm]
```

**One rule for all values.** The answer depends on where the limit of each value lies, so no limit is chosen freely. Each value is averaged over 60 seconds. Its distance from the mean of 60 healthy cars at the same second of the route is counted in standard deviations of these cars. The limit is the largest distance that any of 60 *other* healthy cars reached, held for 10 seconds. A third group of 60 healthy cars checks the rule: with 13 values and two calculated ones there were 10 false alarms in 900 chances, five of them from the throttle.

**The bytes are as in a car.** Every simulated value goes through the formula of its PID in both directions, so a trim has steps of 0.78 % and a temperature steps of 1 °C, as on a tester.

## What went wrong and what I changed

| What was wrong | What I did |
|---|---|
| The first healthy cars were too perfect: no petrol vapour from the tank, and an air flow sensor equally exact at idle and at full air. The short term trim was first, at an error of 1.3 %. | Both are in the model now. The trims of a healthy car move more, and the short term trim is not first any more. The last row of the table of assumptions keeps the old result. |
| With an old fault the program interpolated below the smallest error that it had tested, and printed 0.5 %. | It now gives the smallest tested error, 1 %, and the chart says "or less". |
| When the PDF of 2026 became a text file, four paragraphs were joined to the one before them. | The step that finds the beginning of a paragraph was corrected, and the words of the PDF and of the text file were counted and compared. |
| The bibliography of 2024 was empty, and of the 44 entries of 2026 one is never cited. | Notes in the texts and the [reading list](reading-list.md). |

## Run it

```bash
git clone https://github.com/hapole0n/car-diagnostics-papers
cd car-diagnostics-papers
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

obd-read decode "41 0C 1A F8"     # Engine speed: 1726.0 rpm
obd-read live --fault maf         # screen of a tester, the values turn red
obd-read first --fault leak       # ranking for one fault
obd-read drive --fault map --csv drive.csv
obd-read reproduce                # calculates results.json again and compares
pytest
```

`obd-read pids` prints the table of the 20 values with their formulas. `pip install -e ".[pictures]"` and `python tools/films.py`, `python tools/pictures.py` draw every picture of this page again. The films are also in the [release](https://github.com/hapole0n/car-diagnostics-papers/releases/latest) as mp4.

## Structure

```text
papers/        one folder for each text: page in English and Polish, full Polish text with notes
coursework/    the same texts as they were
reading-list   sources, checked
src/obd_read/  pids, frames, engine, detect, report, cli
tests/         formulas, bytes, physics of the model, numbers in the texts
tools/         pictures, films, check of the references
results.json   every number of this page
```

## Limitations

- Every drive is simulated. No car was measured for this repository, and the program does not talk to a car.
- The car is an assumed 1.6 litre petrol engine with one oxygen sensor, an air flow sensor and a pressure sensor. Many cars have only one of the last two, then the balance of measured and calculated air is not possible.
- How much healthy cars differ from each other is my assumption (1.5 to 2 % for the air flow sensor and the injectors). The table of the assumptions shows what that changes.
- A real control unit runs its own tests, for example of the oxygen sensor. They are not in the model.
- The formulas come from general knowledge of SAE J1979 and were compared with published examples, not with the standard itself.
- The links of the 44 sources were not opened again.

## About

<img src="docs/assets/prive_2023.webp" width="420" alt="Members of the student group PRIvE in yellow shirts at a black Ford with an open hood, at a car fair">

*The student group PRIvE at a car fair in 2023. Photo: PRIvE, WEiI Politechnika Lubelska.*

I repaired and diagnosed car electronics part-time in Lublin from October 2022 to October 2026, and since October 2024 I lead the student research group PRIvE at Lublin University of Technology, where I also teach car diagnostics. The three texts were written during my studies. The simulation, the drawings and the notes are from December 2026.

The files in `coursework/` were put into git in December 2026, each commit carries the date that is stored inside its original file. What is missing there (an e-mail address, names of lecturers, a logo, pictures of others) is named in the commit messages. Everything else carries the day on which it was written.

Code: [MIT](LICENSE). The texts and photos stay with their authors: you may read, link and quote the texts with the names.

Contact: mail@kropyva.com
