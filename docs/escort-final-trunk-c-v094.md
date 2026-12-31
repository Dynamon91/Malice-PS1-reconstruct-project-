# v0.94 — final green-lit trunks, C 6/1/13

## Observed and estimated

Later PS1 C1459.5 shows exposed green-lit tree trunks with dark, irregular creases and organic bark. The material and hidden geometry are unknown. This is a local visual approximation of two trunks, not a reconstruction of the original texture data.

## Native implementation

An independently generated 64×64 opaque RGB555 organic bark atlas at VRAM (768,384), with irregular longitudinal ridges and muted local face shading. Only the two final trunks at (640,8280) and (-635,8650) use this material. Existing geometry, placement, visibility and collision are unmodified; earlier trunks are unchanged.

## Actual verification

- 17 actual matched controller captures per format, 15 changed; 212,058 changed pixels confined to the actual two-trunk support. Trunk-off backgrounds and gameplay exact.
- In five selected native views compared with source C1459.5, aggregate local RGB quantile distance improves from 3,790 to 1,463, all five improve. Perspective and lighting are not identical; this is not a whole-game fidelity measure.
- 100 updates per 600 VBlanks retained, maximum 1,205 polygons unchanged.
- 240 full controls per format, 2,816 late and 256 early camera stress updates with exactly preserved packet counts, zero rejects and all 384 sampled HUD masks exact; peak 100,424 of 114,688 bytes.
- Independent rebuild and historic regressions.

See [verification](../verification/test-escort-final-trunk-v094.log). Source footage and comparative imagery remain private. Emulator only; no original prototype ROM or physical-console test.
