# C 6/1/15 — illuminated chamber and dark continuation (v0.26)

Source C, whose exact PS1 build number is not verified. Inspected one-second
samples 1521–1540 along with the prior longer sequence. At 1522 the chamber
has yellow-green lighting, an overhead stone surface, a raised golden
wall ornament, and a small yellow object. At 1523–1526 an orange/pale
luminous moving object approaches Alice, a bright flare appears, and
the upper-left health readout changes from 5/5 to 4/5 between 1526 and
1527. At 1530–1534 an orange form is visible near a wall. Around
1536–1538 a small gold object and a yellow flare are visible, with health
still 4/5. At 1539–1540 a dark green passage shows a similar illuminated
wall ornament. Identity, original attack controls, AI, reward and
precise connections are not established. The sections are visually
consistent with the same area, but the camera obscures the layout.

## Native local study
- Added independent faceted yellow-green wall reliefs and a chamber
  ceiling, with an estimated dark corridor extension and green relief.
- An independently modeled red/gold/pale luminous hazard approaches
  locally on entering the chamber. Contact temporarily flashes Alice,
  reduces health by one, and emits twelve native spark triangles. It
  retracts and rests near the wall after contact or timeout. This is a
  deliberately provisional interpretation, not a confirmed enemy species,
  original AI or exact damage rule. No fictitious name or defeat reward.
- Gold object along the darker passage triggers a local visual flash
  on contact, no inferred score, key reward, or counter change. The
  object disappears in the native study; exact source semantics remain
  unclear.
- C-only health stays at 4/5 through the modeled passage. START restores
  the eclipse and reset state. The side passage is connected for testing,
  not asserted original topology; its far end is bounded pending
  further frame study. No sound or source footage is embedded.

## Verification

119 controller-driven checks per PS-X EXE and BIN/CUE, including five
additional checks for hazard approach/contact, one damage without repeat,
dark-passage access, gold-object flash and bounded green relief passage.
Prior eclipse, collision, jump, all seven keys, and return to other
areas are verified in PCSX-ReARMed with HLE BIOS. Separate build from
the package sources matches the executable byte for byte. Static end
0x801749a4; about 557 KiB of static headroom before heap and stack.
Physical hardware remains untested. Original music not included.
