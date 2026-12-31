# v0.118 — late forest tunnel material

The late forest tunnel now uses an independently authored opaque 64 × 64 RGB555 material with rough longitudinal red/amber ridges, deep contrast and a changing warm cast near the fire opening, based on C249–251. The sign and dust textures are exactly retained; tunnel geometry, camera and gameplay remain unchanged. Two initial trial variants were rejected for slower actual native updates. The final cached strip tint restores the exact former pace.

## Actual verification

- 68 fixed-phase late-route views, 29 visibly altered, 570,419 changed pixels constrained to tunnel surface support. Surface-off neutral renders and all actual gameplay states exact. The standalone controller route preserves 329 updates in exactly 1,133 VBlanks, peak packet usage 42,152 bytes with zero rejects and the terminal Continue menu. All 67 preceding wing rider/UI captures remain exact.
- Selected C250 foreground red median 79; a nearby native crop changes 180 to 106, a local approximate palette comparison only. Original exact geometry, UV and light phase remain unknown.
- Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format. Full 240 native controller checks per format.

See [native proof](../verification/test-wing-tunnel-material-v118.log). The original prototype is still unrecovered; only a partial independent recreation exists, and physical PlayStation hardware remains untested.
