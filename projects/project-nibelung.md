---
layout: project
type: project
image: images/nibelung.webp
title: Nibelung
permalink: projects/nibelung
# All dates must be YYYY-MM-DD format!
date: 2021-08-14
labels:
  - PCB Design
  - Teensy
summary: Gen 2 LED controller with Teensy 4.0.
---

Nibelung is a breakout board that turns a Teensy 4.0 into a controller for eight WS2811-based addressable LED strips, using the [OctoWS2811](https://github.com/PaulStoffregen/OctoWS2811) library to update all eight in parallel.

<img src="{{ site.baseurl }}/images/nibelung.webp" width="1600" height="1067" alt="Front and back of the Nibelung board">

The LED strips connect through screw terminals along the sides of the board, and the remaining parts are packed on the back, including the level shifter that brings the Teensy's 3.3 V signals up to 5 V. An aux jack is included for audio input for music reactive effects.

<img class="narrow" loading="lazy" src="{{ site.baseurl }}/images/nibelung-lit.webp" width="1080" height="1080" alt="Nibelung running with its indicator LEDs lit">

Like Bifrost, the name comes from Norse and Germanic myth. The Nibelungen are the dwarves in Richard Wagner's Ring Cycle.

Source: <a href="https://github.com/rjhsun/nibelung">rjhsun/nibelung</a>
