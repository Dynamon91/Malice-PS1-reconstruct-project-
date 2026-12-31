# C 6/1/13 — curved teal root and moss material (v0.85)

C1308/1311 show dark teal matte bark under an irregular green fringe;
C1313 provides a brighter close view of broad staggered rectangular
scales, and C1324 shows a brightly lit green cap. Existing root
geometry is an independent reconstruction, not recovered original mesh.

## Implementation

- Independent opaque native 96×64 RGB555 atlas: staggered bark
  scales, irregular scalloped dark fringe and moss cap.
  Lossless compression, all 6,144 words nonzero and bit 15 clear.
- Separate VRAM rectangle (800,320,96,64), preserving pillars,
  floor, walls, other trunks and the distinct late arch.
- Three local angular UV bands with alternating longitudinal
  orientation. Only the opening root material changes; geometry,
  visibility rule, route, collision and actors remain unchanged.
- Makefile declares the generated header dependency.

## Actual verification

- 16 matched controller views per format: approach, close camera,
  eight orbits and the following pillar. Fifteen changed; the pillar
  capture is exact. All 421,943 changed image pixels are within actual
  root-on/off support. Independent old/new root-off backgrounds exact.
- Local source teal quantile distance in eight selected captures
  improved 3415→886. Brighter close C1313 comparison 2111→968
  aggregate (six improve, two darker orbits worsen); visible moss
  against C1324 improves 1156→784. C1313 also informed the motif,
  so it is a separate comparison rather than an independent holdout.
  These are local metrics, not whole-game accuracy.
- Exact gameplay traces. Five sampled views emit one extra packet;
  remaining counts unchanged. Actual active-root 600-VBlank benchmark
  remains 120 updates, max1671 polygons, zero overflow; following pillar
  benchmark remains 150/600 max1488.
- 240 native controller checks per format; unrelated matched native
  captures unchanged. Clean independent native build compared.

Next: correct pre-existing graphics-packet starvation discovered in
previously untested late corridor camera rotations, then refine the
local slate floor and masonry.
