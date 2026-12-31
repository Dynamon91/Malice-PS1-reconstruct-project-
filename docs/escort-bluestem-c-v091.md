# v0.91 — tapered blue stalk, C 6/1/13

## Observed and estimated
Later PS1 C1423–1426.50 shows a narrow angular blue stalk with a wide faceted teardrop base, bent upper silhouette and blue/cyan faces. Exact top, identity, behavior and hidden mesh are not established. Independent reconstruction of the visible local motif only.

## Native implementation
Seven six-sided rings, widened tapered base, crooked upper stem and darker indigo shading at the lower facets. Existing placement x205,z5900, base −290, visibility, all gameplay and collision remain unchanged.

## Actual verification
- 18 actual matched controller captures per format, including an independent side approach and eight orbit views; 17 changed, all 11,014 changed pixels confined to the actual stalk support. Off backgrounds and gameplay exact.
- In the selected close source crop C1426, lower/mid row-width p90 ratio is 2.56. In the native side-close view this ratio improves 1.23→2.42. Perspective and mask differ, not a whole-game fidelity metric.
- Actual 100/600 VBlank benchmark retained; maximum 1,646→1,640 polygons.
- Full 240 controls per format; 2,816 late camera stress updates, zero rejects and peak 100,724 of 114,688; all 352 sampled HUD masks exact.
- Additional 256 early-cluster stress updates with zero rejects and all 32 HUD masks exact. Independent rebuild and historic regressions.

See [verification](../verification/test-escort-bluestem-v091.log). Source footage and comparative imagery remain private. Emulator only; no original prototype ROM or physical-console test.
