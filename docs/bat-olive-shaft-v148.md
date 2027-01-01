# v0.148 — muted olive Bat shaft

The Bat shaft now uses a more muted olive timber panel, with broader longitudinal ridges and darker grooves, guided by C730 and user-supplied PS1 stills. Only 512 RGB555 words in the dedicated 16×32 tile change; all other 3,584 clothing and boot words, the Bat collar and tip, geometry, animation, grip and controls remain unchanged. The source color varies with lighting: a selected user-11 crop red/green median ratio is 0.895 versus the native old 1.223 and new 1.011, a directional comparison across different viewpoints and lighting, not a global metric.

## Actual verification

For each format 1,308 paired route views were compared; 374 changed with 111,609 changed pixels, checked with a common opaque neutral shaft tile. All gameplay, pose and packet records remain byte-identical, including 5,632 stress updates with zero rejects. All 44 witch and 409 riddle views are unchanged. Across 332 matching controller-suite views, 162 change with 17,466 pixels and 170 remain exact. All 240 control checks per format pass. Generator reproduces exact RGB555 words on replay; no recovered original art or global fidelity claim.

See [native proof](../verification/test-bat-olive-shaft-v148.log). Independent partial recreation; physical PS1 hardware remains untested.
