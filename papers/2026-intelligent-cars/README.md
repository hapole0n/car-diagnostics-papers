[Po polsku](README.pl.md) | [Full text in Polish, with notes](text.pl.md) | [The text as it was in May 2026](../../coursework/2026_intelligent_cars.pl.md) | [Back](../../README.md)

# Intelligent cars, May 2026

"Inteligentne samochody", a paper by Oleh Kropyva and Illia Lipsha for the course Internet of Things at Lublin University of Technology. 19 pages, 44 sources.

## In one minute

A car is intelligent when it measures, understands and reacts, even if it still needs a driver. The paper describes five layers: seeing the road, knowing its own state, deciding, steering and braking, and talking to other cars and to the road. It explains the six levels of automation and why the border between level 2 and level 3 matters most: there the duty to watch the road goes from the driver to the car. One chapter is about diagnostics, because a car that drives itself has to notice when one of its own sensors is wrong. The rest is about security, law, companies and what is still difficult.

![A car on a road. One after the other camera, radar, lidar, ultrasound, satellites, control units and radio contact are shown with their good and weak sides](../../docs/assets/sensors.en.gif)

![Table of the six levels: who steers, who watches the road, who helps when the system fails, and where it works](../../docs/assets/levels.en.png)

## The chapter about diagnostics

The photos are from the paper. The fourth one is left out here, because it shows faces.

![Three photos: an oscilloscope on an open engine bay, a tester with the map of the control units of a Ford, work on a wiring harness](../../docs/assets/photo_workshop.webp)

The paper says that a trouble code alone may not be enough, you have to know which values to compare and under which conditions. The simulation in this repository shows such a case. A drifting air flow sensor and a leaking hose have the same effect: the control unit adds fuel. At idle both look bad. At a large air flow the leak nearly vanishes, the sensor does not.

![Bars: fuel trims with the engine at idle and at a large air flow for a healthy car, a sensor that reads too little, and a leaking hose](../../docs/assets/pattern.png)

## Checked again in December 2026

| The paper says | What I found now |
|---|---|
| Speed assistance and other systems are required in new types of cars in the EU. | Since 7 July 2024 in all newly registered cars. |
| ISO 26262 is about failures of electric and electronic systems [17]. | The sentence is right, but [17] is ISO 21448. ISO 26262 has no entry of its own. |
| The AI Act brings duties for intelligent cars. | For cars with type approval only a small part applies directly (article 2(2), annex I, section B). The rest is to come through the rules for type approval. |
| At level 3 the responsibility goes partly to the manufacturer. | No source given, it depends on the law of the country. |
| Mercedes-Benz and BMW sell level 3. | State of May 2026, not checked again. |
| Bibliography, 44 entries | [25] is never cited, the address in [33] is a list and not the chapter. See the [reading list](../../reading-list.md). |
