# v0.122 — golden ground motif

The broad golden ground motif visible in C248 is now represented by an independently authored rough radial 64 × 64 RGB555 texture, an irregular cutout and four native flat ground quadrants. Its exact source identity, elevation and lighting are unknown, so the existing collision height and all gameplay remain unchanged. The earlier more costly fan was rejected; the final quadrants preserve the previous update pace.

## Actual verification

- 68 fixed-phase late-route views, seven visibly altered, 141,064 pixel changes confined to golden floor support. All 440,025 previously visible rider-support pixels remain visible, and the same 329 gameplay updates remain exactly 1,110 VBlanks, peak packet usage 42,152 bytes with zero rejects. Three selected local C248 RGB quantile distances change 1,795→73, 1,834→114, 1,856→151; viewpoint differs, not a global fidelity score. All 67 preceding rider/UI captures remain exact.
- Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format. Full 240 native controller checks per format.

See [native proof](../verification/test-wing-gold-floor-v122.log). The original prototype is still unrecovered; only a partial independent recreation exists, and physical PlayStation hardware remains untested.
