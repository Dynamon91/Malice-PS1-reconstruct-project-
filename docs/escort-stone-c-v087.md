# v0.87 — local slate and blue masonry, C 6/1/13

## Observed and estimated
Later PS1 source C1399 shows irregular slate with green staining; C1400 and C1404 show dark blue block walls. Original texels, hidden topology and lighting are unavailable. These are independently drawn local materials, not recovered assets.

## Native implementation
Generated 64×64 opaque RGB555 atlas at VRAM (896,320). Material 4/5 mapping only for the z4310–5050 threshold floor, z5050–5280 ascent, low ribs and passage walls. Entrance shade 150 tapers to 70 by z4870. Geometry, collision, actor logic, and prior conservative far-packet culling are unchanged. Reproducible generator and full dependency.

## Actual verification
- EXE and BIN/CUE: 15 matched controller views per format, 591,486 changed pixels all within local stone support established by independent old/new stone-off diagnostics. Off backgrounds and gameplay states exact.
- Entrance local palette-quantile distance 723→571; interior 384→307. All seven sampled local comparisons improve. This is not a game-wide fidelity metric.
- 100 gameplay updates per 600 VBlanks retained, maximum 1,869 polygons unchanged in local benchmark.
- 240 controller checks per format; 22 actual camera orbits / 2,816 sampled frames, zero rejected GPU submissions, high-water 97,324/114,688 bytes; all 352 sampled HUD masks exact.
- 409 non-area-13 capture files byte-identical; independent rebuild and historical regressions.

See [verification](../verification/test-escort-stone-v087.log). Source footage and comparative imagery remain private. Emulator only; no original prototype ROM or physical-console test.
