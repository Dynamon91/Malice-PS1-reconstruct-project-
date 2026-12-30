# v0.24 — meadow opponent and health, C 6/1/5

Primary later PS1 evidence C, 715–723.5 seconds (specific build number not
verified). Source timeline:
- 715–716.2: 4/5 displayed; a small orange/yellow-bodied biped with a pale
  central face/belly, blue lower details, red ring and large ivory/gold
  club-like object marked with dark cross-like patches.
- ~716.5–718: HUD 3/5; Alice flashes red / appears knocked down as opponent
  swings; opponent renders pale front and orange rear.
- 719–719.5: Alice and opponent close, visible weapon movement and detached
  pieces; 3/5 remains in frame.
- 720–720.5: HUD 2/5, separated orange/red/dark parts and club remain on
  ground. Alice resumes movement; red caps visible at ~722–723.5.
No source proves exact enemy name, original hitpoints, timing, input sequence,
attack radius, damage rules or whether the loss at 720s is due to the
fragment/contact effect. No claim of exact enemy identity/mechanics.

Independent local 3D reconstruction: optional meadow encounter at locally
estimated (1260,4290), close to the route from the second key toward cap
ascent. Palette, geometry, red side loop, blue feet, pale face and club
represent the visible characteristics, not recovered mesh. The enemy stays
near its local position; idle, wind-up and swing, recoil and fragment phases
are timed estimates. It removes one health point on a local successful
swing, with cooldown to prevent repeated per-frame decrement. Alice flashes
red briefly. Square checks front cone; Circle checks nearby radius, as in C's
existing Bat tutorial. Two successful hits defeat this local modeled creature
(provisional HP), followed by fragments fading; no invented enemy key/drop.
Original tutorial proxy remains separate. Movement remains free, health
persists through cap and tall-nest progression; no forced fight required.

New six-state native RGB555 heart/number atlas (960,0,64x192) independently
drawn, HUD 0 through 5/5, C only; C intro uses same HUD. No state loss added
to local void reset. Zero health halts local control until START resets;
this is a safety fallback, not an original Game Over/Continue implementation.
A/B/cat and title unchanged. No audio.

## Verification

101 normal controller checks per EXE and BIN/CUE, 8 added: windup; damage
5→4→3→2, immunity; sideways miss; proximity hit/recoil; forward hit and
fragments; no damage or duplicate keys after defeat. Seven-key route still
completes with reduced HP, reset restores foe and HP. Six atlas states
distinct and sampled rendered numerator glyphs 4/5, 3/5, 2/5 checked against
all six templates with raster-alignment tolerance. 600 VBlanks daylight,
200 updates, max 1115 visible polygons, zero packet overflow. Zero-health
fallback not traversed by current controller tests. Physical PS1 untested.
Static end 0x801658f0 (about 618 KiB before heap/stack, runtime peak unknown).
