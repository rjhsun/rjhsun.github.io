---
layout: project
type: project
image: images/jam-pad.webp
title: Jam Pad
permalink: projects/jam-pad
# All dates must be YYYY-MM-DD format!
date: 2023-10-23
labels:
  - PCB Design
  - Embedded Systems
  - RP2040
summary: RP2040-based macropad.
---

*Made in collaboration with [b-gong](https://github.com/b-gong).*

Jam Pad stands for "just another macro pad". It has nine mechanical keys and one quadrature encoder with button, whose functionality can be reconfigured.

<img src="{{ site.baseurl }}/images/jam-pad.webp" width="1600" height="1064" alt="Two finished Jam Pads">

The board utilizes the RP2040 microcontroller, and features hot-swap sockets for the mechanical switches. Every key has its own WS2812-type RGB LED, and six more are provided in a ring around the encoder.

The firmware utilizes the [QMK](https://qmk.fm/) framework and supports [Vial](https://get.vial.today/), so the keys can be remapped from a computer using EEPROM emulation. 

<img class="narrow" loading="lazy" src="{{ site.baseurl }}/images/jam-pad-board.webp" width="927" height="1600" alt="Jam Pad board without its case">

Source: <a href="https://github.com/b-gong/jam-pad">b-gong/jam-pad</a>
