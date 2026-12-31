# v0.93 — final olive-bark arch, C 6/1/13

## Observed and estimated

Later PS1 C1458–1461 shows a broad tapered arch with olive/moss-green shading, mottled organic bark and darker creases. Exact material data, invisible geometry, and plant identity are unknown. This is a local independent visual approximation.

## Native implementation

A deterministic independent 64×64 opaque RGB555 organic atlas, using periodic value noise at several scales, and local muted per-facet vertex shading. Dedicated VRAM rectangle (896,384) on the existing escort green page, no overlap within the scene. The arch geometry, conservative depth visibility, traversal and collision are unmodified. Two-by-two tiled UVs maintain organic variation at the original PS1 resolution.

## Actual verification

- 17 matched actual controller captures per format, all changed; 213,229 changed pixels confined to the actual arch support. Arch-off backgrounds and gameplay exact.
- In six selected views compared with source C1459.5, aggregate local RGB quantile distance improves from 1,825 to 684, all six improve. Perspective and lighting are not identical; this is not a whole-game fidelity measure.
- 100 updates per 600 VBlanks retained, maximum 1,205 polygons unchanged.
- 240 full controls per format, 2,816 late and 256 early camera stress updates with exactly preserved packet counts, zero rejects and all 384 sampled HUD masks exact; peak 100,424 of 114,688 bytes.
- Independent rebuild and historic regressions.

See [verification](../verification/test-escort-arch-v093.log). Source footage and comparative imagery remain private. Emulator only; no original prototype ROM or physical-console test.
