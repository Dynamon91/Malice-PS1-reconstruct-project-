# v0.142 — wider normal Alice eyes

The normal Alice face now uses independently redrawn wider angular eye openings, cream sclera, broader green irises and pupils, with matching blink artwork based on C730 and user-supplied PS1 stills. Only 841 face and 423 blink RGB555 words change; the opaque texture, geometry, material of the Bat, clothing, controls and animation timing remain otherwise unchanged. The shared normal face is used in several recreated areas, so scope is verified across all native routes.

## Actual verification

For each format 1,308 actual route views are matched, 441 changed with 130,120 changes confined exclusively to visible face support, verified against a common opaque neutral face diagnostic. All 5,632 stress update records, 135 wing records, 39 human poses, 44 witch poses and 455 riddle states are exact; the 409 riddle views and all 68 late wing views remain byte-identical. Across 332 matching full-suite views, 83 change with 14,758 face-only pixels and 249 remain exact. The selected native front view has broader connected green iris components; no exact source scale or global fidelity claim. Full 240 controls per format, no packet rejects.

See [native proof](../verification/test-human-eyes-v142.log). Independent partial recreation; physical PS1 hardware remains untested.
