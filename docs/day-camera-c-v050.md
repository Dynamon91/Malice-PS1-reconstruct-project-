# C 6/1/5 near-trunk visibility correction (v0.50)

Independent native PS1 reconstruction. C is the later recorded PS1 build, not a recovered original. The original camera logic and exact tree geometry are unknown. This is a fix to a reproducible defect in our independent recreation, not a claim that the original game had the same defect.

## Reproduction and correction

In the v0.49 native `day-gem` render at player (-165,0,611) and requested yaw 0, the flared tree partially overlays the body near the gem. C 590–595s shows Alice visible alongside the trunk, with a different camera and pose.

- Fixed-point closest point on the horizontal camera sight segment, with a margin for the visual silhouette (430 units, excluding the last 135 units near Alice). Close to the trunk, prefer an outward viewing angle to avoid projection overlap. Search nearby clear angular candidates and move the visual orbit by at most 96 angular units per update when a previous clear angle remains available; take the clear alternative arc when needed. Camera avoids the trunk while user input/yaw remains independent. No change to special introductory/riding cameras.
- The six-ring trunk keeps its irregular ground tips, but outside the established 308-unit collision radius the decorative shell is at 0–10 units height. Elevated flares stay inside the radius. This removes a second cause of visual overlap without changing collision or movement.
- At the same controller arrival and requested yaw, the corrected camera eye is (343,-490,457), actual visual angle 3264. The player position and game state are unchanged. Same-screen lower rectangle (135,120,190,183) contained 25 blue and 391 gray model/Bat pixels in v0.49; v0.50 contains 143 blue and 631 gray. Camera angles differ; these selected counts indicate visibility, not model similarity.

## Maintaining the regression evidence

v0.49 root/foliage tests are preserved and may be run against the archived v0.49 native frames by passing their directory to `check_day_foliage_frames.py`. Because v0.50 changes root grade and the camera angle at the gem, its new tests check connected root coverage and a previously hidden foliage patch with the new view, maintain the identical initial foliage sample, require stronger connected-component continuity, and check the new root grade invariant. The original camera-angle-specific root crop is no longer a valid numerical comparison in the adjusted view.

Native model poses were instrumented with idle hair and blink phase traces. Timing can shift when rendering complexity changes; the harness now waits for the same previously measured idle pose values using normal idle game updates. No changes were made to model, textures, animation or exact five-pose red-pixel hash thresholds. The original v0.49 phases were independently re-run from its preserved EXE and verified against all five previous native image files.

The exact original camera behavior remains unknown, and the obstruction rule is currently for this trunk in area 6/1/5 only. Distant landscape, other camera obstacles and original topological fidelity remain to be refined.

## Verification
- In each native EXE and BIN/CUE, the isolated route executes a full 128-increment requested orbit. 110 of those angles require visual correction, maximum observed step 96 (about 8.44 degrees), no player movement or packet overflow. The release includes the emulator's ordinary final input-latch increment (settled yaw 32); movement away restores actual camera yaw to the requested 32. Near-trunk zoom preserves the clear ray and position.
- All eight sampled orbit views and zoom show the character's body and Bat. The lower-body/Bat pixel check is repeatable in both formats.
- The close-up still exposes an angular visible gap in the ground near the screen edge. This may be a near-plane clipping artifact and is a separate defect to investigate next; the exact original ground outline and camera algorithm remain unknown.
- Main regression: 240 controller-driven checks for each EXE/BIN-CUE; all previous model, palette, HUD, scene and RLE checks passed including the five exact prior red-pixel hashes. Daylight 600 VBlanks/150 updates, maximum 1,473 polygons, zero packet overflows. `_end=0x801c0b20`, approximately 253.2 KiB static headroom. Clean EXE and CUE byte-identical; 764 disc sectors match except ISO timestamps and dependent EDC/ECC at 16/22. PCSX-ReARMed r26 e18c574 HLE; no physical PS1 test.
