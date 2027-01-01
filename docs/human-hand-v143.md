# v0.143 — pale angular hands

The independently modeled normal Alice hands now use ivory angular palms, shorter wrapped fingers on the Bat-grip side, and longer separated finger lobes and an opposing thumb on the free side, guided by C730 and user-supplied PS1 stills. Only the hand draw call changes; wrist/grip coordinates, animation, other assets, collision and controls remain unchanged. Exact original glove material and hidden geometry remain unknown.

## Actual verification

For each format 1,308 paired route views were compared; 634 changed, with 57,058 changed pixels. The common omitted-hand diagnostic is source-identical and the phase-labelled routes remain tightly localized. All actual gameplay/pose records match after removing only render-work counters, and all 5,632 stress updates have zero rejects. Peak escort packet usage changes 101,212→101,232 bytes (capacity 114,688); other sampled peaks decrease. All 135 wing and 44 witch views and all 409 riddle views are byte-identical; actual riddle pace is unchanged at 455 updates over 1,020 VBlanks. The omitted diagnostic alone changes one guest update there; its full-suite flying pose captures are not assumed phase-matched. The actual versions retain 332 matching full-suite views, 198 with 9,565 changed pixels (maximum 146 per view), 134 exact. 240 controller checks per format completed for both actual and omitted builds. Selected native front view shows 39 and 47 pale visible hand pixels; source direction, not scale or total fidelity.

See [native proof](../verification/test-human-hand-v143.log). Independent partial recreation; physical PS1 hardware remains untested.
