# v0.166 — Stone corridor camera clearance

The user-supplied original PS1 footage motivates retaining a readable player in confined stone corridors. This is a camera robustness improvement for the present reconstruction, not recovered original camera code. The corridor collision planes, geometry, controls and gameplay are unchanged. The requested camera orbit is constrained against the actual reconstructed wall planes, with clearance and raised, wider framing only when obstructed. Unblocked camera eyes are unchanged. A narrow-lens trial was rejected because it cropped Alice's head.

Both native formats pass all 240 controls, all bird timings and positions, and measured update rates. In 1,024 fixed-update orbit records per format, actual wall sight-line intersections fall from 550 to zero; clearance-envelope violations at radius 31 fall from 649 to zero (two rays graze corners at 31.89 units). 649 eye positions are adjusted, 375 remain exact. All 73 matched route poses and requested orbit states match, 42 paired views change, and no packets are dropped. Nine load/reload views and four actual 600-VBlank benchmark lines remain exact. The complete 320 ordinary controller-suite images remain byte-identical across versions and EXE/CUE. These measurements do not establish full-body visibility or arbitrary camera clearance in every configuration.

Clean EXE/CUE byte-identical; 842 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f7134 leaves a 36,540-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

Reproduce with `tools/test_moon_camera_wall.sh` and `tests/check_moon_camera_wall_v166.py`. [Proof](../verification/test-moon-camera-wall-v166.log).
