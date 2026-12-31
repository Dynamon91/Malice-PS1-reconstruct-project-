# v0.105 — lunar local light field

Later PS1 reference C1504–1548/1584 shows warm reflected light on gold walls, irregular subdued mossy floor shadows, and a cool lower-lit side corridor. The independently generated static light field approximates those selected observations; original light maps, source materials and exposure are not known.

Separate native world-grid wall and floor colors are interpolated on the PS1 GPU using Gouraud textured triangles, with wall height attenuation. Nodes are sampled directly for static geometry; the moving Alice model continues to use bilinear light sampling. Existing geometry, collision, original materials, camera, inputs, actor model and game logic remain intact.

An earlier candidate slowed the side route from 150 to 120 updates per 600 VBlanks. The final bounded mesh lighting path restores the previous measured pace without dropping submissions.

## Actual verification

- 56 paired native views for each format, 3,747,864 changes restricted to light support. Two independently rendered neutral diagnostics use matched absolute camera update phases; all neutral images and HUD pixels are identical.
- The 768 orbit updates and three measured benchmarks (entry 120, room/side 150 updates per 600 VBlanks) are retained; zero rejected GPU submissions.
- Prior 4,864 stress records and 39 current human model poses per format remain exact. Phase/transition state and actor-free eclipse frames match.
- Selected local RGB quantile distance is 2,680 → 1,611: four of five crops improve; the right edge remains a local target (293 → 314). Not a global fidelity score.
- All 240 actual controller checks per format pass. Unrelated game images and clean native EXE/CUE rebuild are verified.

See [native proof](../verification/test-moon-lightfield-v105.log). Still a partial PS1 reconstruction; no original ROM or physical-console test.
