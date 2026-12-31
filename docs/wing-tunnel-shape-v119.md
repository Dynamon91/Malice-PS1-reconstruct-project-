# v0.119 — late forest tunnel geometry

The late forest tunnel now has an irregular shared 12-vertex cross section, a lower visible roof and two floor columns using native FT4 polygons with near-plane clipped FT3 fallback. This reduces the previous discontinuities and pronounced affine zigzags without changing gameplay or collision. An initial candidate obscured the rider boots; redundant near-ground wall facets were removed and independent visibility tests now pass. The original source geometry remains unknown.

## Actual verification

- 68 fixed-phase late-route views, 29 visibly altered, 522,720 changes constrained to tunnel surfaces. All 435,140 formerly visible rider-support pixels remain visible in actual RGB; the 339 mask-only differences are identical rendered colors, not lost visibility. The same 329 gameplay updates now use 1,128 instead of 1,133 VBlanks, with unchanged peak packet usage 42,152 bytes and zero rejects; terminal Continue intact. All 67 preceding rider/UI captures remain exact.
- Local selected C250 foreground red gradient orientation ratio 0.96, previous native 0.666, revised 1.041; relative ridge direction is closer, but contrast remains too strong and viewpoint differs. Not a total fidelity metric.
- Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format. Full 240 native controller checks per format.

See [native proof](../verification/test-wing-tunnel-shape-v119.log). The original prototype is still unrecovered; only a partial independent recreation exists, and physical PlayStation hardware remains untested.
