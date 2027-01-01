# v0.139 — red robe and ragged hem

The skeletal riddle speaker now has a broader, independently modeled red robe with distinct vertical shaded panels and irregular dark hanging cloth strips, guided by C542–546. Only the coat mesh and colors change; skull, hat, collar, limbs, dialogue, animation timing and controls remain unchanged. Exact original material and proportions remain unknown.

## Actual verification

All 409 matched actual panorama views change, with 287,501 changes restricted to coat support; neutral coat-off diagnostics recompile byte-identically and all 455 actual states are exact. 455 updates over 1,020 VBlanks, peak 53,052 bytes, zero rejects and existing tutorial entry exact. Selected native robe mask width 39→45 pixels, dark hem pixel cue 195→432, directional visual cues, not exact source scale. All 135 wing early/late route views and states, 5,632 earlier stress updates and 39 human/44 witch poses remain exact per format; 240 controller checks per format.

See [native proof](../verification/test-riddle-coat-v139.log). Independent partial recreation; physical PS1 hardware remains untested.
