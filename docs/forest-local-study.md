# Reference A — local blue-forest ground, v0.03

Continuous camera shot candidate: 101.634867–118.952167 s. Analyzed 35 windows
at 2 samples/s. The specific local stone-path patch is visible around 108–111 s.
This is not a map of the entire forest. The adjacent path sections through the
trees and later clearing are not yet reconstructed.

## Ground-plane evidence (reproducible)
`tools/track_forest_floor.py` tracks *only* cobble-interior points in the
320×240 downscaled source, from sample windows 108.75–110.15 s. 10 surviving
bidirectionally checked tracks, 7 used for relative planarity fit and 3 excluded
for validation. Homography train residual RMS 0.45 px, reserved points RMS
2.26 px (2.11, 1.43, 2.98 px). It does not imply a globally planar image or
recover exact 3D camera intrinsics. No pod, tree, bat, character, shadow or
barrier was used as a planar point.

`tools/fit_forest_camera.py` assumes focal length 210 px, initial height 570
arbitrary units and pitch 32°, estimates the source camera origin/relative yaw
and pitch. Mapping a 14-point path outline into world coordinates produces
a local candidate patch. Optimizing the second camera using the seven training
anchors gives 1.53 px RMS on the three omitted anchors; the camera parameters
are approximate and scale is unconstrained. This is a relative fit *within*
the second observed view, not a fully independent recovered level or view.
Data: forest-floor-track.csv, forest-floor-homography.txt,
forest-camera-fit.json. Source sampling commands are recorded in
tools/track_forest_floor.py and below. Footprint sizes of trees, hanging pod
depth/height, barrier legs, and blades are estimated separately. They do
not share the floor homography. Native footage comparison is qualitative.

## Native implementation
* A bounded local 3D scene, 256×256 hand/procedurally generated 16-bit ground
  texture with irregular stone cells, cyan illumination and grass border.
* Separate textured polygon trunks, hanging decorated pod, red/white warning
  sign, small animated blue bat approximations, native heart HUD 5/5, shadow,
  and prototype-style warning dialog. The warning phrase is visible around
  114–116 s; trigger radius, collision, bat flight and texture art are estimates.
* Default scene forest. D-pad moves, X jump, L1/R1 camera, SELECT zoom, START
  reset, TRIANGLE toggles earlier calibration scene (retained for regression).
  Holding R2 in forest shows the secondary fixed fitted camera for comparisons.
* Near-plane clipping before GTE submission for solid and textured triangles
  (interpolated positions/UV), separate ground ordering, coarse visibility
  and trunk back-face prefilter, cached trunk geometry, distance tessellation.
  Full frustum clipping and camera collision still to refine.
* Original user video not in distributable artifact; no extracted audio or
  source video pixel textures. All art is newly generated to match observations.

## Verification
PCSX-ReARMed HLE EXE and BIN/CUE: boot, calibration movement, jump/landing,
camera turn, reset, collisions, zoom still pass. Normal input to x187 z226
and R2 gives the second comparison; approach trunk stops x374 z292; turn at
close range and 2146 clipping events accumulated, no primitive buffer
overflow. 600 emulated VBlanks at stable forest viewpoint => 200 game
updates (~20 fps in emulator), max 1003 primitives, zero buffer overflow.
Warning and collision tested at x1001 z1326. No physical PS1 verification.
Fidelity, terrain continuation, lighting, textures, animation timing, camera
and enemies all remain incomplete. The goal is to refine measured source
agreement before adding any undocumented design.

## Reproduce reference analysis (private video required)
`ffmpeg -ss 107.75 -i reference/video01/source.mp4 -t 2.45 -an -vf 'fps=10,scale=320:240' reference/video01/forest-track/%03d.png`
Then `python tools/track_forest_floor.py`, `python tools/fit_forest_camera.py`,
`python tools/make_forest_texture.py`. Python requirements: numpy, scipy, PIL.
Headers included in package; native compilation does not need source video.
