# C 6/1/5 distant water transition (v0.53)

Independent native PS1 reconstruction. C refers to the later user-supplied PS1 recording. No original renderer, terrain mesh, texture bytes or map topology recovered.

## Observations

In C605/610 the cyan cellular water near Alice fades toward a saturated blue mist below the distant pillars. The v0.52 native island orbit shows a hard diagonal end to the finite water grid against a flat blue fill, just below the painted skyline. This is separate from the v0.51 foreground terrain clipping defect.

## Native implementation

- Keep the existing 480-unit water tiles, their positions, texture coordinates, RGB555 art and per-vertex modulation exactly as before. Determine the actual old rectangle after the existing player-distance thresholds. Along its visible edges, add 960-unit-wide visual transition strips. No new collision, land, pickups or traversable surface.
- Generate four 64×64 RGB555 transition textures once on stage entry, using the existing native water tile reflected in the appropriate direction. The exact inner edge matches the previous texture edge; fixed-point smoothstep interpolates every colour channel toward native clear blue. At the inner seam the Gouraud tint equals the old water corner; at the outer edge it is neutral. The materials are not copied from the footage.
- Upload through the existing scratch buffer to the four 16-bit texture pages at x640..895/y64..127, between the v0.52 indexed panorama (y0..63) and CLUT (y128). No new static image array. A first candidate with static compressed textures was replaced by runtime generation to preserve roughly 27 KiB of static headroom.
- Put only these extra strip packets behind the v0.52 opaque skyline in the far OT bucket; the previously rendered near water and local geometry still occlude the background as before. The first island view emits eight visible transition strips. The lower fill now merges into the old water rather than abruptly ending. Some higher sloping edges of the original near/far water mesh remain in other viewing angles; those and the wider fog profile are still to be refined.

## Measurements

The test uses numerical edge masks from five deterministic native v0.52 orbit pictures, not original footage or a global similarity percentage. A sample is a vertical adjacent pixel pair in the lower 120 rows, where v0.52 has exact blue fill (8,64,180) next to strongly cyan water.

| Orbit capture | Samples | Mean RGB L1 before | Mean RGB L1 after | Flat-blue lower pixels before → after |
|---|---:|---:|---:|---:|
| 000 | 88 | 172.5 | 23.2 | 3524 → 0 |
| 016 | 227 | 123.8 | 24.3 | 1909 → 0 |
| 032 | 78 | 164.9 | 22.9 | 2870 → 6 |
| 048 | 30 | 125.8 | 26.6 | 2208 → 0 |
| 112 | 22 | 119.8 | 26.3 | 1759 → 0 |

Across the 445 selected boundaries, average colour jump decreases from 140.5 to 24.1 (82.9% reduction in this local metric). The six remaining clear-colour pixels in view 032 are near the new fade/horizon at y120–122; a flat-blue colour itself is not necessarily a rendering defect. C610 normalized fog sample (56,63,222,100) RGB median (0,87,200); selected upper native transition band (270,120,310,125) changes from (8,64,180) to (4,97,197), palette L1 51→17. Different camera angles and sample lighting; not a whole-image match.

The native runtime tile hashes match an independent fixed-point computation: east 806bd5ee, west 1cf6ae0a, south 47739ffd, north 3b0a9b85. Each old inner texel row/column and clear-blue outside row/column is checked. The public numerical baseline manifest does not contain screenshots. The optional archived v0.52 screenshots reproduce the same edge masks/metrics/hash.

## Verification
- 240 controller regression checks per native EXE and BIN/CUE; 128-step horizon and near-trunk camera routes, exact model/foreground root/horizon checks and health/scene/RLE tests retained.
- Both formats preserve the exact 1,400-pixel island near-water crop, 15,200 skyline pixels, and v0.51 exact 6,400-pixel departure water crop; no false blue terrain pixels reintroduced. All four native generated tile hashes and five edge masks pass.
- 150 updates/600 emulated VBlanks, max 1,489 polygons (previous 1,473), zero packet overflows. PCSX-ReARMed r26 e18c574 HLE. Static end `0x801c954c`, approximately 218.7 KiB before heap/stack. Clean EXE/CUE byte-identical; 781 disc sectors match except ISO recording times and dependent EDC/ECC at 16/22. No physical PS1 test.
