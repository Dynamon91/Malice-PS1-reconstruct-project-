# v0.172 — Rider lower-body proportions and local boot lighting

Source C204, C238 and C248 shows tall, broad angular red-brown boots, dark slender legs and a wider stance in several visible poses. The reconstructed pelvis and legs are narrowed and the stance offset increases from 20 to 30 world units. Each layered closed boot now contains 26 vertices, 48 triangles and 72 paired undirected edges. The sole plane, conservative down-pose bound and existing stride phase are preserved; this is a visual approximation, not a reconstruction of original rig or a full-body collision guarantee. Local dark forest and warm gold boot shading follow the observed lighting contrast, retaining the existing red-airborne and flash paths. Seven sampled red-airborne views exactly match the geometry-only stance variant.

Selected native red boot spans grow from 29×15 to 40×19 and 29×14 to 40×18 pixels. Local RGB percentile distances to selected source crops decrease from 542 to 148 (C204) and 348 to 249 (C248). Camera and pose differ, so these are local colour/shape indicators, not global accuracy measurements.

An initial eight-sided variant was rejected for slower late gameplay. The final native version preserves idle 200 updates per 600 VBlanks and improves the same 329 late-moving updates from 1,069 to 1,040 VBlanks, with zero dropped packets. Per format, 215 matched actual poses have 213 lower-body changes (223,602 pixels) confined to paired omission support. Normalized guest states, all 240 controls and six bird records are exact. Among 320 ordinary full-suite screenshots, 22 wing-only views change by 18,210 pixels, 298 remain byte-identical; EXE and CUE agree.

An independent clean build with different source timestamps and timezone yields byte-identical EXE/BIN/CUE, 800 matching sectors. Highest allocated native address 0x801e1e84 leaves a geometric gap of 123,244 bytes to the configured stack, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

Reproduce with `tools/test_wing_lower_v172.sh` and `tests/check_wing_lower_v172.py`. [Proof](../verification/test-wing-lower-v172.log).
