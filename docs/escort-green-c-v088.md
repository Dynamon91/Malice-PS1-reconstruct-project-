# v0.88 — late green ground material, C 6/1/13

## Observed and estimated
Later PS1 C1407/C1420/C1440/C1450/C1410/C1425/C1460 shows broad leaf shapes and variable green light, with dark surroundings. Exact original texels, lighting and map positions are unknown. This is an independently drawn native texture, without source pixels.

## Implementation
A reproducible generator creates an opaque 64×64 RGB555 atlas with 72 layered periodic broad leaves, tinted faces/veins and mottled base. The existing VRAM rectangle (896,256), UVs, native code, geometry, collision and lighting are unchanged.

## Actual verification
- 20 matched controller views per format. All 390,878 changed pixels are confined to actual green top support; isolated material-off backgrounds, state and sampled packet counts exact.
- Aggregate local source palette distance 480→68. Selected native green-channel pixels ≥240 fall 37,718→0 (source selection has 59); this is not global fidelity.
- Approximate motif comparison aggregate 5,554→1,908, 10/11 improve. Bright upper scene comparison worsens 207→300; exact position/lighting not established.
- Actual 100/600 VBlank benchmark unchanged, maximum 1,228 polygons.
- 240 controller checks, 2,816 camera stress updates per format, zero rejected GPU submissions; 97,324/114,688 bytes peak, all 352 sampled HUD masks exact.
- The old bright-green assertion assumed more than 2,500 green-channel >120 pixels; the intentionally less saturated atlas produces 1,985. Historical pre-v0.88 assertion replayed against archived v0.87 (6,846), while current vegetation-presence test verifies 6,871 green pixels (5,202 lower-image) and 2,653 brighter highlights. Independent green-off comparison gives zero green pixels on the sampled entry image. No gameplay or rendering code altered.
- Independent rebuild and historical regressions.

See [verification](../verification/test-escort-green-v088.log). Source footage and comparative imagery remain private. Emulator only; no original prototype ROM or physical-console test.
