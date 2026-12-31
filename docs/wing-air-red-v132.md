# v0.132 — airborne red light

An approximate saturated red light is applied to the already-authored raised appendages in the late outdoor passage, based on the red panels visible in C240 and C242.25. It blends with native jump height and preserves the exact existing RGB555 texture, geometry, UVs, ground pose, controls and jump physics. Source lighting intensity and its original spatial timing are unknown.

## Actual verification

All 67 early route views remain exact. Seven of the 68 late views change, with 7,661 altered pixels exclusively in the appendage mask; every visible appendage mask remains identical. The appendage-off diagnostic recompiles byte-identically. Selected source red-pixel RGB distances C240 147→126 and C242.25 375→128, local color comparisons only. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,920 bytes unchanged, zero rejects. Earlier idle 200/600 and 186 advances exact. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [native proof](../verification/test-wing-air-red-v132.log). Independent partial recreation; physical PS1 hardware remains untested.
