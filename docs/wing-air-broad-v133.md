# v0.133 — broader raised silhouettes

The raised red appendages now have a broader flared lower section and shorter angular tapered points, based on the visible silhouette in C242.25. Only six vertex targets of the existing raised-pose blend change; root attachments, red lighting, texture, UVs, topology, ground pose, controls and jump physics are preserved. Exact original scale, rig and identity remain unknown.

## Actual verification

67 early native views, five changed with 11,658 appendage-only pixels; 68 late views, seven changed with 15,061 appendage-only pixels. The neutral appendage-off diagnostic recompiles byte-identically. At the selected native apex the visible mask changes from 59×91 to 81×67 pixels, approaching the broader C242.25 visible-crop aspect (159×111) without an exact scale or viewpoint claim. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,920 bytes unchanged, zero rejects. Earlier idle 200/600 and 186 advances exact. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [native proof](../verification/test-wing-air-broad-v133.log). Independent partial recreation; physical PS1 hardware remains untested.
