# v0.128 — late exterior green light

The later outdoor forest floor now carries a rich localized green illumination pool based on C240–241, with a smooth fade before the tunnel. This changes only the native floor vertex lighting; the existing textures, meshes, actor and gameplay remain unchanged. The precise recorded spatial and timing correspondence remains an estimate.

## Actual verification

68 native late-route views, 45 changed, 1,164,561 changes confined exclusively to floor support, all 441,345 prior rider-support pixels retained. All 67 early views and states remain byte-identical. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,328→42,384 bytes, zero rejects. Selected source-local RGB distance C240 191→26 and C241 257→69, not global fidelity. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [native proof](../verification/test-wing-late-green-v128.log). Independent partial recreation; physical PS1 hardware remains untested.
