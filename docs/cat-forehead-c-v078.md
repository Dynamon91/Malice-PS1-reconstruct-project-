# C 6/1/2 — Feline forehead markings (v0.78)

## Evidence and bounds

C460.75, C461.00 and C462.00 show narrow dark forehead/temple
markings on the red crown. The later PS1 evidence remains the primary
reference; exact build identity is unverified. Supplementary J32/J37
front and three-quarter views more clearly show three tapered dark
streaks between the ears above the green eyes. Original textures,
mesh and camera are unavailable.

## Implementation

- Independently redraw the three tapered forehead streaks instead of
  the former broad square brow spots, keeping the red bridge, eyes,
  cheek colors and nose. New marks are constrained to the red area
  in the upper 23 rows of the existing 64×64 native face atlas.
- The previous generator exactly reproduces the old atlas header;
  two independent candidate textures were examined in real native
  orbit views. Candidate B narrows and lengthens the middle stroke,
  while its neighbors taper toward the brow.
- Exactly 651 of 4096 RGB555 face words change (rows 0–22); all
  other atlas arrays and all geometry, UVs, colors of the irises,
  cameras, control and collision code remain exact.
- A single independent native diagnostic replaces only the face
  atlas with opaque magenta; because old/new geometry and UVs are
  identical, the actual GPU mask isolates both revisions.

No captured pixels or later-console designs are used in native art.

## Verification

- Exact old/new authored RGB555 face SHA-256:
  82e432c66a727855045afe251903873c33e4beed278c38708c20b70b9818e8d6
  and ff039f2e74adf427e454157563742ba9d96f88bfd687af05208fb05639ef5c9a.
  New generator deterministically reproduces the complete native atlas
  byte-for-byte; the 651 altered words lie exclusively in rows 0–22.
- 143 matched native controller poses per format: 8 orbit, 52 camera/action,
  46 rear/side pond poses, 10 crystal-route, 5 shoreline crossing, 10 pad
  walk-off and 12 cap views. 59 views change, 84 remain pixel-exact;
  all 2,046 changed visible pixels lie inside the actual independent
  face-only GPU mask. All green-pixel masks, state and packet counts
  remain exact in the compared views; EXE and CUE images match.
- Supplementary J37 fixed central forehead crop x308–315/y284–297:
  selected connected dark component 49 pixels, bounding box 6×14,
  height/width 2.333. Native fixed frontal crop x158–164/y132–140:
  old component 19 pixels, 5×5, ratio 1.000; candidate A 18 pixels,
  4×6, ratio 1.500; final 14 pixels, 3×7, ratio 2.333. This is one
  perspective-dependent local shape comparison, not a reconstruction
  accuracy score or a match to the unknown original camera.
- All 14 menu-route and other 28 non-cat day/forest views remain exact.
  All 240 control checks per format pass; witch 300/600 updates
  (max 1287 packets), pond 300/600 (max 934), daylight 150/600
  (max 1437), prior bird timing retained; zero overflow.
- Clean independent EXE and CUE byte-identical; 779 disc sectors match
  apart from timestamp/derived EDC/ECC data in sectors 16/22.
  Linker end 0x801cf2c4, nominal 199,996-byte gap to 2 MiB.
