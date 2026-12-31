# Milestone v0.72 — raised blue mushroom cap (C, 6/1/2)

Scope: the existing raised blue cap in later PS1 footage C426, C438–446.
Distant/approach views show a thick elongated deep-indigo cap with a narrow
cyan stalk, and the close C446 top appears saturated violet. The exact
original dimensions, light/texture and implementation are unknown.

## Independent native model

- Sixteen mildly asymmetric upper points with approximate 157×143 world
  radii, rounded dark side ring and tapered lower bevel. A three-ring
  eight-sided cyan stalk is narrower in the middle and flares into the cap.
  The native upper surface is smooth shaded rather than a flat ten-face disc.
- Dark indigo approach and richer violet close-top shading are a continuous
  camera-depth visual calibration, not evidence of an original dynamic light
  or a gameplay trigger. Only the cap appearance changes.
- Static fixed-point mesh initialized once; no new native texture or VRAM
  allocation. The actual guest RAM records verify all 16 top edges cover
  the unchanged 120-unit support disc, minimum clearance 15.60 world units.
  The original center (-5410,5940), physical top y=-108, floor and all
  controls remain unchanged; rim depression is at most six world units.
- The first curved cap candidates showed triangular side-face bleed over the
  top in close native views. Restricting only the cap's side/under faces to
  three farther ordering-table buckets fixes the visible issue without
  changing actor, pond or other-scene ordering. Selected dark-overlap mask
  pixels in the matched intermediate zoom view drop 569 → 50. This is a
  local diagnostic, not a proof of all possible render angles.

## Selected source color comparisons

Five RGB quantiles from cropped blue cap pixels in three approach source
views C438/440/444 compared with the actual native lily2 approach view:

| Percentile | Source RGB | v0.71 RGB | v0.72 RGB |
|---:|---|---|---|
| 10 | 0,0,36 | 16,16,74 | 0,0,49 |
| 25 | 0,0,43 | 32,16,123 | 0,0,49 |
| 50 | 4,0,52 | 32,16,123 | 0,0,57 |
| 75 | 9,0,61 | 32,16,139 | 8,0,65 |
| 90 | 12,0,79 | 32,16,139 | 8,0,74 |

Aggregate RGB absolute distance 526 → 42. A separate close C446 source mask
compared with the native zoom-1 upper-cap view gives 518 → 144. The local
shape/scale and lighting remain approximate because source camera transform
and original rendering are not available. No game-wide accuracy percentage.

## Verification

- 16 matched pond approach/landing/orbit captures and 12 matched cap
  landing/orbit/zoom captures per format. Actual frame, player root, requested
  yaw, heading, zoom, wet state, contacts, landings and pickup mask exact.
  44,624 + 35,717 changed pixels confined to combined blue/cyan masks; all
  other pixels are exact. 15/16 pond captures change; shore cap is offscreen.
  All corresponding EXE/CUE captures identical.
- Held-out short jump x=-4444,z5954 at y=-18 retains the exact landing and
  contact state, with 533 changed distant-cap pixels only.
- 80 previous pad rim and 40 shore point-pair guest records are exact;
  all existing textures, water, shoreline, lily, flower, support and wet rules
  remain unchanged. Actual cap readback validates 48 ring and 24 stem points.
- All 164 earlier gameplay/conversation/idle/lateral/camera/flight views and
  14 menu/return views per format are pixel-identical. All 240 control checks
  per format and older archived/current regressions pass. Pond benchmark
  remains 300/600 updates with 886 max polygons (previously 862), zero overflow.
- Clean independent EXE/CUE rebuild is byte-identical; 776 disc sectors match
  outside timestamp metadata and associated EDC/ECC. The cache uses 888
  bytes; linker end increases 3,552 bytes, nominal RAM gap 207,152 bytes
  (~202 KiB) before stack/heap.

Next: documented late yellow pickup shapes over water in C446–450; preserve
the same partial area, avoid invented unexplained black-screen gameplay.
No original ROM/source or physical PS1 verification.
