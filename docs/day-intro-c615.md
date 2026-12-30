# Later PS1 build, C 6/1/5: opening riddle cutscene (v0.19)

Reference C's confirmed selector-to-stage sequence 532.75–559 seconds.
At 541 the screen is black; 542–546.5 shows the skeletal speaker (dark
hat/blue detail, red ragged coat, green bones, pale skull with black
sockets) gesturing with a white crescent shape between two pale yellow
pyramids. The hut is red/orange, wide dark bent conical roof, striped
walls and glowing window/torch. ResetEra user still 3 corroborates
geometry/silhouette under different lighting, not camera projection.
Around 547–551 the second riddle appears, the camera pulls back, showing
a grassy island, smaller pyramids and a yellow bridge. 552–558 pans
past islands and yellow mound toward giant tree and red cap, with
flying red/yellow figure briefly visible. 559 returns to Alice and Bat
tutorial. At 653–655 the riddle is shown again after reload. No inferred
quest choice, answer, location connectivity or cutscene skip in source.

Native implementation: on selector 6/1/5 load 1,020 VBlank approximate
cinematic (17 seconds at nominal 60 Hz), two timed three-line RLE
caption pages, articulated arms and pale crescent, faceted green-boned
red-coated NPC, modelled hut and doorway, windows, torch, pyramids,
islands and bridge. Camera stays on NPC, pulls back, orbits, then
transitions to shore. Last transition is an approximation, not the
continuous recovered path. START resets to the existing tutorial
(local development behavior), SELECT+START returns to title. User input
locks during cinematic; normal tutorial and previous area route resume.
No original script/model, mesh accuracy, animation, texture fidelity
or gameplay exactness claimed. The original source includes no choice
during this excerpt, so no answer or Moonstone quest logic is invented.

Text observed:
- Riddle me this..? I smells a rat / I sniffs me a girl, /
  I sniffs me a cat?
- By my rattling beetle'd bones, / She will not have my magic /
  Moonstones

Native caption font approximated; previous 17 dialogue pages remain
lossless. No original audio in this build. All 10 supplied video files
have AAC stereo tracks (docs/audio-reference-inventory.csv), and C
542–559 contains a quiet non-silent signal (mean -51.7 dB, max -26.3 dB
in 16-bit FFmpeg volumedetect). Track presence/level do not establish
whether music, original sound effects, capture noise or commentary are
present. No extraction/remixing or music reproduction conducted.
Further source audio identification and exact cue mapping are needed;
unknown or missing music cannot be reconstructed as original.

Verification: ordinary controller on both EXE and BIN/CUE, 74 checks
per format including initial riddle captions, camera stages, movement
and attack lock, and transition into tutorial. Existing 71 route tests
continue to pass. No BIOS dump included or physical PS1 test.
