# C 6/1/2 — Feline brush material and tip (v0.75)

## Evidence and limits

C447.0–447.9 (later PS1 footage, exact build ID not asserted) shows
the long red/black brush during a raised pond departure. The rounded rear
at C447.6 is orange-red, not uniformly pale. C381 and C448.0–448.1 show
the pale ventral surface clearly when exposed by an inverted pose.
C375–381, C460 and C470 corroborate the color split; earlier PS1 footage
is supplementary. No later-console designs or captured video pixels are
used in the authored texture.

## Implementation

- Independent 64×64 RGB555 brush material with a narrowed irregular
  ventral field, warm boundary and five separated tapering dark bands.
- Eight cap triangle colors follow the rounded orange-red rear with a
  pale lower wedge. Ring positions, UVs, native VRAM upload, rig, joint
  pose, head/body/paws and physics are untouched.
- The initial candidate merged two dark stripes at dorsal column 56.
  Preserve the earlier separated dorsal taper; extend the stripe ends
  over the widened red flanks. Native C decoder and generator tests
  enforce separation, bounds and deterministic packed bytes.
- An independent marker-only native diagnostic uses opaque magenta for
  precisely the tail texture and cap triangle colors. Compare real
  controller captures against both prior and current build, requiring
  every changed visible pixel to belong to the marker.

Original textures and meshes remain unavailable, so these changes are
a local source-informed interpretation, not recovered originals.

## Verification

- 143 matched native controller poses per format: eight orbit views,
  52 camera/action views, 46 rear/side pond poses, ten crystal-route
  views, five shoreline-crossing, ten pad walk-off and twelve cap views.
  All 92,579 changed visible pixels are confined to the actual tail
  marker. EXE and CUE captures match exactly.
- The additional title/selector/cat/return route has 819 changed pixels
  inside the tail marker only; the other 13 captures are exact; all 26
  horizon and two normal forest replay views remain pixel-identical.
- Selected mid-flight source fraction: red 8157 / pale 338 (96.02%).
  Native rear: 15782 / 4116 (79.31%) to 18684 / 586 (96.96%).
  Native side: 14788 / 4593 (76.30%) to 17748 / 799 (95.69%).
  This is a local color proportion, not a reconstruction accuracy score.
- Water-origin inverted tail cream remains visible: 1459 to 1201 and
  3421 to 2937 pixels in two rear samples; 2604 to 2100 and 2749 to
  1688 in two side samples. All movement and pose records match, with a
  single side-view polygon-count variation 399 to 398 at age 24;
  the marker build has the same 398 count and every non-tail pixel
  remains exact. No mesh/UV/physics code changed.
- Native decoder guarded 4096 words, SHA-256
  `456882093bd9f734b92076d80b3cc25da6c72bc7c85e6d4aea7527e939693701`.
  Five dorsal columns preserve all five separate dark bands; independent
  regeneration yields byte-identical packed header.
- All 240 control checks per format pass; 300/600 pond updates
  (max 922 polygons), 300/600 witch updates, 150/600 daylight updates and
  documented bird approach timing unchanged.
- Independent clean rebuild matches PS-X EXE/CUE exactly; all 777
  sectors match except ISO timestamp/derived metadata at sectors 16/22.
  Linker end 0x801cddf4, nominal 205324-byte gap to 2 MiB.
