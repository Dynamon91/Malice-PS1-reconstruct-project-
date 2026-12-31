# v0.124 — warning signs

The two existing warning signs are now independently modeled as irregular tilted lime/yellow planks, narrow leaning tan posts and uneven red bitmap lettering based on the visible C240 “Danger!” motif. The right 64 × 64 atlas tile changes while the tunnel/dust words, placements and all gameplay remain unchanged. Exact original sign layout and texture are unknown.

## Actual verification

- 68 fixed-phase late-route views, 35 visibly altered, 38,286 changes constrained to sign support. Of the 67 preceding views, 65 remain exact; two at sign approach have 891 sign-only changes. All 441,288 previously visible rider-support pixels remain visible. The same 329 gameplay updates remain exactly 1,110 VBlanks, peak packet usage 42,152→42,072 bytes with zero rejects. Earlier idle pace and 186 sampled advances remain exact.
- Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format. Full 240 native controller checks per format.

See [native proof](../verification/test-wing-sign-v124.log). The original prototype is still unrecovered; only a partial independent recreation exists, and physical PlayStation hardware remains untested.
