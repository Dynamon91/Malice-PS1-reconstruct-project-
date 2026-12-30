# C 6/1/5: tall nest creatures and three further keys (v0.21)

From reference C's 743–770 second segment, part of the continuous 715–
780 source study. Three creatures with tall bent yellow legs, red/orange
body with bright green spots, purple neck fringe and tail, broad
multi-colored head and beak above green wicker nests. The camera pans
upward around 746–756. Around 757–760, the player approaches and passes
through the nests; keys and gold spark effects appear. HUD 4 visible
around 758.5, 6 by 759.5. Intermediate exact collected count/order
cannot be established at all sampled frames; three further keys are
consistent with the change 3 -> 6. 762.5 onward Alice jumps onto the
lowered head forms. The filmed trigger is not proven. At 769–773 the
orange rimmed dark opening is approached and key count 7 is seen;
camera is obscured afterward and destination is unknown.

Native implementation: a connected narrow local ledge to the right of
the existing terrace, x1470..2610, z5430..5750, height -310. Connections
and coordinates are estimated (not a recovered map). Three nests
centered at x1630,1940,2250 and z5580; body, head, wicker materials
painted independently at 64x64 RGB555 each, no video pixels. Three
unique ground-level local keys (mask bits 16,32,64). Upon each pickup
the local model folds down over 60 game updates. This is explicitly an
inferred behavior linking the two observed poses, NOT proof of the
original animation trigger. Settled head heights -528,-464,-400;
player may land on the head after it is settled. Approximate segmented
limbs, tapered legs, broad rounded upper surface and articulated
vertical fold. Ordinary jump physics preserved. HUD can show 4–7;
ground-route 6 is observed, optional branch-combined 7 only a local
convenience; source's seventh key in the orange aperture not yet done.

Native controller verification from the previously implemented cold
main-shore route: 3 carried prior keys, then walk to each local nest,
count 4 -> 5 -> 6, lower mask 1 -> 3 -> 7, unique pickup and successful
jump to easternmost head y=-400. All previous route checks unchanged.
84 checks per format (EXE and CUE). No original PS1 ROM, scene geometry,
audio or source code recovered. No physical PS1 test.

The fog, curved cliff layout, actual animations, camera, next head-to-
head sequence, health, prior combat and the orange opening remain
pending. The separate PlayStation Museum story/quest clues are
recorded in docs/plot-ps1-source-notes.md; no invented link to this
particular nest sequence is asserted.
