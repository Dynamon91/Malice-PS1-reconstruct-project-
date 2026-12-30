# C 6/1/5 — red cap, winged carrier and first floating island (v0.14)

## Observed in the later PS1 recording C
- ~600–601.5 s: Alice approaches red cap by bright water.
- ~602–604.5 s: invitation appears, "Hey, Alice! Jump up here to catch
  a ride..." as the camera looks toward flying figures.
- ~605–610.5 s: repeated high jumps above red cap; the cap briefly
  appears purple. Exact button input/automatic bounce not recoverable.
- ~611.5–622 s: Alice catches a red/yellow winged creature with extended
  neck, angular red body and jointed wings, and hangs underneath it.
  The carrier moves over bright water/blue void toward green islets.
- ~622–623.5 s: detachment, descent onto first grassy island, yellow
  collectible and spark effect. ~624–625.5 s: adjacent island has a
  golden key-shaped object. Later attempted jump and fall not treated
  as intended level logic.

## Native implementation (estimated)
The existing shore and red cap are retained. First cap landing opens
a fourth local dialogue page and locks input. Cross dismisses after
reveal; a second Cross from the cap applies a stronger jump, changes
the cap to purple, and catches the hovering carrier when within the
local contact region. Native 3D angular red/yellow creature with
articulated wings, slender neck and a hanging-player pose; adjusted
camera framing. The original attach condition and model rig are
unknown. Attached route uses six local waypoints and VBlank elapsed:
600 VBlanks approximate observed ten seconds, release at 540 and
landing by 600. Direction input is frozen for this provisional scripted
ride, not a claim about original controls. First island is native
walkable grass with point-tapered rock underside, center (1840,-230,1600)
and approximate radius 205; three nearby islands and key silhouette are
decorative only, no key collection invented. Fourth crystal bit on
arrival and yellow sparks. The first island landing is part of the
approximate ride script, not recovered original physics. Walking
off triggers the previous safety reset, not original death mechanics.

## Validation
Controller-only route: first three Bat tutorial pages, slash and quake
semantics, shore acquisition and cap landing, invitation lock, boosted
jump/catch, attached flight, release, first-islet touchdown/crystal,
fall/reset, full stage reset and return to existing A scene. No RAM
writes. Existing A/B, C 6/1/2, title V2, and C 6/1/5 base regression
suite retained. Physical PS1 hardware not tested; no original ROM,
audio or protected music reconstructed. Next: verify further islands
and key behavior, nest/cave route, hut cinematic, other documented areas.

Final test evidence: 57 checks per EXE and BIN/CUE (51 previous plus
6 new). Landing at x1840,z1600,y-230, ride elapsed 600 VBlanks, fourth
crystal mask bit 8. Cap stability 600 VBlanks, 200 native game updates,
1003 maximum polys, zero packet overflow. Separate clean build EXE
matches. ELF text 1,245,636 bytes, data 2,164, BSS 230,016,
_end 0x80178ccc, about 541 KiB static headroom; more content will
require memory management improvements.
