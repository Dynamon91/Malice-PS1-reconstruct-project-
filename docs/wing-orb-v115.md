# v0.115 — Luminous round orb

The bright white/gold form from C174–218 now uses independent native camera-facing faceted geometry, an uneven amber rim, warm shading and a pale luminous core with a subtle pulse. Existing orb coordinates, distinct leading shape, tether anchor and local light center remain unchanged. The source object identity and original effect implementation are unknown.

## Actual verification

- 67 actual paired views, 88,759 changes confined to orb support; independently suppressed orb images are exact. A separate transition holdout preserves page-6 acceptance with stationary rider and first translated frame at z14, including previous camera values. This verifies existing reconstruction behavior, not original source timing.
- 200 updates per 600 VBlanks; 186 sampled moving updates, zero rejects.
- Earlier 5,632 stress updates and 39 human/44 witch poses remain exact per format. Full 240 native controller checks per format.

See [native proof](../verification/test-wing-orb-v115.log). This is a partial independent recreation; original prototype and physical PS1 hardware validation are still unavailable.
