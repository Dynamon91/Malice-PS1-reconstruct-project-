# C 6/1/5 — native environmental materials v0.48

This is an evidence-calibrated visual refinement of an independent PS1 reconstruction. C refers to the later user-supplied PS1 recording; its exact build identification is unknown. The PS2/Xbox release is not a reference. Source footage is kept private. The original mesh, texture bytes and lighting parameters are unavailable.

## Reference observations
- C 580–600 seconds: dark green grass and broad, irregular olive-brown bark; sparse darker leaf clusters; softer transitions from the grassy bank to bright water.
- C 605–615: blue distance, cyan cellular-ripple water near the player and rounded bright clouds. C 715–730 confirms related palette changes in the later bank area.
- Native textures are independently generated 64×64 RGB555 materials and a 128×64 sky. No frame pixels used. Periodic texture noise and fewer broad irregular bark ridges reduce repeated pinstripes; sharply contrasted brown bank walls are replaced with a green shore gradient. Water uses a periodically wrapped independent cellular pattern and distance-dependent per-vertex RGB modulation. Gouraud textured triangles share world-space vertex modulation; the near shore is brighter, tree base shaded, and roots use bark material. Cloud silhouette is independently approximate.
- No new map, topological or collision claims. The layout, camera, character model, animation, HUD, enemy logic and other modes are unchanged. Further environmental silhouettes, foliage, horizon geometry, scale, lighting and source camera comparison remain necessary.

## Palette measurements
Source crops use 640×480 normalized frames from C (crop of the game surface, no editing of colour). Native frames are 320×240. The windows are chosen by material, not exact spatial alignment or equal lighting. RGB channel medians only; these differences are **not** whole-screen similarity measurements.

| Material | C frame sample window (x0,y0,x1,y1) | target RGB | native v0.47 | native v0.48 | median L1 |
|--|--|--|--|--|--|
| Grass | 590s (20,270,140,440) and 580s (120,80,240,135), intermediate target rounded | 1,72,5 | 0,80,8 | 0,72,0 | 12 → 6 |
| Bark | 580s (10,60,65,125) | 68,66,0 | 98,56,8 | 74,64,0 | 48 → 8 |
| Near water | 610s (410,275,550,350) | 2,203,244 | 0,137,213 | 0,178,238 | 99 → 33 |
| Far water | 610s (300,90,480,165), approximate blue backdrop | 0,86,200 | 0,97,255 | 0,64,205 | 66 → 27 |

Native sample windows and exact v0.47 red-pixel checks are in tests/check_day_environment_frames.py. The independent random stream preserves all following non-atlas generated data exactly. The 5 original red-lock render submasks retain identical positions and colours, not merely similar spans.

## Verification
- 240 controller-driven checks passed for each native EXE and BIN/CUE under PCSX-ReARMed r26 e18c574, HLE BIOS. Daylight 600 VBlanks/150 updates, maximum 1,323 polygons, zero packet overflows.
- Ten new selected palette, red-pixel and generated-asset checks, plus all preceding model, HUD, scene and RLE regressions. All passed. `_end=0x801bfca8` leaves approximately 256.8 KiB before heap/stack.
- Clean recompile reproduces the EXE and CUE byte-for-byte, all 762 raw disc sectors outside volume/root timestamps and associated EDC/ECC. The two differing metadata sectors (16/22) contain only timestamps and dependent checksums. No hardware verification.
