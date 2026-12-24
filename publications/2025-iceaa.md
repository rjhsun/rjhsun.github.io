---
layout: publication
type: publication
title: Fast Inverse Design Using the Precomputed Numerical Green Function Method
# All dates must be YYYY-MM-DD format!
date: 2025-09-08
labels:
  - Inverse Design
  - Computational Electromagnetics
summary: ICEAA 2025
venue: ICEAA
authors: J.-H. Sun and C. Sideris
image: images/iceaa-pngf.webp
image_alt: PNGF reduces a full simulation to the design region and applies tile flips as low-rank updates
image_width: 1500
image_height: 1000
---

**J.-H. Sun** and C. Sideris, International Conference on Electromagnetics in Advanced Applications (ICEAA), p. 850, Sep. 2025.

[Read on IEEE Xplore](https://ieeexplore.ieee.org/document/11306110/)

<!--- split -->

Electromagnetic inverse design typically requires repeated simulations of an entire device, even when each optimization step changes only a small part of the geometry. This work introduces the **Precomputed Numerical Green Function (PNGF) method** to dramatically reduce the cost and improve the speed of evaluating candidate designs.

Portions of the design environment that are unchanging are encoded into a numerical Green function matrix. This produces a linear system whose unknowns correspond to **only the region under optimization**. Combined with direct binary search, the method makes the cost of objective-function evaluation **linear with the optimization region size**. This approach enables rapid design without a previously generated simulation dataset or a trained surrogate model.
