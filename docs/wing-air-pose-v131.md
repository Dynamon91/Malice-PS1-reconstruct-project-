# v0.131 — airborne appendage pose

The two red appendages now blend smoothly from the existing swept pose to a tall tapered raised pose using the current native jump height. The visible rising silhouettes in C238.75, C239.75–240 and C242.25 guide this independent animation; their exact original identity, rig and input remain unknown. Head, body, topology, materials, ground pose, jump physics and controls are unchanged.

## Actual verification

67 early native views, five changed with 18,365 appendage-only pixels; 68 late views, seven changed with 25,223 appendage-only pixels. Neutral appendage-off diagnostic scenes and actual gameplay states are exact. At the selected native apex, the visible appendage mask changes from 141×75 to 59×91 pixels, establishing the intended horizontal-to-raised silhouette, not exact source scale. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,920 bytes unchanged, zero rejects. Earlier idle 200/600 and 186 advances exact. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [native proof](../verification/test-wing-air-pose-v131.log). Independent partial recreation; physical PS1 hardware remains untested.
