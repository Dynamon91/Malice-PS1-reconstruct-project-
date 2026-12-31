# v0.108 — riddle hut architecture

Later PS1 reference C542–548 shows a dark broad eave, mottled horizontal warm shingle roof, bent chimney, weathered slate/teal left panels, warm orange right panels and dark arched entry. The independently authored low-poly geometry and four native 64 × 64 indexed RGB555 tiles refine those local features without importing source pixels. The tiles occupy previously free VRAM; the original architecture, topology and material remain unknown. The existing timed sequence, speaker and captions remain intact. Small scheduling corrections preserve the previous native cue pace.

## Actual verification

- 455 native timed intro updates, 1,020 VBlanks and zero GPU rejects.
- 409 same-tick native matched views; 2,490,841 pixel changes confined to hut support per format. Hut-off diagnostic images, captions, actor and gameplay states are exact.
- 5,632 earlier stress updates, 39 human and 44 witch poses remain exact per format.
- Full 240 controller checks per format and clean native EXE/CUE rebuild comparison.

See [native proof](../verification/test-riddle-hut-v108.log). This is a partial independent recreation; original prototype and physical PS1 hardware validation are still unavailable.
