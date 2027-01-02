# v0.242 — Escort corridor: worn blue stone material

C1400/1405 show dark rounded uneven slate with localized blue/green reflections. Replaced the regular blue stone block raster with a chipped asymmetric border, mottled diffuse centers and a restrained highlight; preserved the floor tile exactly. First brighter trial rejected for palette mismatch; final darker trial improved four of five approximate source-shot/native local RGB quartile comparisons (42→62, 143→73, 229→220, 69→24, 222→133), not a whole-game fidelity measure.

1,881 wall RGB555 words changed; 2,048 floor words exact. 344 matched views per format, 39 changed and 646,851 changed pixels, all inside the two independent actual marker footprints. All 793 camera states and 250 full control/bird records exact. Actual native GPU readback of 4,096 stone words plus 18,432 neighboring atlas words per format returned zero mismatches; hash 3f33bd9c. Endurance traces IDENTICAL to v0.241, 18,836 updates/14 accesses per format, 61,049 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 43,528 bytes (not runtime RAM). Physical hardware not tested.

Reproduce with `tools/test_escort_wall_material_v242.sh`. [Proof](../verification/test-wall-v242.log).
