# v0.134 — local rear hair and shoe light

The rear hair and shoes now share a localized warm red cast during the late raised pose, guided by C242.25. Existing skin, clothing, headband, geometry, textures, UVs and physics remain unchanged. The effect uses the current native jump height and an estimated late path region; original light timing is unknown.

## Actual verification

All 67 early route views are exact. Seven of the 68 late views change, with 4,403 changes solely within hair/shoe support; neutral head/shoe-off scenes are exact. Three diagnostic mask pixels coincide with background color, not a geometry change. Selected source red-pixel RGB distances head 416→80.75 and shoes 287→90, local color comparisons only. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,920 bytes unchanged, zero rejects. Earlier idle 200/600 and 186 advances exact. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [native proof](../verification/test-wing-rider-red-v134.log). Independent partial recreation; physical PS1 hardware remains untested.
