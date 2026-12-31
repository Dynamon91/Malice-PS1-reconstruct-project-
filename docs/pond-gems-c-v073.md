# Milestone v0.73 — late pond yellow crystals (C, 6/1/2)

Scope: the three simultaneously visible floating yellow faceted objects near
the blue cap and farther water in later PS1 evidence C445.5–450.5. Six
successive sampled C445.5–448 frames show three persistent large yellow
components. The recording subsequently shows fewer visible objects, but
camera motion/cuts and effects do not establish original pickup order,
exact world positions, collision or an ending. No additional unobserved
object or black-void mechanic is inferred.

## Independent local implementation

- Preserve all 17 previous local crystal sites and their exact pickup radius,
  head offset, height logic, counter, reset and spark behavior. Add three
  estimated water sites at (-5780,6100), (-6200,6350), (-6500,6650), within
  the provisional pond, without changing collision or wet-contact rules.
  These are not original recovered map coordinates.
- New objects have the previous six-sided rotating/bobbing faceted yellow
  profile. A single fixed-point phase rotation plus convex viewer-facing
  facet culling keeps the visible surfaces and avoids hidden polygons.
  The initial unrestricted candidate dropped pond updates 300→200 per 600
  VBlanks; the optimized renderer restores 300 with max polygons 922
  (previously 886), no overflow. The older 17 rendering paths are unchanged.
- The cap-top center exhibited underlying leaf bleed in a newly exercised
  aerial view. Trial global ordering changes interfered with the standing
  actor, so they were rejected. A local ordering correction only for the
  elevated spatially separated airborne view removes all 76 selected green
  bleed pixels in the matched pickup capture, with the old aerial actor
  foreground exact. This is a conservative visual correction, not an
  inferred prototype mechanic.

## Source and native visibility

| Source time | Three largest selected yellow component areas (native-size pixels) |
|---|---|
| 445.5 | 261, 208, 61 |
| 446.0 | 318, 234, 60 |
| 446.5 | 320, 234, 68 |
| 447.0 | 256, 164, 51 |
| 447.5 | 269, 116, 37 |
| 448.0 | 671, 246, 69 |

At the native cap start, three components (187, 133, 102 pixels) are fully
visible. These are local visibility checks, not exact shape or perspective
matches. Source screen order does not prove original identities or mechanics.

## Actual controller route and preservation

The normal D-pad sequence leaves the cap with a diagonal Cross jump and
uses the existing pickup rule:

| Event | Native root (x,y,z) | Pickup count | Mask |
|---|---|---:|---|
| Cap start | -5423,-108,5954 | 14 | 1ffe6 |
| Diagonal leap | -5566,-234,6097 | 14 | 1ffe6 |
| First, airborne | -5588,-168,6097 | 15 | 3ffe6 |
| Second, water | -6006,0,6361 | 16 | 7ffe6 |
| Third, water | -6303,0,6658 | 17 | fffe6 |
| Revisit | -6303,0,6658 | 17 | fffe6 |

The starting route has collected 14 of the earlier 17 programmed sites;
this dedicated test collects exactly three additional sites, not every
crystal of the unavailable original game. Revisit does not double count,
reset clears all local sites and water state. 10 new native captures are
pixel-identical between EXE and CUE. Existing 16 pond and 12 cap views retain
exact control state, 1,211 and 3,543 changed pixels respectively all within
the added yellow masks. Held-out short-jump view is entirely exact. All 80
pad rim, 40 shoreline and 16 cap rim/24 stem records remain exact.

All 164 earlier native views and 14 menu/return views per format are exact;
all 240 controller checks and older regressions pass. Pond 300/600, witch
300/600, daylight 150/600 and bird timing unchanged. All texture arrays and
other source files are byte-identical; only local cat scene and cap-order
code change. Clean independent native rebuild EXE/CUE exact, 777 BIN sectors
match outside timestamp/EDC/ECC metadata. Linker end grows 1,824 bytes,
nominal gap 205,328 bytes (~201 KiB) before stack/heap.

The recorded black interval after C450.5 does not establish a designed
mechanic or map transition; no invented ending. Native emulator verification
only; original ROM/source and physical PS1 test remain unavailable.
