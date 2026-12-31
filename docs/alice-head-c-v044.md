# v0.44 — Normal-form Alice: cranial mesh, curved headband and textured hair

User feedback on v0.43 was that the models and textures still did not
resemble the preserved PS1 footage sufficiently. Visual fidelity is the
priority before further animation or new areas. C at 730, 1308, 1332 and
1348s and the supplied user-10/11 PS1 stills show a rounded head, curved
blue headband, swept red locks with broad tonal variation and highlights.
These records do not reveal the original mesh, UV layout or original
texture palette. The two stills have unverified precise build/selector.

A new independent cranial mesh uses eight rings of twelve vertices
(previously four rings of eight), closed crown, fuller cheek and tapered
jaw. The blue headband is a continuous strip of the head surface rather
than an intersecting flat ellipsoid. Each swept lock now has six rings of
eight vertices (previously six vertices), with mapped strand detail and
side-dependent shading. Two smaller textured temple locks blend the
forehead fringe into the back. A new opaque 64x64 RGB555 atlas has 45 native
colors and broad low-frequency streaks made from independent code, not
extracted image pixels. It occupies VRAM (960,448), separate from the
existing health atlas (960,0–191), A/B and other C textures.
The earlier overlapping band candidate showed visible interruptions;
the continuous integrated band was selected after native inspection.
Existing open/closed face textures, Bat materials, clothing, gameplay,
joint locations, physics, area transitions and earlier A/B mode are
unchanged.

## Verification
The rear scalp ROI contains 36 red-class native colors, versus three in
v0.43; the left lock ROI 68, versus 15. The integrated band has 223
classified frontal pixels with a 35-pixel uninterrupted row. Four new
head material/render checks pass along with all 19 previous model
checks, 239 controller-driven checks per EXE/CUE and all existing
scene, health, dialog and texture RLE checks. These measurements show
actual rendered detail, not numerical fidelity to the source. Same
PCSX-ReARMed commit e18c574 (HLE); clean exact EXE rebuild. No physical
console test or original prototype ROM.

The comparison still reveals differences in profile, lock shape and
pose, face curvature, clothing material, lighting and surroundings.
This is a substantial geometry/material candidate, not an accepted
final match. Continue iterative comparison, prioritizing the character
and environmental models/textures over animation.

Recovery verification: the supplied v0.43 archive was restored byte-for-byte
from its saved copy (SHA256 4f8a2b9da942d5a7348716d200ee0cc96c7a4cb518d1c33a08550b3cdabcf93b).
The SDK bootstrap checksum passed; the emulator used the same e18c574
commit. The HUD/caption reference atlases were restored from their exact
checked-in RGB555 RLE instead of relying on prior temporary PNGs. The
new tools/restore_test_atlases.py permits repeatable visual validation
from a clean source snapshot.
