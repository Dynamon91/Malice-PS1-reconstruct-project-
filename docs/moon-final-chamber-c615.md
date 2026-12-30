# C 6/1/15 — gold shapes, suspended magenta shape and observed terminal fade (v0.28)

The last supplied C excerpt of this area was inspected at one-second
intervals 1609–1631, half-second intervals across the interaction, and
0.2-second intervals around the ending. Source C is later PS1 evidence;
the original build number is not verified.

## Observations
- 1609–1610: Alice turns at a brightly lit stone recess, then moves
  into darker green masonry. No unique junction proves the connection
  to the preceding platform route.
- 1611–1613: several faceted gold shapes along the corridor; a bright
  yellow/red spark burst as Alice approaches. HUD remains 4/5.
- 1615–1619: larger chamber with twisted green pillars, dark mottled
  green/copper floor, several varied-size gold shapes and gold/red
  spark bursts. No explicit score or key number change is visible.
- 1622–1625: bright magenta/pink upper surface and yellow lower rim
  suspended by two slender pale strands. Alice approaches and moves/
  jumps beside it; the object remains visible, and the HUD is 4/5.
  Its purpose and identity are not confirmed.
- 1626–1629: bright gold elongated moving streak and an orange glowing
  faceted shape, flashes near Alice. HUD still 4/5.
- 1630.0–1630.6: orange/red faceted shape at Alice's feet, 4/5.
  At 1630.8 the visible numerator is 0; Alice is tinted red. 1631.2–1.6
  continue with 0/5 and bright/red feedback; at 1631.8 the image darkens,
  and 1632 is black. There is no verified Game Over menu, next location
  or exact cause/damage formula in the supplied clip.

## Native study and limits
The prior corridor now has a narrow lateral entry into an independently
modeled local chamber (x1100..1720, z1950..2560, y−55), two twisted
polygonal green columns, a mottled 64×64 RGB555 stone texture and tiled
walls. A provisional set of eight gold objects (three corridor, five
chamber) uses faceted meshes, rotations and a local once-only contact
flash/disappearance. Eight is the reconstruction's count, not the
confirmed original total; no new score, key reward or health increase
is inferred. The pink/yellow hanging object is visible and approachable
with the native jump; no unsupported collection or puzzle effect.

A native moving luminous streak and orange/gold faceted shape reproduce
the visible encounter motif. The observed 4/5 to 0/5 terminal reaction
is modeled provisionally as contact with the orange shape; exact
original damage trigger and enemy AI remain unknown. Player input is
frozen during the short red reaction and progressive black overlay,
followed by a black local endpoint. START is a development reset to
the eclipse, not an asserted original Game Over control. No new map
link, ending, dialogue, original audio or source frames are embedded.

## Verification
134 controller checks passed per PS-X EXE and BIN/CUE format, nine
new checks (three gold corridor contacts, chamber entry, central pillar
collision, approach and jump near the suspended shape, all eight local
gold shapes once only, moving luminous streak, 0/5 terminal contact,
fade/black). Six actual rendered HUD captures were classified by glyph
appearance (five at 4/5, one at 0/5); the fade screenshot darkens and
the endpoint is pixel-black. Previous moon health, daylight HUD and
lossless 17 dialogue pages pass. Independent EXE rebuild byte-identical.
Static end 0x8017d5c8, about 522 KiB before heap/stack. PCSX-ReARMed
HLE emulator validation, not physical PS1. The source clip is much
darker with organic wall textures; camera occlusion, shape fidelity,
exact topology and all original mechanics still need refinement.
