# v0.95 — orange-green plant, C 6/1/7

## Observed and estimated

Later PS1 C858–861 shows a tall orange angular crown, striped green/yellow lower bulb and broad curved green leaves. Its name, function and hidden geometry are unknown. This is a local independent visual approximation.

## Native implementation

A sculpted low-poly plant with broad folded six-leaf geometry, green/yellow faceted bulb, tapered orange crown, subtle native Gouraud shading and conservative closed-face visibility. Existing root position and sway timing are retained; interaction, placement, traversal and collision are unmodified.

## Actual verification

- 23 matched controller captures per format, 22 changed; all 329,356 changed pixels confined to the actual plant support. Plant-off backgrounds and gameplay exact.
- In the selected native ramp view, orange crown width/height changes from 1.05 to 0.61, compared with 0.72 in selected source crops; perspective is not identical.
- The detailed trial was slower; geometry simplified and measured 120 updates per 600 VBlanks retained (maximum polygons 1,960 to 2,011).
- 240 full controls per format, 256 new Area7 orbit stress updates, no rejected GPU submissions, peak 63,784 of 114,688 bytes; all 16 sampled HUD masks consistent.
- Prior 3,072 Area13 stress updates, counters and 384 sampled HUD masks unchanged, zero rejects. Clean build and historic regressions.

See [verification](../verification/test-sand-plant-v095.log). Source footage and comparative imagery remain private. Emulator only; no original prototype ROM or physical-console test.
