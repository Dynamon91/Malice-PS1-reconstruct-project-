# v0.123 — red heart and leafy base

The bright red angular heart and lime-green leafy base visible to the rider’s right in C247 are now represented by an independently authored low-poly two-lobed silhouette, beveled visible side and five leaf lobes. Placement and visual culling after passage are estimates from the footage; the original function, reward and full geometry remain unknown. The existing seen state, HP, controls and route are unchanged.

## Actual verification

- 68 fixed-phase late-route views, 17 visibly altered, 14,370 changes constrained to heart/leaf support. All 440,025 previously visible rider-support pixels remain visible, with 1,263 additional pixels. The same 329 gameplay updates remain exactly 1,110 VBlanks, peak packet usage 42,152 bytes with zero rejects. All 67 preceding rider/UI captures remain exact.
- Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format. Full 240 native controller checks per format.

See [native proof](../verification/test-wing-heart-v123.log). The original prototype is still unrecovered; only a partial independent recreation exists, and physical PlayStation hardware remains untested.
