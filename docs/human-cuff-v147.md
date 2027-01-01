# v0.147 — tapered pale forearm cuffs

Normal Alice now has a tapered ivory lower-forearm cuff continuous with the independently modeled pale hand, guided by C730 and user-supplied PS1 stills. The same six-sided primitive budget is redistributed from a capped bare forearm to two bands with overlapping adjacent arm and hand endpoints; wrist/grip, animation, other geometry, texture, collision and controls remain unchanged. Exact original glove material and hidden geometry remain unknown.

## Actual verification

For each format 1,308 paired route views were compared; 582 changed with 23,080 changed pixels. All gameplay and pose records match after removing only render-work counters, and all 5,632 stress updates have zero rejects. Peak escort packet use changes 101,232→101,272 bytes (capacity 114,688); other sampled peaks change slightly or remain exact. All 135 wing and 44 witch views and all 409 riddle views are unchanged; actual riddle pace remains 455 updates over 1,020 VBlanks. The eight absolute-frame human orbit views have independently verified forearm-local omission-diagnostic support. Across 332 matching actual controller-suite views, 184 changed with 4,994 pixels (maximum 111 per view), 148 remain exact. 240 controller checks per format pass. No recovered original geometry or global fidelity claim.

See [native proof](../verification/test-human-cuff-v147.log). Independent partial recreation; physical PS1 hardware remains untested.
