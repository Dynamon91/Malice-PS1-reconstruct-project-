# v0.155 — grounded blocked gait and footsteps

Grounded blocked input in the sandy area no longer advances Alice's walking animation or creates footprints while the root is stationary. Directional facing, actual movement, jump behavior, collision geometry and all assets remain unchanged. The step and footprint counters are advanced only by actual displacement when grounded; airborne animation is retained.

## Actual verification

Two actual native probes hold Alice against a solid late trunk (x=430,z=3460) and a raised rock (x=0,z=3890). Each original probe records 35 stationary collisions with 35 active gait samples and 5 phantom stamps; the corrected guest keeps the 35 collision updates, records 35 idle gait samples and 0 stamps, then retreats 210 units and generates 3 legitimate footprints. Both EXE and CUE produce matching target views and guest state. All 240 control checks pass per format. The 320 fresh controller-suite images have 8 sand-local gait/footprint changes (6,277 pixels) and 312 unchanged; 67 prior foe/leaf/cat-boundary views unchanged, earlier trunk collision positions and states exact (2 intended gait phase changes). Area7 81 paired views, 17 changed (11,802 actor/footprint-region pixels); 597 tagged records exact except 85 polygon/packet-byte work counters, benchmark counts identical and zero rejects. The visual comparisons were inspected, not a semantic whole-frame segmentation. Clean EXE/CUE identical; all 836 disc sectors match beyond generated timestamp/EDC/ECC fields. Native highest linked address 0x801f3d20, geometric gap 49,872 bytes, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, physical PS1 untested.

See [native proof](../verification/test-sand-gait-v155.log).
