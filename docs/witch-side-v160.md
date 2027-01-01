# v0.160 — witch-house side collision

## Reproduced defect and correction

A real native controller route completes the witch's repeat dialogue, then rounds the side of the house. The former doorway-only guard allowed the feline root to walk far enough inside the tapered side wall that the head disappeared into the facade.

Both rendering and collision now share the existing facade ring dimensions. A conservative envelope expands the lowest three tapered facade trapezoids by the established 112-unit feline root clearance, including a 115-unit horizontal offset on the sloped sides. The old central doorway guard and tree-root collision remain in place. The independent enumeration of 652,143 local integer root centers finds 417,474 within the unsafe low-facade clearance; 125,336 were accepted by the former local doorway guard, zero by the corrected guard. These are geometry checks for this reconstruction, not recovered original collision data. The render geometry, materials, other controls and camera are unchanged. The guard covers the feline root, not every possible pose of the extended brush.

## Actual verification

Both native formats complete the same real controller approach at x462,z6955. After 40 left-input updates, the old guest reaches x275 with 23 collision updates, while the corrected guest stops at x407 with 35. The cat's head remains visible outside the side wall. The held jump retains apex -132 and 30 blocked updates, and normal retreat moves 132 units in both revisions. The initial paired captures are byte-identical.

All 240 controller checks per format pass. All 186 prior model/witch/day captures, 10 sand collision captures and their tagged states are exact, and the earlier feline gait state is exact. All 320 fresh full controller-suite images are byte-identical. Clean EXE and CUE byte-identical; 838 disc sectors match outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f4f00 leaves a 45,296-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [native proof](../verification/test-witch-side-v160.log), [controller probe](../tools/test_witch_side_collision.sh), and [proof checker](../tests/check_witch_side_collision.py).
