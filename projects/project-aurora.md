---
layout: project
type: project
image: images/aurora-card.webp
title: Aurora
permalink: projects/aurora
# All dates must be YYYY-MM-DD format!
date: 2022-09-14
labels:
  - PCB Design
  - Embedded Systems
  - Teensy
summary: Gen 3 LED controller with GUI and SD card.
---

*Made in collaboration with [cruzsbrian](https://github.com/cruzsbrian).*

<img class="side" src="{{ site.baseurl }}/images/aurora.webp" width="1200" height="1600" alt="Aurora board showing its pattern menu">

My earlier LED controllers, [Bifrost]({{ site.baseurl }}/projects/bifrost) and [Nibelung]({{ site.baseurl }}/projects/nibelung), need to be reprogrammed every time you want a new pattern. Aurora has a screen and a knob instead. 

Aurora is built around a Teensy 4.0 and drives up to eight WS2811-style LED strips in parallel. Microphone and aux input are provided for audio visualization.

Patterns are implemented as small Lua scripts on an SD card. To add or change a pattern, the SD card can be removed and its script can simply be edited, with no need to recompile or even reboot. A pattern can also define custom parameters, such as speed or color, which show up as sliders on the display.

Source: <a href="https://github.com/cruzsbrian/aurora">cruzsbrian/aurora</a>
