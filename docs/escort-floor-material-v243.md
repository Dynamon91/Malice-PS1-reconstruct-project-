# v0.243 — Escort corridor: irregular blue slate floor

C1400/1405 show dark rounded uneven blue slate floor. Authored asymmetric rounded seams, mottled cool-blue highlights and subdued worn pockets; preserves individual cell topology, collision and complete wall tile. Five of five approximate local crop quartile distance comparisons improved (332→283, 455.8→337.3, 131→99, 356.9→307.9, 445→355); not a whole-game fidelity metric or exact source-shot camera match.

1,722 floor RGB555 words changed; 2,048 wall words exact. 344 matched views per format, 39 changed and 314,546 changed pixels, all inside the two independent actual marker footprints. All 793 camera states and 250 full control/bird records exact. Actual native GPU readback of 4,096 stone words plus 18,432 neighboring atlas words per format returned zero mismatches; hash 09ea6423. Endurance traces IDENTICAL to v0.242, 18,836 updates/14 accesses per format, 61,049 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 43,672 bytes (not runtime RAM). Physical hardware not tested.

Reproduce with `tools/test_escort_floor_material_v243.sh`. [Proof](../verification/test-floor-v243.log).
