# C 6/1/5: upper ledge, orange aperture and seventh key (v0.22)

Reference C's later continuous 762–780s sequence. At 762.5–769 Alice
uses the lowered broad head forms to reach a higher grass ledge. Around
769–771 an octagonal orange copper-like frame is embedded in the dark
blue cliff; a curved pipe is visible to the left. The black recess has
an orange-lit bottom and an upright rotating gold key. At 771.5–772.5
Alice jumps into the opening; yellow pickup effects appear and the
HUD reaches 7. After 773 the view becomes black or obstructed by the
cliff/pipe. There is NO confirmed further destination, completed
mission, or new stage loading in these frames.

Implemented as native geometry with estimated coordinates:
- Continue the existing three lowered head platforms from the
  easternmost to the middle and highest (first/western) head.
- Upper grass ledge x1450..1840, z5750..6050, support y=-600;
  jump from the high head y=-528. Block entry through cliff below.
- Embedded 8-sided orange metal rim, 64x64 independently painted RGB555
  copper/rivet texture, golden inner bevel, dark shallow alcove,
  orange floor and adjacent bent pipe. Continuous cliff backdrop.
  Local camera framing narrows near aperture.
- Local alcove extends to z6210, x constrained around center1630,
  with seventh key at z6120 and pickup when airborne nearby.
  Key bit128, unique count; optional combined local island + ground
  path can display 8, not the retail game's Logic Keys.
- **No invented next area or transition.** The player can enter the
  local recess and return; the far limit is a development boundary.
  Exact depth, input timing and pickup condition remain estimates.

Normal controller proof from main shore after reset: prior six keys
mask126, head landings east x2266 y=-400, middle x1925 y=-464, high
x1617 y=-528, upper ledge x1617 z5825 y=-600, jump to key x1617
z6166 y=-712 with count7 mask254; stop at z6210, no duplicate pickup
or automatic transition. Existing tests remain intact.
89 checks per format in PCSX-ReARMed HLE, no physical-console test.
Further linkage must be inferred conservatively from confirmed PS1
story/activity clues and visibly distinguished from original evidence.
