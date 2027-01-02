# v0.282 — Skull bank: continuous camera correction without traversing the mesh

The supplied C696–706 sequence identifies the skull, key socket, bone ledge and bank, but does not establish an original free-orbit camera solver. We corrected a demonstrable error in this independent reconstruction instead of inferring the unrecovered original camera. The actual native v0.281 camera could move behind or through the closed stone structure, obscuring Alice. A host intersection check reconstructs the existing 354 rendered skull triangles (front, outer side/rear and cavity surfaces) and tests the actual finite eye-to-torso segment from the native emulator trace. The native baseline has 286 intersections in 768 front/bank/eye orbit updates and 63 more in 512 side/rear updates. The first clamp removed intersections but produced jumps up to 586 units; a second continuous frontal clamp removed those jumps but the side clamp still produced jumps and affected five ordinary meadow views. The third candidate uses continuous front, side and rear envelopes with a distant corner blend; the requested controller yaw, ordinary route, character, key pickup, combat and skull geometry are unchanged.

FORMAT exe front, bank, eye
Actual reconstructed mesh triangles 354
base mesh segment hits 286 {('bone', 0): 35, ('bone', 1): 35, ('bank', 0): 51, ('bank', 1): 51, ('eye', 0): 57, ('eye', 1): 57} eye broad 32 {('bone', 0): 7, ('bone', 1): 7, ('bank', 0): 6, ('bank', 1): 6, ('eye', 0): 3, ('eye', 1): 3} max step {('bone', 0): 41, ('bone', 1): 41, ('bank', 0): 33, ('bank', 1): 33, ('eye', 0): 33, ('eye', 1): 33} steps >150 {} blocked {('bone', 0): 0, ('bone', 1): 0, ('bank', 0): 0, ('bank', 1): 0, ('eye', 0): 0, ('eye', 1): 0}
candidate mesh segment hits 0 {} eye broad 0 {} max step {('bone', 0): 41, ('bone', 1): 41, ('bank', 0): 33, ('bank', 1): 33, ('eye', 0): 33, ('eye', 1): 33} steps >150 {} blocked {('bone', 0): 51, ('bone', 1): 51, ('bank', 0): 69, ('bank', 1): 69, ('eye', 0): 75, ('eye', 1): 75}
PASS 768 exact player positions/yaw/health/keys; all mesh sight line crossings eliminated; max eye step <=45.
FORMAT exe side, rear
Actual reconstructed mesh triangles 354
base mesh segment hits 63 {('side', 0): 14, ('side', 1): 13, ('rear', 0): 21, ('rear', 1): 15} eye broad 78 {('side', 0): 20, ('side', 1): 19, ('rear', 0): 20, ('rear', 1): 19} max step {('side', 0): 27, ('side', 1): 19, ('rear', 0): 27, ('rear', 1): 19} steps >150 {} blocked {('side', 0): 0, ('side', 1): 0, ('rear', 0): 0, ('rear', 1): 0}
candidate mesh segment hits 0 {} eye broad 0 {} max step {('side', 0): 27, ('side', 1): 19, ('rear', 0): 27, ('rear', 1): 19} steps >150 {} blocked {('side', 0): 53, ('side', 1): 49, ('rear', 0): 53, ('rear', 1): 49}
PASS 512 exact player positions/yaw/health/keys; all mesh sight line crossings eliminated; max eye step <=45.
322 full-route views; 0 changed: []
PASS all unrelated and ordinary route frames byte-exact.
PASS 242 native full-route controls; 322 byte-exact ordinary views; 120 actual orbit views.
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK bone 0 57012 130
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK bone 1 55848 130
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK bank 0 56724 130
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK bank 1 56724 130
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK eye 0 56812 130
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK eye 1 56872 130
malice-ps1-v282-skull-camera3/build/skullside-v282-exe/trace.log:SKULLPEAK side 0 59176 130
malice-ps1-v282-skull-camera3/build/skullside-v282-exe/trace.log:SKULLPEAK side 1 54316 130
malice-ps1-v282-skull-camera3/build/skullside-v282-exe/trace.log:SKULLPEAK rear 0 72520 130
malice-ps1-v282-skull-camera3/build/skullside-v282-exe/trace.log:SKULLPEAK rear 1 63680 130
PASS STRESS seed 123456789 14 area entries incl re-entry, 18836 actual updates, 61182 requested VBlanks, 18848 video frames, peakbytes 70712 maxpoly 1654 no GPU errors or watchdog timeout
FORMAT cue front, bank, eye
Actual reconstructed mesh triangles 354
base mesh segment hits 286 {('bone', 0): 35, ('bone', 1): 35, ('bank', 0): 51, ('bank', 1): 51, ('eye', 0): 57, ('eye', 1): 57} eye broad 32 {('bone', 0): 7, ('bone', 1): 7, ('bank', 0): 6, ('bank', 1): 6, ('eye', 0): 3, ('eye', 1): 3} max step {('bone', 0): 41, ('bone', 1): 41, ('bank', 0): 33, ('bank', 1): 33, ('eye', 0): 33, ('eye', 1): 33} steps >150 {} blocked {('bone', 0): 0, ('bone', 1): 0, ('bank', 0): 0, ('bank', 1): 0, ('eye', 0): 0, ('eye', 1): 0}
candidate mesh segment hits 0 {} eye broad 0 {} max step {('bone', 0): 41, ('bone', 1): 41, ('bank', 0): 33, ('bank', 1): 33, ('eye', 0): 33, ('eye', 1): 33} steps >150 {} blocked {('bone', 0): 51, ('bone', 1): 51, ('bank', 0): 69, ('bank', 1): 69, ('eye', 0): 75, ('eye', 1): 75}
PASS 768 exact player positions/yaw/health/keys; all mesh sight line crossings eliminated; max eye step <=45.
FORMAT cue side, rear
Actual reconstructed mesh triangles 354
base mesh segment hits 63 {('side', 0): 14, ('side', 1): 13, ('rear', 0): 21, ('rear', 1): 15} eye broad 78 {('side', 0): 20, ('side', 1): 19, ('rear', 0): 20, ('rear', 1): 19} max step {('side', 0): 27, ('side', 1): 19, ('rear', 0): 27, ('rear', 1): 19} steps >150 {} blocked {('side', 0): 0, ('side', 1): 0, ('rear', 0): 0, ('rear', 1): 0}
candidate mesh segment hits 0 {} eye broad 0 {} max step {('side', 0): 27, ('side', 1): 19, ('rear', 0): 27, ('rear', 1): 19} steps >150 {} blocked {('side', 0): 53, ('side', 1): 49, ('rear', 0): 53, ('rear', 1): 49}
PASS 512 exact player positions/yaw/health/keys; all mesh sight line crossings eliminated; max eye step <=45.
322 full-route views; 0 changed: []
PASS all unrelated and ordinary route frames byte-exact.
PASS 242 native full-route controls; 322 byte-exact ordinary views; 120 actual orbit views.
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK bone 0 57012 130
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK bone 1 55848 130
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK bank 0 56724 130
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK bank 1 56724 130
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK eye 0 56812 130
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK eye 1 56872 130
malice-ps1-v282-skull-camera3/build/skullside-v282-cue/trace.log:SKULLPEAK side 0 59176 130
malice-ps1-v282-skull-camera3/build/skullside-v282-cue/trace.log:SKULLPEAK side 1 54316 130
malice-ps1-v282-skull-camera3/build/skullside-v282-cue/trace.log:SKULLPEAK rear 0 72520 130
malice-ps1-v282-skull-camera3/build/skullside-v282-cue/trace.log:SKULLPEAK rear 1 63680 130
PASS STRESS seed 123456789 14 area entries incl re-entry, 18836 actual updates, 61182 requested VBlanks, 18848 video frames, peakbytes 70712 maxpoly 1654 no GPU errors or watchdog timeout
PASS exe exact
PASS bin exact
PASS cue exact
PASS selected candidate: 349 actual mesh intersections and 110 broad camera-eye occupancy states reduced to zero per format; maximum inter-update eye movement unchanged (41 units).
                0x801f5864                        _end = .
Linked geometric gap 42908 bytes, not runtime RAM; disc 839 sectors.


This is an independently authored camera correction, not recovered source. Reproduce with `tools/test_skull_camera_v282.sh`; native EXE/BIN-CUE, actual 3D sight segments, unmodified player positions/yaw/health/key counts, comparison of ordinary-route views, and clean rebuild. No physical PS1 hardware tested.
