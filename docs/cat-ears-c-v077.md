# C 6/1/2 — Feline swept-back ear silhouette (v0.77)

## Evidence and bounds

C460.75 and C462.00 show narrow red ear tips swept rearward in the
profile/three-quarter animation; C461.00, C375.50 and C381.00 give
additional profiles. J32/J37 show the pale triangular inner ears
from front views and J34/J35 corroborate the red rear folds.
The C footage is later PS1 evidence with unverified exact build ID.
The original geometry, camera and hidden surfaces remain unknown.

## Implementation

- Move only three symmetric tip coordinates in each folded ear:
  outer front 43,-187,154 to 47,-174,126; outer rear 43,-187,146
  to 47,-174,118; inner rim 40,-182,156 to 43,-170,130.
  This sweeps the tip back, lowers it in local space, and slightly
  splays the frontal silhouette.
- Ear roots, closed folded topology, per-triangle colors, face UVs,
  green eyes, cheek lobes, nose, body, tail, cached head transforms,
  cameras, collision and gameplay are unchanged.
- Compare two native independent ear-only marker builds; only the
  ear-triangle draw color is replaced by opaque magenta. Their
  actual GPU masks isolate changed visible pixels to the union
  of old and new ear silhouettes.
- A first candidate swept the tips back but left the frontal profile
  excessively upright. The final candidate lowers/splays the
  tips further, preserving the pale inner surface from the front.

No captured frame pixels or later-console designs are used in native art.

## Verification

- 143 matched native controller poses per format: 8 orbit, 52 camera/action,
  46 rear/side pond poses, 10 crystal-route, 5 shoreline crossing, 10 pad
  walk-off and 12 cap views. 24,756 changed visible pixels are confined
  to the union of actual old/new ear-only GPU masks, 134 changed views
  and 9 exact. EXE and CUE images match; simulation trace fields exact.
- In two perspective-dependent C reference frames, approximate manually
  sampled rearward tip-to-eye / vertical rise ratios are 52/30 (1.73)
  and 33/32 (1.03). These are local landmark observations, not a match
  to the unknown original camera or a whole-game accuracy score.
  Actual side orbit 2 changes 0.292 → 0.642 (tip 127,81 → 137,83);
  side orbit 6 changes 0.397 → 0.793 (189,79 → 179,82). The mean native
  ratio 0.345 → 0.717 moves in the source-observed direction while the
  eye centroids and all selected green-eye pixels are exact.
- Three front/three-quarter orbit views retain visible pale inner
  surfaces: selected pale pixels 193 → 272; rear-facing orbit 0
  retains zero pale and zero green, red fold remains visible.
- Menu route cat entry 159 changed ear-only pixels, other 41 non-cat
  day/menu frames exact. All 240 control checks per format pass;
  witch 300/600 updates (max 1287 packets), pond 300/600 (max 934),
  daylight 150/600 (max 1437), prior bird timing retained; zero overflow.
- Clean independent EXE and CUE byte-identical; 779 disc sectors match
  apart from timestamp/derived EDC/ECC data in sectors 16/22.
  Linker end 0x801cf2c4, nominal 199,996-byte gap to 2 MiB.
