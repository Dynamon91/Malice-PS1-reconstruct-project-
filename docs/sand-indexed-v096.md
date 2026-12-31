# v0.96 — lossless native texture memory saving

## Native implementation

Both 128×64 RGB555 sandy-area atlases use an exact 8-bit dictionary of 16-bit pixel words (82 and 213 distinct values). The bounded decoder uses the pre-existing texture staging buffer and unchanged VRAM destinations. No source pixels, geometry, texture colors, gameplay or HUD change.

The two payloads save 15,794 bytes. The linked static image saves 15,632 bytes, increasing the reserve before heap and stack from 113,376 to 129,008 bytes. This is measured in the PS1 native linker map, not an estimate of free memory on real hardware.

## Actual verification

- Each 8,192-word atlas decodes exactly to its previous RGB555 words and SHA-256. Independent generator reproducibility, malformed-input handling and host buffer canaries pass.
- 23 actual Area7 controller captures and 256 orbit counters are identical for each format, no rejected GPU submissions; 120 updates per 600 VBlanks retained.
- Three actual cold/re-entry transitions in each format retain 6 VBlanks to scene and 4 to the next frame, all three images exact.
- Prior 3,072 Area13 orbit stress captures/counters and 384 sampled HUD masks unchanged. Full 240 controls per format, independent clean build and historic regressions.

See [verification](../verification/test-sand-indexed-v096.log). This is a memory-only improvement, not a visual fidelity claim. Emulator only; no original prototype ROM or physical-console test.
