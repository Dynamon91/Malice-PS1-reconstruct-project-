# v0.240 — Escort follower: prevent visible wall penetration

Native gameplay revealed the pale winged follower could follow Alice through the solid blue corridor walls. Right-side player x=240 gave follower center x=315 with wing extent 91, beyond the wall at x=260. Keep center within ±162 in z4240–5150, including entry clearance; move inward at a bounded six units per update rather than teleporting. This is collision repair for the reconstructed scene, not recovered original quest AI.

1,189 actual sampled states per format over three interior edge approaches/orbits and a real edge entry, jump, settle and retreat. Conservative mesh envelope wall crossings 496→0, max extent 406→253; player root, heading, HP and frame exact. 24 matched orbit captures, all 16 side views changed, eight centered exact, EXE/CUE identical. All 250 native route records and 320 whole-route captures exact. Endurance traces identical to v0.239, 18,836 updates/14 accesses per format, 61,049 VBlanks, no GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 837 sectors, linked gap 46,076 bytes (not runtime RAM). Physical hardware not tested.

Reproduce with `tools/test_escort_npc_wall_v240.sh`. [Proof](../verification/test-npcwall-v240.log).
