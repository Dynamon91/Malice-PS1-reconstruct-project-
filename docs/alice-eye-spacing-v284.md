# v0.284 — Alice: eye placement and coherent three-stage eyelid alignment

Supplied PS1 C730.0 and C730.2 show closer eye placement relative to visible iris height than our v0.283 three-quarter views. We considered four actual native material variants: one and two texels inward, with and without moving the warm periocular shadow. The selected fourth variant moves the existing independently authored eye cores two atlas texels toward the nose in open, intermediate and fully closed states. The surrounding skin is filled locally using the existing gradient; green iris and dark closed-lash core words, count, exact color and height preserved. This avoids changing the face geometry, animation timing, or letting the eyes slide between positions as the blink progresses. A source comparison uses supplied footage crops at two roughly corresponding three-quarter views. Distance between selected green core centroids normalized by mean green core height is 1.017 and 1.209 in C730.0/730.2, vs 1.433/1.505 in v0.283 and 1.238/1.264 in the selected variant. Sum of two local absolute spacing differences: 0.713→0.277. The one-texel variants give 0.479. The relative eye width ratio is not exactly matched (first sample moves farther from observed ratio, second nearer). Camera yaw, tilt, source resolution and lighting differ, so this is not an exact source match or global fidelity percentage. No source pixels or original UVs are copied.

day_alice_face left 47 core texels translated exactly 2 toward nose; RGB555 values/height preserved
day_alice_face right 45 core texels translated exactly 2 toward nose; RGB555 values/height preserved
PASS day_alice_face 502 local words, exact independent marker support
day_alice_blink left 22 core texels translated exactly 2 toward nose; RGB555 values/height preserved
day_alice_blink right 22 core texels translated exactly 2 toward nose; RGB555 values/height preserved
PASS day_alice_blink 88 local words, exact independent marker support
day_alice_half_lid left 42 core texels translated exactly 2 toward nose; RGB555 values/height preserved
day_alice_half_lid right 37 core texels translated exactly 2 toward nose; RGB555 values/height preserved
PASS day_alice_half_lid 250 local words, exact independent marker support
PASS bat words exact; 502 open + 88 closed + 250 intermediate local RGB555 words modified; strip FNV-1a d90742e6
PASS full 252 actual native records equal
PASS full 322 views / format; 83 changed; 10011 pixels all within actual eye marker union; EXE / CUE exact
PASS phase 450 actual native records equal
PASS phase 448 views / format; 333 changed; 58411 pixels all within actual eye marker union; EXE / CUE exact
PASS 69 closed-phase views shifted consistently, frame timing identical
PASS exe: two actual 2048-word strip readbacks, both neighboring rectangles 6144 words exact, 4096 open and 4096 closed words exact per readback
PASS cue: two actual 2048-word strip readbacks, both neighboring rectangles 6144 words exact, 4096 open and 4096 closed words exact per readback
exe PASS actual endurance state exact; last record: PASS STRESS seed 123456789 14 area entries incl re-entry, 18836 actual updates, 61182 requested VBlanks, 18848 video frames, peakbytes 70712 maxpoly 1654 no GPU errors or watchdog timeout
cue PASS actual endurance state exact; last record: PASS STRESS seed 123456789 14 area entries incl re-entry, 18836 actual updates, 61182 requested VBlanks, 18848 video frames, peakbytes 70712 maxpoly 1654 no GPU errors or watchdog timeout

c730.0.png source spacing 1.017, green-width ratio 0.800
variant 0 native angle 17: spacing 1.433, width ratio 0.778, local absolute spacing difference 0.417
variant 1 native angle 17: spacing 1.366, width ratio 0.889, local absolute spacing difference 0.350
variant 2 native angle 17: spacing 1.238, width ratio 0.900, local absolute spacing difference 0.222
variant 3 native angle 17: spacing 1.366, width ratio 0.889, local absolute spacing difference 0.350
variant 4 native angle 17: spacing 1.238, width ratio 0.900, local absolute spacing difference 0.222
c730.2.png source spacing 1.209, green-width ratio 0.556
variant 0 native angle 18: spacing 1.505, width ratio 0.400, local absolute spacing difference 0.297
variant 1 native angle 18: spacing 1.338, width ratio 0.455, local absolute spacing difference 0.130
variant 2 native angle 18: spacing 1.264, width ratio 0.455, local absolute spacing difference 0.055
variant 3 native angle 18: spacing 1.338, width ratio 0.455, local absolute spacing difference 0.130
variant 4 native angle 18: spacing 1.264, width ratio 0.455, local absolute spacing difference 0.055
sum of two local absolute spacing differences 0.713,0.479,0.277,0.479,0.277
PASS selected variant improves both sampled spacing comparisons; source/camera angle differences remain.


Reproduce the selected RGB555 model from v0.283 using tools/make_eye_spacing_v284.py CHECKOUT 2; run tools/test_eye_spacing_v284.sh. Source sample check requires the separately supplied footage. Geometry, camera, collision, controls unchanged. No physical PS1 hardware tested.
