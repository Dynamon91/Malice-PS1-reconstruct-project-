# v0.178 — Woodland trail material and localized light

The surviving PS1 footage C207.5–208.5 and C212 shows a warm ochre/brown rutted woodland strip surrounded by green floor. Two independently authored 128×64 opaque RGB555 indexed pages introduce a local warm trail with matching green entry and edge pixels, and a transition seam at most two five-bit channel levels. Native ground geometry and collision are unchanged; the reconstructed path location is approximate, not original map data. Local color distance indicators improve 181→161, 306→44 and 237→72 in three samples; these are not global fidelity scores.

Per format, 215 actual matched views contain 23 trail-only changes (200,155 pixels), confined to native omission support. All 80 tutorial and 68 late views remain exact. The 1,686 lateral-route updates, 240 controls and six bird records per format remain exact. Among 320 ordinary native screenshots six wing-only views change by 60,188 pixels; 314 are byte-identical. Idle pace remains 200 updates / 600 VBlanks; the 329 late-moving updates take 940 instead of 931 VBlanks (+0.15 s), with zero dropped packets.

Independent clean EXE/BIN/CUE are byte-identical (819 sectors); geometric linked gap 84,844 bytes, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

Reproduce with `tools/test_wing_trail_v178.sh` and `tests/check_wing_trail_v178.py`. [Proof](../verification/test-wing-trail-v178.log).
