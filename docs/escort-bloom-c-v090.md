# v0.90 — magenta blooms and rendering safeguards, C 6/1/13

## Observed and estimated
Later PS1 C1391–1395 shows elongated faceted magenta flowers with reddish upper stems, muted brown lower stems and blue collars. C1415 and C1430/C1435 show similar motifs on the green terraces; C1455 is a cropped final bloom. Exact hidden geometry, identity and original cluster counts are unknown.

## Native implementation
Independent closed six-sided heads, tapered endcaps, four-sided segmented stems with narrow collars and restrained warm flecks. Existing local placements, collisions and gameplay remain unchanged. Conservative complete-bloom frustum rejection and correct winding of closed mesh faces preserve the native packet budget; culling is restored before the separate highlights.

## Actual verification
- 22 matched controller views per format; 21 changed, all 26,392 changed pixels confined to actual bloom support; bloom-off backgrounds and gameplay exact.
- Initial detailed trial slowed to 85 updates per 600 VBlanks. Conservative full-plant visibility restores 100; the narrower trial subsequently caused 135 rejected GPU submissions in the existing late route. Corrected winding removes all rejected submissions while retaining the visible silhouette (793 sampled pixel changes vs rejected trial, 6 pixels lose former support and 45 gain support).
- Full 240 controls per format; 2,816 late camera stress updates with zero rejected GPU submissions, high-water 100,864 of 114,688 bytes; all 352 sampled HUD masks exact.
- Additional independent early-cluster normal/close camera route at z3920: 256 updates per format, zero rejected GPU submissions, peak 88,956 bytes, all 32 sampled HUD masks exact. Historical route left unchanged.
- 100/600 VBlank benchmark restored; max 1,228 polygons unchanged. Independent rebuild and historical regressions.

See [local proof](../verification/test-escort-bloom-v090.log) and [renderer correction](../verification/test-escort-bloom-backface-v090.log). Source footage and comparative imagery remain private. Emulator only; no original prototype ROM or physical-console test.
