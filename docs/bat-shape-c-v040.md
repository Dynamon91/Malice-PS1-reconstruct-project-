# v0.40 — C normal-form Bat: beveled head and engraved material

First fidelity pass after the initial playable motif studies of all seven
documented selector codes. C is the primary later PS1 recording; its exact
build number is unverified. No PS2/Xbox or earlier A/B weapon merged.

## Visual evidence
| C time (seconds) | Observation | Use |
|---|---|---|
| 715, 728, 730 | pale broad-sided head; dark circular side mark; brown grip | calibration |
| 1308, 1332, 1348 | squared chamfer-like outline, silver-blue face, dark recessed circle, yellow/olive end and dark spiral | calibration |
| 1363 | held-out rear three-quarter view: pale broad side and yellow/olive face separated by a dark edge | qualitative corroboration |

The v0.23/v0.39 model was too cylindrical and amber, with much of its rear head
bare wood. The footage is compressed and lighting varies. These are visible
design cues, not exact material values, measurements, recovered textures, or
an identification of original wood/metal composition.

## Native implementation
Five longitudinal cross sections, eight vertices per section; four broad
side faces plus four chamfer facets, separate shoulder/neck and brown grip.
Two independently drawn 64x64 RGB555 textures: stamped circular side relief
and olive-yellow spiral end. The face and blink textures are byte-identical
to v0.39. The previous VRAM pages and texture footprint are unchanged.
Existing hand-relative rotation, slash/quake, ride pose, controls, hit
logic, and A/B, cat, sand/fire no-Bat modes are unchanged.

## Verification
237 controller-driven checks passed for each EXE and BIN/CUE. Three orbit
captures and strike capture preserve control state; independent CUE
pixel checks confirm the intended material separation (not an original
image similarity score). In the same local rear ROI, the silver category
changed from 400 to 848 pixels, olive from 77 to 858, amber from 890 to zero.
Side ROI dark neutral category changed from 37 to 207, consistent with the
new circular relief. These numbers characterize rendered changes, not
percentage accuracy. See tests/check_bat_frames.py. The independent clean
build reproduced the executable exactly. All existing dialogue/asset
RLE and health/scene frame checks pass.

Exact contour, original surface artwork, material colors under original
lighting, original grip and unseen faces still require better evidence.
Hair, normal Alice body and animations require further dedicated passes.
No original ROM or physical-console test.
