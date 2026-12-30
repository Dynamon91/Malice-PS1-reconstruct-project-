# C 6/1/1 — tethered forest run, first playable study (v0.29)

Primary later PS1 evidence C, original build number unverified. Separate
from the older A/B forest study and the other C selector areas.

## Observations
- 174–177: rear view of red wing-like appendages around the humanoid
  red-haired silhouette, dark green trees and a white/yellow luminous
  sphere beside a dark shape, connected by a slender yellow line.
  The identity of the leading object, the tether and red appendages is
  not confirmed. No new name assigned.
- 176–203: six successive tutorial pages. They describe steering Left
  and Right with the analogue stick to avoid beasties/trees, Cross to
  jump with a crouching delay, and double-tapping Cross to get upright
  after being knocked over; remaining down is more vulnerable.
- 204–206: tutorial ends and a run/jump pose is visible, with tether,
  sphere and dark shape ahead.
- 210–218: movement through dark woodland, cyan/green ground lighting,
  bright orb, red feedback; health is 5/5 before the observed damage and
  4/5 afterward. Exact obstacle identity and contact timing uncertain.
- 222–246: additional turns, objects, glowing shapes and signs.
  At 250 a bright red/orange interior is visible, then black. These are
  pending detailed study; no verified route to them yet.

## Native local reconstruction
A separate selectable scene 5 with six natively redrawn text pages and
visible advance cue. Input frozen until the final page is acknowledged.
Independent low-resolution dark green ground, bark and streaked red
surface textures. A low-poly humanoid rear-view rig has wide articulated
red appendages and an estimated yellow tether to a faceted white/gold
sphere and dark leading silhouette. Not a recovered original mesh or
asset; independently painted procedural material, no frame pixels.

Provisional forward movement, horizontal steering from D-pad or
DualShock left X, crouch-delay Cross jump, and three local obstacle
sites. Contact reduces one health and produces a knocked-over red
pose; two distinct Cross presses within a local 24-update window restore
upright pose. The effects demonstrate the observed tutorial semantics,
not original timing or confirmed collision coordinates. The original
scroll speed, analogue response, exact health rules and map are unknown.
START locally resets; SELECT+START returns to title. The 3300-unit
endpoint is a deliberately bounded development stop, not the original
stage end or a claimed connection. No later PS2/Xbox content or source
audio used.

## Verification
147 controller-driven checks each PS-X EXE and BIN/CUE, 13 incremental
checks for selector, tutorial lock and all six pages, automatic release,
crouch delay, leap, obstacle avoidance, steering, contact/health,
double-tap recovery, bounded endpoint, reset and A-mode return.
Actual glyph states on six tutorial screens and four health screenshots
were independently checked. The emulator test uses digital Left/Right;
DualShock left-X packet handling is implemented but not hardware- or
analogue-controller-tested. Timing is local, not original. Prior moon
and day health and lossless dialogue checks still pass. Independent
EXE rebuild matches byte-for-byte; static end 0x801969f4, approximately
421 KiB before heap/stack. PCSX-ReARMed HLE only, no physical PS1 test.
