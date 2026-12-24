---
layout: project
type: project
image: images/fulladder.png
image_fit: contain
title: KiCad Device Symbols
permalink: projects/device-symbols
# All dates must be YYYY-MM-DD format!
date: 2020-08-22
labels:
  - PCB Design
summary: A KiCad symbol library with generic symbols for transistors, logic gates, etc.
---

<img class="side" src="{{ site.baseurl }}/images/fulladder.png" width="1102" height="472" alt="Full adder schematic drawn with the library">

KiCad is a fantastic piece of software, a wholly free and open source, full-featured PCB EDA suite (aside from certain features like panelization...).

 But sometimes you need to draw a nice schematic by itself, and not for a PCB design. I created [this library ](https://github.com/ElectronicToast/device-symbols) of symbols of generic transistors and logic gates. 
 
 This library has been useful for me in drawing schematics and other documentation for homework assignments and projects, such as this differential operational transconductance amplifier (OTA) design for the analog / mixed-signal IC design course at USC.

<img loading="lazy" src="{{ site.baseurl }}/images/ota.webp" width="1600" height="1011" alt="Transconductance amplifier schematic">

Source: <a href="https://github.com/ElectronicToast/device-symbols">ElectronicToast/device-symbols</a>

