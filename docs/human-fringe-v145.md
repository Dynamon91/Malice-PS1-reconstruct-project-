# v0.145 — separated red forehead locks

Normal Alice now has more individually tapered red-orange forehead locks and visible cream wedges with brows between the tips, based on C730 and user-supplied PS1 stills. Only 1,367 open-face and 1,370 blink RGB555 words change in rows 0–32; the independently authored opaque face palette, eye artwork below, other geometry, Bat materials, animation and controls remain unchanged. Exact original artwork remains unknown.

## Actual verification

For each format 1,308 paired route views were compared; 711 changed with 147,545 changed pixels on the shared face texture support studied using a common opaque neutral face. All gameplay, pose and packet records remain byte-identical, including 5,632 stress updates with zero rejects. All 44 witch and 409 riddle views are unchanged. Small face differences appear in 43 late wing views (120 pixels total) and 60 earlier wing views (218 pixels total); their state and timing remain exact. Across 332 matching controller-suite views, 213 changed with 20,811 pixels and 119 remain exact. All 240 control checks per format pass. Generator reproduces exact RGB555 words on replay; no recovered original art or global fidelity claim.

See [native proof](../verification/test-human-fringe-v145.log). Independent partial recreation; physical PS1 hardware remains untested.
