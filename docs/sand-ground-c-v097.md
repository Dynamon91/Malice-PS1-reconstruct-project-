# v0.97 — early sandy clearing: ochre ground and shadow fields

## Evidence and reconstruction
Later PS1 reference C835–842 shows warm ochre ground; C850 shows the broad rock shadow. These are local visual references, not recovered lighting maps or texture assets. The preceding rendition had repetitive square plaid and isolated moss patches. The independently authored early-floor tile has warmer ochre tones and varied fine detail. A static, smoothly interpolated native vertex-light field produces irregular larger shadows near the dark flank, rocks and roots. Alternating UV orientations reduce repetition. Other sandy-area atlas words, geometry, collision and walkable boundaries are unchanged.

## Native checks
- 23 paired controller-driven views per format; 275,854 pixel changes confined to the early-floor rendering support by old/new-off diagnostics. Five selected reference-local palette comparisons all improved; aggregate local color distance 1,632 → 784. This is not a global fidelity score.
- Area 7 normal/close camera orbit: 256 updates with zero rejected GPU submissions, 16 HUD masks retained, 120 game updates per 600 VBlanks unchanged.
- Earlier Area 13: 3,072 stress updates and 384 sampled HUD masks preserved exactly. Full suite: 240 controller checks per format.
- Independent generation and clean rebuild, historical regression checks, original other materials and unchanged gameplay verified.

The terrain shape, exact map, source lighting and hidden gameplay are still unknown. No original ROM or physical-console test. See [native proof](../verification/test-sand-ground-v097.log).
