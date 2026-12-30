# C 6/1/2: spore demonstration and cat controls (v0.09)

Reference: supplied C 354–440.5s, 174 normalized frames at 2 fps, no audio
used. User's footage also supports later side route and quest response.
New models/textures and mechanics are independent estimates.

| C time | Visible evidence | Implementation |
|---|---|---|
| 354–357.5 | fixed house camera, witch gestures, pink particles | 240 VBlank first phase, animated arm and pink particles |
| 358–362.5 | cut to dark blue/purple growing mushroom caps; "Jump up onto these to reach those difficult to get to places..." | 300 VBlank camera move, four growing 3D caps, page 8 |
| 363–365.5 | returns to house, “Oh dear, where's my head? Some other things you should know...” | returns to exact player location and shows page 9 |
| 366–368.5 | “Use × to jump, ○ to startle any scary monsters,” | page 10; Circle now starts a provisional raised-tail pose |
| 369–371 | “and use □ to hit them back if they get fresh with you.” | page 11; Square starts a distinct provisional sweeping-tail pose |
| 371.5–383 | cat moves, rolls, approaches witch and turns left | ordinary input restored, no inferred exact animation timing |
| 393.5–397 | “You haven't got everything I need yet, dearie...” | page 12 on revisit after leaving NPC vicinity |

Cutaway uses 540 NTSC VBlank clock units (~9 seconds); the original
dialogue wait time depends on input. Page 8 is automatically displayed;
9–11 advance with Cross after reveal. No real original script recovered.
Player position and gem state preserved during sequence; return to control
after page 11. Circle and Square edge-triggered poses are approximations
of the documented commands; no monster AI or hit/health logic claimed.

Four cap sites are provisional local placement, not a recovered global
map: (-825,6070) height 80, (-1055,6135) height 155,
(-1240,6240) height 225, (-1220,5850) height 55. They grow during the
cutaway and are traversable afterward. Only downward crossings from above
land on platforms; walking out of support returns to ground. Top radii and
physics approximated. NPC revisit trigger inferred from visibility and
proximity; not a new quest completion mechanic. No item locations invented.
Pending: side path, two further crystals visible near 388–390.5, pond
and ingredients; finer cat/witch visuals and original platform locations.
