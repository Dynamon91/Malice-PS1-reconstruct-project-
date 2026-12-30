# C 6/1/9 — later dark chamber and red concentric pad (v0.34)

Primary later PS1 recording C; build number unverified. These observations
are from the independently selected 6/1/9 area, not area 7's ending.

| Source time (s) | Observed | Independent native study |
|---|---|---|
| 1183–1185 | 4/5 HUD, Alice near/above violet ledge and gold forms | Prior milestone; the local route now continues beyond that ledge |
| 1186–1188 | Red character reaction and pale dust-like puff; HUD 3/5 | Local one-time contact after 4/5, pale expanding puff, red feedback; trigger and cause uncertain |
| 1191–1192 | 3/5 then 0/5 beside clustered violet forms | Provisional local contact reduces remaining three points, no repeat |
| 1194–1201 | Alice visible, walking/jumping/turning with 0/5 | Preserve normal movement, jumping and camera at zero; no invented death/ending |
| 1202–1204 | Bright green leaf-like shape close to Alice | Faceted green form with subtle motion; identity and behavior not asserted |
| 1205–1224 | Pink-red lit flank, dark patches, gold shapes and bright spark/pale puff; continued movement at zero | Broader local dark chamber, red and gold light pools, four more local gold placements, contact sparkle, no inferred score |
| 1225–1229 | Purple wedge-like form, copper-yellow sloping side, large red concentric pad and hanging dark shapes | Local jumpable violet shelf and second red wood-ring pad; collision and placement estimated |

The source contains visible control-like movement well after the 0/5
display; the build therefore leaves Alice controllable in this local
study. The prototype's original health/death system, exact input,
cause, object identities, layout and rewards remain unknown. The
local triggers are gated by the previous health state and are not
asserted to be the original rules. No automatic Game Over, no inferred
next level. The remaining film from 1230 onwards is pending.

Native implementation reuses the existing RGB555 atlas, Gouraud tinted
walls and floor, normal Alice rig, HUD and staging buffer. It adds
separate late contact state, puff geometry, zero-health movement
and jump traces, visual leaf and wedge, and the second large pad.
