---
layout: publication
type: publication
title: Rapid Full-Wave Training-Data Synthesis for Deep-Learning Surrogates
# All dates must be YYYY-MM-DD format!
# Online publication date from Google Scholar; journal issue: June 2026.
date: 2026-04-01
labels:
  - Deep Learning
  - Inverse Design
  - Computational Electromagnetics
summary: MWTL 2026
venue: IEEE MWTL
authors: V. Chenna, J. Ho, J.-H. Sun, and C. Sideris
image: images/mwtl-surrogate.webp
image_alt: Pixelated antenna layouts feeding a neural network
image_width: 1500
image_height: 1000
---

V. Chenna, J. Ho, **J.-H. Sun**, and C. Sideris, IEEE Microwave and Wireless Technology Letters, vol. 36, no. 6, pp. 838-841, Jun. 2026.

[Read on IEEE Xplore](https://ieeexplore.ieee.org/document/11468365/)

<!--- split -->

Training deep-learning surrogate models for electromagnetic inverse design requires large datasets that are expensive to generate with conventional full-wave solvers. This work combines a **Precomputed Numerical Green Function (PNGF) solver** with **direct binary search** to rapidly produce high-quality, large training datasets within a fixed computational budget.

A proof-of-concept deep-learning model predicts the performance of pixelated metallic antennas on dielectric substrates. The training dataset, with **six million full-wave simulations**, was generated **more than 3,600 times faster** compared to the time required with Ansys HFSS. Because the simulations include the substrate directly, the model does not require transfer learning from free-space data, unlike prior approaches.
