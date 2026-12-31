# C 6/1/2 — Feline red torso material (v0.80)

## Evidence and bounds

C460.75, C462.00 and C461.00 show the narrow red body/bridge
between the brush and head, with small dark marks along the upper
surface and a narrow pale edge. Inverted poses expose a more visible
pale underside. The later PS1 evidence remains primary; exact
original mesh, UVs and lighting are unavailable.

## Implementation

- Independent 64×64 RGB555 body material, with a red-dominant bridge,
  three tapered dark dorsal bars and a narrower irregular pale
  ventral field. The initial candidate still showed more dark flank
  coverage than needed; the final candidate tapers those marks
  toward the flanks without erasing the three dorsal bands.
- Exactly 3,397 of 4,096 body words change. Every other atlas array,
  mesh, rig, UV coordinate, pose, input and gameplay source file
  remains byte-identical.
- The standalone generator reproduces the checked-in native body
  header; the full atlas generator calls the same body function while
  retaining the earlier RNG consumption for other materials.
- An independent actual GPU body-only marker replaces solely the
  body texture with opaque magenta; identical old/new geometry
  and UVs make the marker valid for both versions.

No captured pixels or later-console designs are used in native art.

### Reproduced transparency defect

The previous body atlas contains 66 zero-valued RGB555 words. These
are transparent when used as native PS1 texture pixels, producing
small holes in the dark markings. The re-authored material has no
zero-valued words. Actual paired controller captures isolate 48
background-green pixels across twelve pond views per format: the
independent all-transparent body diagnostic shows the same background
pixels at those exact positions, and the final opaque body material
covers them. No green pixels outside the body are affected, and
existing green eyes are unchanged.

## Verification

- Exact old/new authored RGB555 body SHA-256:
  753a2136a1e115067c4ef68c3137843f0f00f524dcaef2bea76447e43af0e610
  and 323d68968c49f63e3d723c4071b5c3afec63c6b3ada78ed2389c2bb6cc142a22.
  Independent generator exactly reproduces the complete native atlas;
  five dorsal control columns retain all three separate dark bands.
- 143 actual paired native controller poses per format: 8 orbit,
  52 camera/action, 46 rear/side pond poses, 10 crystal-route,
  5 shoreline crossing, 10 pad walk-off and 12 cap views.
  32,017 changed visible pixels are confined to the actual body-only
  GPU mask; 125 changed views, 18 pixel-exact. All state and packet
  counts remain exact. The 48 removed background-green pixels
  described above are the only green-mask changes; EXE and CUE match.
- Selected local C red-bridge crops C460.75/C462.00/C461.00 contain
  3,448 red and 129 pale pixels, ratio 96.39%. In two native side
  views, the selected red fraction moves 64.09% (257/401)
  to 97.81% (446/456), while dark pixels decrease 177→136.
  This is a local appearance ratio, not whole-game accuracy.
  Water-origin inverted body still visibly retains pale material:
  rear 472→382 and 187→148 pixels; side 322→220 and 90→29.
- Actual cat→day→cat replay restores pixel-identical before/after
  images and trace; normal forest replay exact. Menu route cat entry
  312 body-only changed pixels, other 41 non-cat day/menu views exact.
  All 240 control checks per format; witch 300/600 updates (max 1287),
  pond 300/600 (max 934), daylight 150/600 (max 1437), bird timing
  retained; zero overflow.
- Clean independent EXE and CUE byte-identical; 780 disc sectors
  match apart from timestamp/derived EDC/ECC data in sectors 16/22.
  Linker end 0x801cf524, nominal 199,388-byte gap to 2 MiB.
