# v0.173 — Rider fitted vest, articulated arms and red gloves

Source C204 and C248 shows a fitted dark green cropped vest, a light exposed waist and two slender asymmetric arms with red gloves. The revised vest uses a closed 32-vertex, 60-triangle shell with 90 paired undirected edges. Each arm and glove is a continuous 26-vertex, 48-triangle loft with 72 paired undirected edges. The left hand remains at the reconstructed tether anchor (-44,-86,10). The right arm's restrained lower swing uses the existing stride phase. The red cast and flash paths remain intact, with local warm vest lighting in the gold-lit scene. The new waist join avoids the visible overlap with the dark trousers found in an exploratory variant. These are source-guided approximations, not recovered original geometry or animation.

Selected local green vest pixel count decreases from 175 to 62 and local source RGB distances improve from 1,032 to 255 (C204) and 774 to 390 (C248). Red glove pixels become visible in three native sampled views (0→52, 0→9 and 0→14). Different viewpoints and animation phase mean these are local colour/shape indicators rather than global fidelity measurements.

An initial separate-cylinder arm study slowed the 329 late-moving updates from 1,040 to 1,115 VBlanks. The final closed loft and cached projections reduce this to 967 VBlanks with zero dropped packets; idle 200 updates per 600 VBlanks remains exact. Per format, 215 matched actual poses have 213 upper-body changes (147,210 pixels) within paired omission support. Normalized guest states, all 240 controls and six bird records are exact. Among 320 ordinary full-suite screenshots, 22 wing-only views change by 10,964 pixels, 298 remain byte-identical; EXE and CUE agree.

An independent clean build with different source timestamps and timezone yields byte-identical EXE/BIN/CUE, 801 matching sectors. Highest allocated native address 0x801e27c4 leaves a geometric gap of 120,876 bytes to the configured stack, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

Reproduce with `tools/test_wing_upper_v173.sh` and `tests/check_wing_upper_v173.py`. [Proof](../verification/test-wing-upper-v173.log).
