# v0.43 — Normal-form Alice: face and blink materials

Primary later PS1 evidence C at 730s shows Alice's broad green eyes, dark
upper lash, bright red fringe with relatively wide locks, and pale warm
cheeks. The user-supplied 512x384 stills user-10 and user-11 offer a clearer
frontal three-quarter and lateral facial view. They are alternate copies of
catalogued PS1 images, not newly identified frames; the exact build and
selector are unverified. User-11 is separate corroboration, not a basis for
merging area topology or gameplay from another build.

The former texture used narrow parallel orange pinstripes, larger dark
rectangular eye outlines and relatively muted green. This pass replaces
the two 64x64 RGB555 face/closed-eye maps with independently drawn artwork:
broader red swept fringe groups and highlights, pale warm skin, green
iris with a darker pupil and pale glint, softer small nose/mouth and
closed lids following the same eye footprint. No source pixels were copied.
The exact expression shapes, palette under original lighting and blink
timing still cannot be recovered. The blink remains the existing local
animation, not a claim about original timing.

## Verification
Four existing texture hashes are checked; the two Bat material hashes
remain exactly unchanged; the geometry, VRAM layout, face UVs, torso,
footwear, hair, gameplay and earlier A/B mode are unchanged. The two
expression maps differ in 777 RGB555 texels only within x9–53/y20–44.
Green-class texels in the open map: 193; closed map: zero. In a bounded
native facial region, green pixels rise from 62 in v0.42 to 85 in the
v0.43 open view; actual closed view has 2 residual pixels with nearby
background. 359 pixels change in the local expression ROI. These are
measurements of our rendition, not a similarity percentage to the source.

One added controller check samples a full local blink interval via normal
idle updates, captures both open and closed phases at fixed yaw, heading,
position and no overflow. Five new rendered/material checks and all
14 prior model checks pass. Both formats pass 239 controller checks
each; existing scene/health/RLE checks pass, clean EXE rebuild exact.
Static end 0x801b9d14 (approximately 280.7 KiB before heap/stack).
No physical PS1 test, no original ROM or face texture recovered.
