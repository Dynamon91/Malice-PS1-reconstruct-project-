# Feline form — native head and facial material (v0.59)

## Evidence and scope

C, the later PS1 reference with unverified build number, remains the anchor
(375–381 and 460–470 seconds). J, the user-supplied edited PlayStation Museum
cat short, provides readable supplementary front and three-quarter views at
32–39 s. J's exact build and original camera parameters remain uncertain.
The frames are not distributed. No PS2/Xbox model or original texture is used.

Observed features: broad pale cheek crescents, prominent green eyes with dark
eyelid outlines, tapered red/orange crown and two pointed ears, and a small
projecting muzzle. The broad striped tail and narrow intervening body are
still the earlier approximation; their profile and stripe geometry need a
separate pass. The original mesh, UVs and animations remain unknown.

## Implementation

- Closed faceted head with three eight-point rings, local front UVs following
  the angular cheek surfaces, a separately modeled small muzzle and nose,
  and two tapered ears with dark inset planes.
- Authored 64×64 RGB555 facial material: brighter green irises, dark pupils,
  pale cheeks wrapping toward the profile and a narrowed forehead stripe.
  No captured frame pixels are used. The existing VRAM allocation is unchanged.
- Corrected face winding during native visual validation so the curved front
  is visible from frontal and three-quarter views, rather than back faces.
- Body and tail vertices, material and motion, collision, support, controls,
  environment and camera algorithms unchanged. The generator updates only
  the face texture; the other 23 arrays are identical.

## Validation

Eight controller-driven native camera angles in each of EXE and BIN/CUE,
compared with v0.58. Identical player roots, headings, yaw and simulation
ticks; new EXE and CUE produce pixel-identical captures.

The head-only difference covers 5,854 pixels across the eight captures.
Outside the conservative head regions every pixel is unchanged. For three
front-facing angles the green-color mask counts change 0→27, 0→42, 2→19,
and pale-color mask counts 89→150, 154→197, 113→215. These are native
visibility checks, not a percent similarity to footage; the original camera
and geometry are unknown. Packet count changes by at most 20 per capture.
The front camera can crop the muzzle at the screen boundary; this remains a
known limitation of the earlier camera framing.

Run `bash tools/test_cat_model.sh` and
`python tests/check_cat_model_frames.py <v0.58 capture directory>` with
the preserved baseline. All raw reference footage stays private.
