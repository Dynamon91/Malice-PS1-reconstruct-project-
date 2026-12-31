# Milestone v0.70 — native pond lily pads and folded blue flowers (C, 6/1/2)

Scope: the five existing lily pads and three visible flowers in the local
pond study. Later PS1 footage C (435–444 seconds, exact build ID unverified)
shows broad curved green pads, slightly irregular edges, radial ridges and
water dimples with upright dark-blue flowers. C426/430/434 show the shore;
C446/448/450 show the cap and water traversal. Earlier versions and later
Xbox/PS2 material are not substituted for C.

## Independent design and visual/physical correction

- One independently generated 64×32 RGB555 disc material: warped broad radial
  ridges, shaded lobes, sparse small water dimples and subtle rim highlights.
  Green palette is measured locally against C436/437/438/440, no source pixels
  incorporated. Each leaf has a distinct texture rotation and rim orientation.
- Replace twelve-sided fans with deep radial notches by sixteen-sided, mildly
  scalloped and gently relieved rims. The center, support circle, height,
  leaf placements and surrounding gameplay are unchanged. The earlier deep
  cutout showed water inside the invisible circular support; the new outer
  outline encloses all of that existing conservative collision area.
- Three folded six-petal flowers with closed four-triangle folds, differently
  angled points and green tapered cups. The original exact geometry and
  proportions are unknown.
- Static fixed-point geometry and UVs are initialized once and cached.
  Back-facing outer rims are skipped; the visible top fan remains complete.
  Initial two- and one-ring realtime candidates dropped the 600-VBlank pond
  benchmark to 200 updates. The final cached mesh restores 300 with maximum
  862 polygons (previously 849), no overflow.

## Native validation

The actual cached native geometry was read from emulator RAM, not merely
computed by a host approximation. All 80 outer edges enclose the unchanged
five support circles, with minimum measured clearance 6.10 world units; all
80 rim vertices, ten-unit side depth and UV bounds validate. Three flowers
have 108 actual triangular faces in the cached mesh; no missing facets.

16 actual matched controller captures per format cover shore, water contact,
two landings, eight orbit orientations, two zoomed views, orbit restoration,
and raised cap landing. The frame, player root, requested yaw, heading,
contact and pickup mask, landing count and overflow records match the v0.69
route exactly. 344,728 pixels differ per format, confined to the combined
green/blue leaf/flower masks (including pixels newly covered). All other
pixels and the HUD are identical; every paired EXE/CUE image is identical.

Green pixel quantiles over four selected C views (after native-size scaling)
and four selected native pad/side views:

| Percentile | Source RGB | v0.69 RGB | v0.70 RGB |
|---:|---|---|---|
| 10 | 0,57,3 | 0,72,8 | 0,56,0 |
| 25 | 0,63,5 | 0,80,8 | 0,64,0 |
| 50 | 0,71,9 | 8,80,16 | 0,72,8 |
| 75 | 0,81,13 | 8,89,16 | 0,80,8 |
| 90 | 2,100,22 | 8,97,16 | 0,89,16 |

Summed absolute RGB distance across these five selected quantiles moves
98 → 37. This is a local color measurement, not a game-wide similarity
score; source camera/scale, exact geometry, leaf lighting and the unobserved
parts of the level remain estimates.

23 of 24 native cat atlas arrays remain byte-identical; independent full
regeneration matches all 24. The exact support, pond membership, collision,
water mesh, shoreline, cap gameplay, trees, arch, splash and movement source
remain unchanged. All 164 earlier gameplay/conversation/idle/lateral/camera
views and 14 menu/return views per format are pixel-identical. All 240 control
checks per format, all older historical regressions, and 300/600 pond,
300/600 witch, 150/600 daylight and bird approach thresholds pass.

The final cache uses 9,360 bytes, with a total linker-end increase of 11,476
bytes. Nominal gap to two MiB RAM boundary: 212,868 bytes (~208 KiB) before
stack/heap. Clean independent rebuild yields byte-identical EXE/CUE; disc
sectors match apart from mkpsxiso timestamps and dependent EDC/ECC.

Next: water material/shore and the raised cap shape, local camera and observed
remaining pickup locations. The black frames after C450 are not a confirmed
designed gameplay mechanic. No archival ROM recovered or physical hardware
test performed.
