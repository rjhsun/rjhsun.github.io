---
layout: project
type: project
image: images/jackrabbit.webp
title: Jackrabbit
permalink: projects/jackrabbit
# All dates must be YYYY-MM-DD format!
date: 2022-09-15
labels:
  - PCB Design
  - Embedded Systems
  - RP2040
summary: 16-channel logic analyzer / debug probe.
---

Jackrabbit is an open source, 16-channel, 100 MHz logic analyzer using an RP2040 microcontroller, which is the chip in the Raspberry Pi Pico. 

<img src="{{ site.baseurl }}/images/jackrabbit.webp" width="1600" height="1083" alt="Front of the Jackrabbit board">

While a bare Raspberry Pi Pico can be used as a logic analyzer, its inputs are only 3.3 V tolerant. Jackrabbit buffers all 16 inputs with bidirectional buffers to work with both 3.3 V and 5 V logic. Since the interfaces are bidirectional, the board can be used as a SWD or JTAG debug probe with appropriate firmware.

<img loading="lazy" src="{{ site.baseurl }}/images/jackrabbit-back.webp" width="1600" height="1067" alt="Back of the Jackrabbit board with the input pinout">

It runs the [sigrok-pico](https://github.com/pico-coder/sigrok-pico) firmware, so logic analyzer captures can be examined and decoded in PulseView.

Source: <a href="https://github.com/rjhsun/jackrabbit">rjhsun/jackrabbit</a>
