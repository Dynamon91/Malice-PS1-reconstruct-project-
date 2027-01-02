# v0.251 — Turquoise root: asymmetric silhouette and body clearance

C1313.5–1314.5 source frames show a narrow taper on the left and much heavier curved mass on the right, instead of the earlier symmetric arch. Rebuilt the seven-ring shape and corrected the visible collision problem using a conservative clearance map from triangulated geometry and the measured native Alice body envelope. Normal center traversal remains intact; near the low side branches, walking and jumping now respect overhead clearance. This is independently estimated geometry, not recovered collision data.

Actual body diagnostic: 286/675 affected sampled poses in v0.250, now zero; 804 further varied grid states with zero tested penetration, EXE and CUE. 354 matched frames per format, six changed (113,990 pixels), isolated to actual root markers; 25 normalized actor and 250 full control/bird states unchanged. Actual 18,836 updates/14 accesses per format, 61,118 VBlanks (+59); no GPU errors or watchdog timeout. Only two random area-13 exit poses change as intended. Clean EXE/BIN/CUE identical, 842 sectors, linked gap 36,792 bytes, not runtime free RAM. Physical hardware not tested.

Reproduce with `tools/test_escort_root_v251.sh`. [Proof](../verification/test-root-v251.log).
