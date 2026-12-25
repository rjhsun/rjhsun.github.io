---
layout: project
type: project
image: images/bifrost.webp
title: Bifrost
permalink: projects/bifrost
# All dates must be YYYY-MM-DD format!
date: 2020-02-06
labels:
  - PCB Design
  - Arduino
summary: WS2811 addressable LED strip controller.
---

<img class="side" src="{{ site.baseurl }}/images/bifrost.webp" width="1600" height="1200" alt="Bifrost LED controller board">

Mid junior year at Caltech, I learned that addressable LED strips existed, and I was hooked. I embraced the idea of visualizing music with LED strips. For example, I could analyze audio with a Fourier transform and display its spectrum on LEDs. 

After a year of messing around with LED strips, I decided to make a PCB for a permanent LED fixture in my dorm room, and [Bifrost](https://github.com/rjhsun/bifrost) was the result. This is a PCB that turns an Arduino Nano into a capable LED controller that can read audio from an audio jack or microphone module. I also implemented [OTA flashing](https://github.com/rjhsun/hc05-ota-adapter) of Arduinos using a common HC-05 Bluetooth module. 

The name Bifrost comes from Norse myth, in which it is the rainbow bridge between Midgard, the world of humans, and Asgard, the realm of the gods. 

This is a demonstration of a music reactive flame effect on a pair of LED strips. 

<iframe src="https://www.youtube-nocookie.com/embed/sCmf3V_FEFw" title="Bifrost music reactive flame effect" loading="lazy" allowfullscreen></iframe>

Source: <a href="https://github.com/rjhsun/bifrost">rjhsun/bifrost</a>
