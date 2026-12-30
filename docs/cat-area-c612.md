# C — Subcontinent 6, Level 1, Area Code 2 (v0.06)

The selector was observed before loading area 2 (284.25–285.50 s sample
windows), followed by the striped-cat woodland. v0.06 reconstructs **only
the first visible local clearing**, not the whole level. This is the first
C tuple linked to a playable native patch. Other C area tuples stay guarded.

## Measurement and source references

C 291–327 s: 72 half-second sample windows document the opening clearing,
collectible effects, subsequent nest and approach to the tree dwelling.
The first stone patch is traced from C 293.2 s sample (320×240 normalized
active image). C 293.2→293.4 s is a short camera-motion interval; longer
tracks failed due to darkness, occlusion and rapid camera change, so we
did not force correspondence. 14 surviving floor-only tracks, 10 fit,
4 withheld. Planar homography fit RMS 1.25px, independent withheld anchors
RMS 3.08px. With assumed focal 210px, height 570 units and pitch 32°, a
separate pinhole camera fit gives 1.16px RMS over the four withheld anchors.
This does not validate absolute geometry/intrinsics or long-range map.
13-point contour back-projected to arbitrary world scale; five floating
yellow pickups and trunk bases separately estimated (not floor anchors).
Data: cat-floor-track.csv, cat-floor-homography.txt, cat-camera-fit.json.
Scripts track_cat_floor.py, fit_cat_camera.py, make_cat_textures.py. The
first source pose may be cropped at the bottom; no level dimensions inferred
outside the observed local patch.

Dark green floor with localized green illumination, copper/brown irregular
stones, yellow-olive grass fringes and tall very dark trunks; all atlas
textures independently generated, no source-frame pixel crops.
Cat-form shape is distinctive: a large red/black striped curled rear body,
cream underside, elongated narrow neck, compact angular head/ears,
eyes, tiny visible forepaws. C shows curled and extended poses and spark
trail, B 103–129s/246s and supplementary recovered cat/turret images
(2026 repost, unknown individual source build) reveal side/front details.
The native mesh, body textures and animation are prototypes, not recovered
original meshes. Cat's small forepaws are supported by the supplementary
still; exact pose changes remain uncertain.

## Native implementation / controls

From title X/Start: selector, Subcontinent 6, Level 1, Area Code 2, Return,
loads local C clearing. Other selectors retain unavailable guard.
D-pad moves, Cross jumps with a body flip, L1/R1 manual orbit, SELECT zoom,
R2 held secondary approximated camera for visual comparison (debug),
START resets local patch, SELECT+START returns title. These input bindings,
physics, automatic camera behavior, scale, collection radius and animation
timing are estimates because C does not record controller inputs.
Five observed initial crystals collectible individually, sparkle bursts,
trail, basic trunk collision, no invented visible gem-count HUD; heart
5/5 remains a visual study. No scripted teleport or memory write used
during test. Not yet nest cutscene, witch NPC/house, later terrain,
cat-specific physics/precise animations, lily-pad pond or story progression.

## Verification

PCSX-ReARMed HLE, both EXE and BIN/CUE: selector exact tuple loads native
C study; ordinary controller taps move, jump/flip/land; all 5 pickups
collected once (mask 0x1f, end x-528 z883), reset restores 5, close trunk
collision stops x-561 z850 and camera can turn. 600 emulated VBlanks at
collected stable viewpoint → 600 game ticks, max 362 primitives, 0 queue
overflow. This is not a full scene performance or physical-console test.
A and B regression suites still pass. Title return and A terrain texture
restore tested. No source footage/audio/BIOS included.

## Supplemental research after the first mesh pass

Eight additional pencil concept sheets from the public 2026 repost are
catalogued (some visible 1999 signatures/markings). Cat drawings clarify
that the enormous striped/curling volume is a tail on a compact kitten,
with pointed ears, expression and small paws. They are a design guide,
not proof of the precise C runtime mesh. Continue refining the articulated
tail and compact torso against the actual in-engine poses; these stills
are not embedded as textures.
