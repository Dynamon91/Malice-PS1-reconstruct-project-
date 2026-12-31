# v0.89 — luminous angular green form, C 6/1/13

## Observed and estimated
Later PS1 source C1445–1447.25 shows a broad tapered green leaf-like shield with bright central facets, three paired hooked lobes and gaps, asymmetric open upper frame, green forked fingers and blue/cyan braces. Original species, identity, hidden mesh, interaction and exact movement are not established. Independent local scene geometry, not recovered assets.

## Native implementation
Only the luminous form draw helper and its geometry change; root x160,z7350, base −290, existing culling, visibility, paths, collision and gameplay are exact. Broad taper, paired thick pointed lobes, real openings, upper diagonal geometry and braces; no new effect or interaction.

## Actual verification
- 16 matched controller views per format, 15 changed, 1 out of view byte-identical. All 43,439 changed pixels confined to actual form support; form-off backgrounds and gameplay exact.
- In the selected source green crop, the lower portion below normalized 45% height accounts for approximately 56–60% of support. Selected native local support below that boundary: approach-2 525/1,184→921/1,484; orbit-0 886/1,674→1,115/1,826; orbit-3 1,519/2,668→2,464/3,681. Masks and perspective differ, not global accuracy.
- Actual 100/600 VBlank benchmark retained; maximum 1,805→1,919 polygons.
- 240 controller checks per format, 2,816 camera stress updates, zero rejected GPU submissions, peak 98,948 of 114,688 bytes; all 352 sampled HUD masks exact.
- Independent rebuild and historical regressions.

See [verification](../verification/test-escort-luminous-v089.log). Source footage and comparative imagery remain private. Emulator only; no original prototype ROM or physical-console test.
