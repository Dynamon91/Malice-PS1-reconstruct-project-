# v0.149 — brushed silver Bat collar relief

The Bat collar now has independently drawn broad brushed gray values, a recessed circular relief, an asymmetric engraved spiral and restrained edge highlights, guided by C730 and user-supplied PS1 stills. Only 4,067 of the 4,096 RGB555 metal words change; the face, blink and wood arrays, other material, geometry, animation, grip and controls remain unchanged. A selected user-11 crop luminance quantile 90% is approximately 157 versus native 217.7→160.3, a directional comparison across different viewpoints and lighting, not a global metric.

## Actual verification

For each format 1,308 paired route views were compared; 395 changed with 124,431 changed pixels, checked with a common opaque neutral metal diagnostic. All gameplay, pose and packet records remain byte-identical, including 5,632 stress updates with zero rejects. All 44 witch and 409 riddle views are unchanged. Across 332 matching controller-suite views, 163 changed with 21,983 pixels and 169 remain exact. All 240 control checks per format pass. Generator reproduces exact RGB555 words on replay; no recovered original art or global fidelity claim.

See [native proof](../verification/test-bat-metal-relief-v149.log). Independent partial recreation; physical PS1 hardware remains untested.
