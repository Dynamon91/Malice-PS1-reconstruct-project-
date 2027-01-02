# v0.241 — Escort corridor: continuous wall-safe camera

Actual native testing revealed that camera rays crossed the reconstructed blue corridor walls and sometimes obscured Alice. Source C1400/1405 shows high, compact framing. Four independent camera trials: initial radial shortening caused unacceptable sudden 524.6-unit eye movement per update; final solution projects the requested orbit into the safe inner corridor and eases the lens, pitch and eye height based on the shortening. Retains input yaw, Alice and follower positions, geometry and normal path; original camera script unknown.

1,982 real sampled states per format (normal and closeup orbits, edge entry and retreat). Independent torso-to-eye sloped wall panel crossings 309→0; conservative horizontal wall footprint crossings 420→0; 12-unit expanded envelope crossings 440→0. Max consecutive eye movement during normal orbit 33.14→33.54 and closeup 16.28→20.00 units; 48 matched views, 29 edges changed. All 250 native route records and 320 whole-route captures exact. Endurance traces identical to v0.240, 18,836 updates/14 accesses per format, 61,049 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 43,944 bytes (not runtime RAM). Physical hardware not tested.

Reproduce with `tools/test_escort_camera_v241.sh`. [Proof](../verification/test-camera-v241.log).
