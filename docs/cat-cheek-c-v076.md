# C 6/1/2 — Feline pale cheek lobes and native head vertex cache (v0.76)

## Evidence and bounds

C375.50, C381.00, C460.75, C461.00 and C462.00 show broad pale
lateral cheek lobes reaching behind the green eye, with a red upper
crown and small projecting snout. The later PS1 evidence remains the
primary reference, not a confirmed build identifier. J32/J37 supplement
front and three-quarter views; the central rear is red. No reference
pixels or later-console designs are used in native assets.

## Implementation and reproduced error

- Replace the small muzzle-side triangle with an independently modeled
  faceted cheek lobe, extending the tip back toward the ear root.
- Subdivide two existing lateral head facets for the pale mask; retain
  a red central rear, original eye/face UVs, ears, nose, body and tail.
- The unoptimized third candidate reduced the native pond benchmark
  from 300 to 200 simulation updates per 600 VBlanks. Cache each shared
  head vertex in world space once per pose, preserving the original
  integer scale/rotation/translation arithmetic, triangle order,
  clipping rules and the complete revised cheek geometry.
- Independent old/new head-marker diagnostic builds replace only the
  head palette and facial texture with opaque magenta; the geometry and
  controller state remain native. All visible changes must be contained
  in the union of the two actual GPU masks.

Original prototype assets, exact camera and hidden mesh surfaces remain
unknown. This is a local reference-guided reconstruction, not recovered
geometry.

## Verification

- 143 matched native controller poses per format: 8 orbit, 52 camera/action,
  46 rear/side pond poses, 10 crystal-route, 5 shoreline crossing, 10 pad
  walk-off and 12 cap views. 7,552 changed visible pixels are confined to
  the union of actual old/new head masks, with 9 views pixel-identical
  and all simulation state fields exact. EXE and CUE images match.
- Selected C460.75/C461.00/C462.00 head crops contain 4,283 pale,
  3,509 red and 312 green pixels under the documented local masks;
  selected pale proportion 52.85%. Native front/three-quarter views
  improve 28.72% → 37.35%, side views 13.83% → 21.19%. These local
  color proportions do not quantify whole-game fidelity. Visible
  selected green-eye pixels are unchanged at every orbital view
  (front/three-quarter 74, side 14), direct rear pale remains under 5%.
- 8 native orbit images per format are exactly identical before and
  after the shared head vertex cache. One rear-view packet count
  differs 322 → 331 with no changed framebuffer pixels or state;
  all other orbital packet counts match. The unoptimized candidate
  had 200 / 600 pond updates; the final optimized geometry reaches
  300 / 600 with max 932 packets and zero overflow.
- 240 control checks per format; witch 300/600, pond 300/600 and
  daylight 150/600 updates retained. The other 41 non-cat day/menu
  frames are pixel-identical; the menu route cat entry changes only
  20 visible pixels within the native head masks.
- Clean independent EXE and CUE byte-identical; 779 disc sectors match
  except ISO timestamp/derived EDC/ECC data in sectors 16/22.
  Linker end 0x801cf2b4, nominal 200,012-byte gap to 2 MiB.
