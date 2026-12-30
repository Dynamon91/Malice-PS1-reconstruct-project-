# C 6/1/5: cliff caps and third observed key (v0.20)

Frame sampling from the user's later-build continuous recording C, 715–780s
at 2 frames/second (130 samples). The first meadow key route in v0.17 was
verified through 712s. The next excerpt shows:

- 715–723: shoreline, dark blue cliff and pale cyan undersides of red caps;
  an orange/yellow creature with a large object, a fight and HUD health
  changes. Exact input, damage and enemy AI remain unknown. Not implemented
  in this milestone; existing constant health HUD is still provisional.
- 723.5–726.5: Alice jumps around multiple red/magenta caps, visibly changes
  cap colour, ascends toward the raised grassy terrace.
- 727–728: key visible on terrace with a green/gold bowl on dark post and a
  small blue/purple shape; Alice moves near it.
- 728.5–729.5: yellow pickup sparks, then HUD 3. This is the third observed
  key on the separate ground route, after bone 1 and meadow 2. Not the
  uncollected eye key. Not the inferred floating-island pickup.
- 731–743: two further creatures, apparent health pickups/animated effects;
  745–769 tall legged forms and wicker nests, additional key pickups,
  followed by orange-rimmed dark entrance around 769–773 and a camera
  obstruction. Deferred. No guessed tunnel destination, health rule,
  creature identity or unseen map inserted here.

Implemented on native PS1 from estimated local coordinates:
- Low dark grassy continuation from z=4460 to 5320, x=710..1470.
- Three modelled red caps with 12-sided rounded textured top, cyan
  tapered underside, blue/purple rim. Center (1000,z), radius ~145;
  local collision heights (-60, -145, -235) and z=(4650,4890,5130).
  Magenta pulse on landing; color duration estimated, not game code.
- Layered dark-blue cliff material; lower and upper terrain in independent
  3D geometry. Upper terrace z=5320..5830 at y=-310. Reject entry through
  the cliff face when player's elevation is too low.
- Bowl, leaf tufts and small blue/purple cap purely visual; no inferred
  interactions. Key at x1000 z5490, bit 8. Normal grounded collection
  changes count 2 to 3, once. Local byte-compatible HUD has digit 4 for
  the optional combination of all implemented branches; this is a local
  reconstruction convenience, not proof of original key arrangement.

Verification in PCSX-ReARMed HLE, regular controller, no RAM writes:
existing route from fresh main-shore reset collects bone 1 and meadow 2,
then three distinct cap landings, terrace, third key; idle does not
duplicate pickup, START clears local state, returns to A/title correctly.
79 checks per EXE and BIN/CUE. Geometry, camera, textures, models and
movement are still approximations; no physical PS1 verification.
