# Reference A — PlayStation Museum montage (March 2010)

Source supplied by the user: `Malice [PS1] - March 2010 PlayStation Museum Featured Cancelled Game.mp4`.
Video: H.264, 640×480, 30000/1001 fps, 17,971 frames; duration 599.632 s.
SHA-256: `5d62ed9ac84b7e13f31c7e1425beb78c6c2ef38b229233dd818632c8cd768abf`.
This is an edited montage, not a continuous playthrough. No previous or next room
connections, canonical level names, controller inputs, exact physics, stage order
or full map can be inferred from edits alone. No music or audio was extracted.
The watermarked video remains private and is excluded from distributable packages.

## Visual inventory
120 sample windows at 5s intervals and 46 exact-time frame inspections; 64
automatic scene-change candidates (lighting and camera movement may also trigger
detection). `video01-scenes.csv` is a *descriptive* catalog. The time windows
are approximate visual ranges; `video01-candidate-cuts.csv` lists actual
candidate PTS. Neither table is a level order. Do not mix builds other than A.

## Alice model evidence
- 01:43–01:52: rear/three-quarter views in the blue-lit woods; large pigtails,
  pale hands, deep blue body clothing and shoes with light edges, big hammer.
- 02:13 and 02:15: side action views, orange-red hair, blue band, face,
  articulated limbs and dust/attack effects. Inputs and movement speeds unknown.
- 02:47: rear close view, pigtails taper and bend; hammer is approximately a
  thick polygonal barrel with warm yellow wooden end and light gray collar.
- 03:47.5–04:03.5: enlarged-head spell reveals the face: huge light green eyes,
  dark eyebrows, broad pale toothy grin, orange hair. **Do not derive normal
  head proportions from the magically enlarged head**. Use only its facial design.
- 06:25: side view during conversation, shows blue footwear/light edges and hair.
- v0.02 implements an independently modeled, rigged 3D study using those traits:
  hand-created 64×64 16-bit facial art, faceted pigtails with motion response,
  blue outfit and articulated arms/legs, hammer head with eight sides and rings.
  Geometry, exact palette, texture, dimensions and gait remain approximations.
  The scene and its camera mode are still a calibration sandbox, NOT an
  authentic location. Select toggles a close inspection view.

## Unresolved
Exact meshes/textures, facial expression behavior, hammer attacks, cat rig,
spell behavior, full camera logic, jump timing and action inputs, maps and
connections, UI lettering and counters, NPC interactions and enemies.
Start level-by-level work with one uninterrupted shot, e.g. 01:42–01:59
(blue forest path), after examining the other supplied builds separately.
