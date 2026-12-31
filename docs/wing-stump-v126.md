# v0.126 — outdoor stumps

The two existing outdoor stumps are refined from C242 with independently authored irregular three-ring bark meshes, muted olive cut surfaces, reddish bark fissures and asymmetric dark-to-warm shading. The new packed 64 × 64 RGB555 tile contains both bark and cut surface. Existing centers and collision radii, controls and route are unchanged; exact original dimensions, shading and hidden geometry are unknown.

## Actual verification

68 native late-route views, 41 changed, 80,968 pixels confined to stump support; 64 of 67 earlier views exact, with 660 changes confined to the three approach views. Rider support changes from 441,381 to 441,345 pixels: 44 mask losses (43 exact rendered color and one visibly changed stump-overlap pixel), eight additions. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,360→42,328 bytes, zero rejects. Selected source-local RGB distances warm bark 277→133, cut top 1004→89 (not global fidelity). Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format. Static _end changes from 0x801efe90 to 0x801f2010; approximately 57 KiB remains to the end of physical RAM, including stack/heap.

See [native proof](../verification/test-wing-stump-v126.log). Independent partial recreation; physical PS1 hardware remains untested.
