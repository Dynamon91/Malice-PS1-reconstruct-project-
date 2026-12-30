# C 6/1/9 — warm inner corridor and red chamber (v0.33)

Separate recorded selector: C 1159.25–1160 seconds, subcontinent 6,
Level 1, area 9. C is the primary later PS1 recording; its exact build
number is not established. There is no demonstrated in-game connector
from area 7's violet platform to this interior.

| Source time (s) | Observed | Independent native study |
|---|---|---|
| 1165–1169 | Alice on dark maroon inner route, strongly lit yellow/ochre sides, concentric reddish circular pad, violet growth | Local corridor with sloping sides, distinct circular wood-ring material, low violet growth |
| 1173 | Angular bright yellow patch beside gold facets and gold flash | Scenic faceted yellow side opening, provisionally placed gold contacts and transient spark |
| 1177 | Dark branch-like interior, gold facets, purple forms and dark hanging silhouette | Native hanging shapes, independently modeled violet growths, local corridor |
| 1181–1185 | Red/pink glow, Alice airborne near purple shelf and gold shape; HUD changes from 5/5 to 4/5 | Red chamber lighting, raised jumpable shelf, independently estimated one-time contact trigger, red feedback; retains 4/5 |

Original geometry, exact placement, inputs, camera, contact/reward effects
and actual damage cause remain unknown. Four local gold objects are
provisional placements, and no score/currency is inferred. The normal Alice
rig is shown without Bat because the weapon is not established in this
opening. Source around 1189 and later shows further health changes and
movement; not implemented or assumed here. The local boundary is a
development limit, not a recovered original destination.

## Native memory preparation

Four preexisting RGB555 assets (late forest and dust, health HUD, key HUD)
are losslessly compressed with the existing staging buffer and unchanged
VRAM destinations. Isolated v0.32 proof: 42,176 net static bytes saved, each
decoded asset SHA-256 matches, 173 controller checks each format, 31 frame
comparisons each format (20 full frame identical, all wing captures and
health/key HUD regions identical). Remaining differences are small
animation-region changes, maximum 243 of 76,800 pixels. See the asset RLE
test and isolated verification logs. Combined v0.33 native build includes
the new interior textures and scene, so this is not a claim that the
combined binary is smaller by the entire isolated saving.
