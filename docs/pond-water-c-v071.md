# Milestone v0.71 — pond water texture and shoreline transition (C, 6/1/2)

Scope: the existing local pond in later PS1 footage C425–450. The source shows
turquoise water with cloudy granular patches, smoother organic variation and a
dark curved shore. The exact original world coordinates, lighting algorithm,
water motion, depth and damage are unknown. No source pixels are incorporated.

## Native visual refinement

- Independently generated periodic 64×32 RGB555 water tile: multiscale
  smooth mottling, irregular rounded cellular depressions, subtle fine
  detail. No regular intersecting sine lattice. Uses the same native texture
  slot and unchanged 508-triangle clipped water mesh/UV draw loop.
- The previous flat dark decorative band is replaced by a native GPU
  Gouraud gradient from teal at the water edge to dark green at the outer edge.
  The original 40 outer rim coordinates are unchanged. Cache is initialized
  once at load; clipping interpolates green and blue attributes at the
  existing near plane and uses the same ordering-table depth bias.
- The first gradient candidate revealed dotted dark hairlines caused by
  rounding between the offline clipped mesh and the fixed-point ring. The
  final decorative inner ring overlaps inward by 24 fixed-point radial units
  (measured 7.62–10.30 world units). All 40 outer and 40 inner coordinates are
  verified from actual emulator guest RAM. Local isolated dark-hole count
  drops from 48 (v0.70), through 44 (gradient-only), to 2. This is a local
  selected-mask result, not a claim that every possible viewpoint is seam-free.

## Local color measurements

The following quantiles come from selected teal pixels in nine C425–450
native-size reference frames and seven native pond views. The source masks
exclude the predominantly green pads, actors and HUD.

| Percentile | Source RGB | v0.70 | v0.71 |
|---:|---|---|---|
| 10 | 0,81,78 | 0,89,90 | 0,80,82 |
| 25 | 0,101,96 | 0,97,106 | 0,97,98 |
| 50 | 0,108,104 | 0,105,106 | 0,105,106 |
| 75 | 2,113,109 | 0,105,115 | 0,113,115 |
| 90 | 3,123,118 | 0,113,123 | 0,121,123 |

Summed absolute RGB distance across the selected percentiles decreases from
73 to 34. This is a local palette measure, not a whole-game fidelity score.

## Controller and geometry preservation

- All 80 previous native lily-pad rim/UV records remain exact. The five pads,
  flowers, cap, character, movement, collision, elliptical wet-contact rules
  and all other 23 arrays are unaltered.
- 16 paired native pond captures per format retain exact controller frame,
  root, yaw, heading, contact, landing and pickup states; 606,367 changed
  pixels per format are confined to the combined water/shore color masks.
  All other pixels and 9,744 selected HUD foreground pixels are exact.
- Additional held-out normal-controller seven-update short jump from the
  wet entry lands at x=-4444, z=5954, y=-18 on the near pad (136 world units
  east of center); wet state, one contact, one landing, frame 9725 and no
  overflow match v0.70 and both native formats. This confirms playable
  support in the formerly over-deep notch sector, without changing collision.
- The intentionally provisional visual shoreline and wet ellipse were already
  different. At z=5350, sample x=-4490 is ellipse-only; at z=6150, sample
  x=-4290 is mesh-only. These model-space witnesses do not establish original
  collision or a reachable emulator defect. No wet rules are silently changed.
- All 164 earlier native gameplay/conversation/idle/lateral/camera/flight views
  and 14 menu/return views per format are pixel-identical. All 240 control
  checks per format and older archived/current regressions pass. Pond benchmark
  remains 300/600 updates, 862 max polygons, zero overflow; witch/daylight/bird
  thresholds unchanged.

Independent full atlas regeneration matches all 24 arrays. Linker end grows
2,164 bytes (960-byte shore cache plus code/alignment); nominal RAM gap
210,704 bytes (~206 KiB) before stack/heap. Clean independent rebuild yields
byte-identical EXE/CUE and all 775 disc sectors outside timestamp and EDC/ECC
metadata. Emulator-only validation; no original ROM or physical console test.

Next: the raised blue platform cap, source-observed pose/scale, and late
pond pickup sequence. The black frames after C450 are not a confirmed
designed gameplay mechanic.
