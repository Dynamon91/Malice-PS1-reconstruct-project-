# v0.182 — Day meadow emerald illumination

The supplied C590/C592/C596 views and archived still show bright emerald grass with a softer shadow beside the large tree; the previous native meadow was dark green/teal. Independently calibrated green vertex modulation for the six early longitudinal rows retains the original texture, geometry, red/blue modulation and shading calculation. The blend tapers to the exact former values at z=1450. A first cached-light trial increased the native update rate and shifted unrelated animation frames, so it was rejected. The final implementation retains the previous shading evaluation and measured 120 updates/600 VBlanks.

Actual matched native neutral-colour probes reproduce every baseline camera image exactly. In both formats, 23 camera views show 19 green-only changes (435,852 pixels); the 380 real root-route records, 240 controls, all six bird records, and camera traces remain exact. Across 320 ordinary native screenshots, 54 day-only views change by 1,771,712 pixels, exclusively in the green channel; other 266 views are byte identical. Five selected local RGB percentile comparisons (different source/native viewpoints, not overall fidelity metrics) improve 192→32, 279→58, 162→62, 343→117 and 374→138.

An independent clean build yields byte-identical EXE/BIN/CUE (826 sectors); highest native allocation 0x801eef58 leaves geometric gap 69,784 bytes to the configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

Reproduce with `tools/test_day_meadow_v182.sh` and `tests/check_day_meadow_v182.py`. [Proof](../verification/test-day-meadow-v182.log).
