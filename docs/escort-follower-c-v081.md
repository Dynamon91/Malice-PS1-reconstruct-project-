# C 6/1/13 — pale follower model (v0.81)

## Evidence and bounds

C1339.50, C1347.25 and C1350.00 show a small purple central cup,
pale-blue rim, broad lilac-blue radial fans with irregular tips and
narrow pointed teal elements. Independent post-design observation
C1351.75 again shows three separated broad pale areas around the
purple core. The hidden fourth fan is a reconstruction inference,
not proof of the original mesh, creature identity or internal AI.

## Implementation

- Replace only the follower drawing function, with four radial
  eleven-point fringed fan edges (ten triangles per fan), pointed
  teal sepals, faceted purple cup, pale-blue rim and darker center.
- Existing root position, visibility, bob/flap timing, collision,
  escort path, HUD and distinct bright form unchanged.
- Actual independent old/new marker and actor-off binaries isolate
  the changed actor, not the environment. No source pixels used.

## Verification

- 24 matched real-controller request, accepted, follow and orbit
  views for each format, identical state trace and sampled packet
  counts. All 26,818 changed pixels fall within the union of actual
  actor-on/off support; actor-off backgrounds are pixel-identical.
- Local visible broad pale fan components change 2→3 (follow),
  1→3 (orbit 1) and 1→4 (orbit 2). The source crop shows three
  separated broad fans; this is a local visual comparison, not
  whole-game accuracy.
- Dedicated 600-VBlank benchmark: 120 updates both before and
  after, peak 1806→1844 polygons, no overflow.
- Full 240 controls per format retain earlier budgets, bright form
  contact, Bat reaction and health sequence. The independent clean
  native build is compared against the release build.

The later PS1 evidence remains primary, and the separately recorded
bright angular form remains a separate next task.
