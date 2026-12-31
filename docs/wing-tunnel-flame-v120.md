# v0.120 — late tunnel flame opening

The late tunnel opening now uses independently authored transparent native flame ribbons with irregular vertical red/orange edges, bright yellow cores and a curved upper opening, inferred from C249–251. The former unused lower-right 64 × 64 atlas tile is used without changing other atlas words. Ground-level flame light no longer incorrectly obscures boots; the effect tapers near the exit as a visual estimate from the observed cut, not an original trigger. Outdoor arches, camera and gameplay remain unchanged.

## Actual verification

- 68 fixed-phase late-route views, 28 visibly altered, 139,775 pixel changes solely in the tunnel flame support. Independent rider suppression measures 429 actual peripheral wing-tip occlusion pixels in two pass-through frames and 5,148 additional rider support pixels; no new visible central head, torso or boot occlusion. The same 329 gameplay updates now use 1,110 instead of 1,128 VBlanks, with unchanged peak packet usage 42,152 bytes and zero rejects; terminal Continue intact. All 67 preceding rider/UI captures remain exact.
- Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format. Full 240 native controller checks per format.

See [native proof](../verification/test-wing-tunnel-flame-v120.log). The original prototype is still unrecovered; only a partial independent recreation exists, and physical PlayStation hardware remains untested.
