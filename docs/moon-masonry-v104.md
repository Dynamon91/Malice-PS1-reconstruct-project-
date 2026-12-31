# v0.104 — lunar masonry and stone relief study

Later PS1 reference C1504–1526/1548/1584 shows broad uneven gold-green wall blocks, deep crooked seams, carved lower-band spiral and fan-like relief and irregular pale floor slabs. The game's original geometry, light maps, materials and precise viewpoint are unknown.

The native, independently generated RGB555 atlas uses four staggered rows of irregular broad stone blocks with bevels, mottled height variation, alternating distinct lower-band relief panels, and mirrored floor/slab UVs. Existing world geometry, collision, camera, inputs, actor model and game logic are retained. The celestial and cloud words remain exact. No source pixels or original game files are used in this new atlas.

A new optional controller-driven corridor route follows the real selector and eclipse, turns and approaches the room and side passage, checks wall collision and local health/objects, and tests three stationary normal/close camera orbits.

## Actual verification

- 56 paired native views for each format, 3,297,023 differences restricted to stone support; two independently rendered neutral material diagnostics and actual HUD opaque pixels are identical.
- The 768 orbit updates and three measured benchmarks (entry 120, room/side 150 updates per 600 VBlanks) are retained; no rejected GPU submissions.
- Prior 4,864 stress records and 39 current model poses per format remain exact. Lunar phase and transition state and actor-free frames match.
- Selected local RGB quantile distance is 2,981 → 2,680: four of five crops improve. The floor sample is slightly worse (1,396 → 1,411), retained as the next local lighting target. This is not a global fidelity score.
- All 240 actual controller checks per format pass. Unrelated game images are unchanged, and an independent PS1 clean rebuild is verified.

See [native proof](../verification/test-moon-masonry-v104.log). Partial reconstruction, no recovered original ROM or physical-console test.
