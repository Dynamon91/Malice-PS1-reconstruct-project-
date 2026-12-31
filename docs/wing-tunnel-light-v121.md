# v0.121 — late tunnel illumination

The tunnel surfaces now use an independently authored darker entrance, red interior phase and asymmetric amber/gold cast near the fire opening, based on C249–251. The sign and dust texture words, tunnel geometry, flame, camera and gameplay are all unchanged. The source light phase is an approximation, not a recovered original animation.

## Actual verification

- 68 fixed-phase late-route views, 29 visibly altered, 411,831 pixel changes confined to tunnel surfaces. The same 329 gameplay updates remain exactly 1,110 VBlanks, peak packet usage 42,152 bytes with zero rejects. Five selected local RGB quantile comparisons improve in aggregate from 1,889 to 1,332; viewpoints differ, so this is not a global fidelity score. All 67 preceding rider/UI captures remain exact.
- Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format. Full 240 native controller checks per format.

See [native proof](../verification/test-wing-tunnel-light-v121.log). The original prototype is still unrecovered; only a partial independent recreation exists, and physical PlayStation hardware remains untested.
