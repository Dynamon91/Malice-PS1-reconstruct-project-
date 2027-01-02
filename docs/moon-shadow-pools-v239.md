# v0.239 — Lunar corridor: recessed shadow and relief pools

Source C1508/1518 shows dark recessed green turns, C1544 a dim side passage and C1540 a focused green relief pool. Revised 191 floor and 187 wall light nodes in bounded regions; preserve golden room and the cooler right-side reflection. Three visual trials compared; six of seven local approximate RGB quartile distances improved (one worsened slightly), not a whole-game fidelity measure. Exact original light coordinates unknown.

All 385 native views per format: 63 changed, 847,764 changed pixels, every pixel within independent bright/dark diagnostic node marker coverage. All non-lunar full views exact. 768 orbit packets and physical route states/three benchmarks unchanged; zero drops, 250 full records exact. Endurance 18,836 actual updates/14 area entries each format, 61,049 VBlanks, physical state exact, no GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 837 sectors, linked gap 46,204 bytes (not runtime RAM). Physical hardware not tested.

Reproduce with `tools/test_moon_shadow_v239.sh`. [Proof](../verification/test-shadow-v239.log).
