# v0.47 — Normal-form Alice: swept hair volume and narrow bindings

Visual fidelity still precedes animation. C730, C1308, C1332 and C1348
and the supplied close PS1 stills user-10/11 show substantial angular
raised red locks, broad swept lower lobes and small golden root ties.
The exact original lock meshes and shading are unknown; the differing
poses and lighting preclude a literal matched silhouette score.

The previous hair cross sections rotated only in the XY plane,
although the centers also moved backwards in Z, leaving the lobes
too flat and elongated. Each lock now has seven eight-point rings
and an integer, normalized tangent frame including all three
coordinates. The crown is higher and the lower tip shorter, thicker
and slightly closer to the head; the broad swept profile is retained.
The existing strand atlas is unchanged and mapped along the rings.
The golden attachment is now a narrow encircling strip rather than a
small isolated ellipsoid. A preliminary long gold binding was
visually rejected, then narrowed to the final segment of the root.
The existing sway, head/face profile, face and hair textures,
clothing, Bat, gameplay, area transitions and earlier A/B mode
remain unchanged. No source pixels or original geometry copied.

## Verification
240 controller checks per EXE/CUE and all existing scene, health and
RLE tests. Four new lock checks plus all prior model checks, with only
the intentionally changed side silhouette height interval updated.
The rear red-class width changes 83 to 91 pixels, top from y56 to y47,
bottom from y115 to y113; front width 69 to 78, top y50 to y44. The
side height changes 67 to 74 in the base capture; all 29 idle side
samples satisfy the new taller (66–81 px) silhouette target without
increasing the old width limit. Frontal gold-class pixels rise 13 to
86 (left 36, right 50); three-quarter 9 to 79, after rejecting a 162-pixel
long binding. The same 55 side / 91 three-quarter and 81 frontal eye
coverage still passes, as do the prior Bat and face hashes. Native
metrics are not a source similarity percentage. Clean EXE rebuild
exact. Static end 0x801bf1b8 (approximately 259.6 KiB before heap/stack).
No authentic ROM or physical-console test.

The locks remain an approximation and source pose varies. Next visual
work includes the scene material/lighting and overall silhouette:
retain native PS1 limitations, not a modernization.
