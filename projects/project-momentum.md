---
layout: project
type: project
image: images/momentum.webp
title: Momentum
permalink: projects/momentum
# All dates must be YYYY-MM-DD format!
date: 2023-05-26
labels:
  - PCB Design
  - Embedded Systems
  - Raspberry Pi Pico
summary: Lightsaber prop controller.
---

An elegant circuit board for a more civilized age.

Ditch Day is a Caltech tradition where undergraduate seniors design elaborate themed experiences, called "stacks", for the younger students, on a date kept secret until the last minute. One of the Ditch Day stacks in the 2023 academic year was Star Wars-themed, and it needed custom lightsabers. The lightsabers were a team effort between the seniors and alumni, and I designed the circuit board and wrote the firmware.

<img src="{{ site.baseurl }}/images/momentum.webp" width="1080" height="900" alt="Panels of Momentum boards, front and back">

Momentum incorporates a Raspberry Pi Pico, a boost converter module, a IMU module, and a class-D speaker driver. The system runs on two D batteries and drives a strip of addressable LEDs plus a small speaker. The IMU detects when the lightsaber is swung or hits something, and the Pico plays a swing or clash sound in place of the background hum. A button input is provided to activate and deactivate the LEDs and to change the color. For the sake of keeping costs low for Ditch Day, I engineered the system to use modules that can be readily sourced from large online retailers.

<img loading="lazy" src="{{ site.baseurl }}/images/momentum-test.webp" width="1600" height="1096" alt="Momentum on the bench with its LED strip, speaker and button">

Here is the board being tested with a breadboarded Pico and IMU, with [Jackrabbit]({{ site.baseurl }}/projects/jackrabbit) used as a SWD probe. The sound took much work to implement. All of the audio has to fit in the 2 MB of flash on the Pico, and any discontinuity between two clips would make an audible click.

<img loading="lazy" src="{{ site.baseurl }}/images/momentum-lightsabers.webp" width="1600" height="533" alt="Lightsabers during assembly">

Source: <a href="https://github.com/rjhsun/momentum-v1">rjhsun/momentum-v1</a>
