# v0.161 — grounded locomotion in four further regions

## Reproduced defect and correction

After the feline and sandy-area corrections, four further native regions still advanced Alice's running animation and step counter while holding direction against a solid limit. Grounded locomotion now follows actual accepted root displacement in 6/1/5, 6/1/9, 6/1/13 and 6/1/15. Intended facing, directional airborne poses and initial jump input are retained. The existing collision geometry, jump equations, position updates, character model, materials and camera are unchanged. This corrects a demonstrable defect of the reconstruction; the exact original gameplay code remains unknown.

## Actual verification

Real controller probes enter each area through its native selector, approach a blocked point and hold direction for another 35 collision updates. All four before/after pairs retain the same root positions and collision counts. The previous guest records 35 active gait samples and 35 extra steps while stationary; the corrected guest records 35 idle samples and zero extra steps. Facing, 12 actual retreat steps and release-to-idle remain exact.

Separate directional-jump probes at each point preserve 28 tagged simulation records per area, for 112 records total per format. Apex values remain -132 / -121 / -121 / -100; respectively 21 / 21 / 19 / 19 airborne samples retain active directional motion. The escort jump still lands on the raised ledge (x0,y-50,z1040). All 20 gait/retreat views and 24 jump views match between EXE and CUE; 12 held frames differ by 54,146 actor-local pixels and seven post-landing frames differ by 28,849 pixels. The sampled airborne images remain exact. Differences were visually inspected.

Both native formats pass all 240 controls with all PASS lines identical to v0.160. All 206 prior model, witch, day and collision views plus their tagged native states are exact; the five measured update rates remain unchanged. The 320 fresh full controller-suite images contain 24 inspected actor-local gait/phase changes (46,138 pixels) and 296 byte-identical images. Clean EXE/CUE identical; 838 disc sectors match outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f5220 leaves a 44,496-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [native proof](../verification/test-region-gait-v161.log), [controller probe](../tools/test_region_blocked_gait.sh), and [proof checker](../tests/check_region_blocked_gait.py).
