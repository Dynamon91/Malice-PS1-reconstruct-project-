# v0.249 — Early escort forest: localized dark moss and green pool

C1314–1325 show a dark, almost-black forest floor below the bright turquoise root; C1329–1338 show a localized brighter green pool on the raised mossy ledge. Apply local shade only to the initial grass and ledge floor cells, preserving blue carved stone, later regions, all texture words and geometry. First darker trial was too quantized; final trial retains 8/16 green variation in the early scene. Four approximate local green palette quartile distances improve (134→16, 148→10, 142→12, 162→38); not a whole-game fidelity measure.

354 matched views per format, 46 changed and 749,497 changed pixels entirely inside two actual independent floor-light marker footprints. All 25 follower route/benchmark states exact except local visible polygon counts, and all 250 full control/bird records exact. Actor benchmark sustained 120 updates/600 VBlanks, max 1865 polygons exact. Endurance 18,836 updates/14 accesses per format, physical states and global peak exact; local area 13 peak polygon count 676→669; 61,059 requested VBlanks (+10, about 0.17 seconds); zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 41,976 bytes (not runtime RAM). Physical hardware not tested.

Reproduce with `tools/test_escort_early_light_v249.sh`. [Proof](../verification/test-light-v249.log).
