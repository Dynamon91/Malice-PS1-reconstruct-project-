# Milestone v0.74 — feline raised-pond leap animation (C, 6/1/2)

Scope: the cat's raised-cap departure sequence in later PS1 evidence
C446.8–448.5. C446.9–447.9 show mostly a red/black elongated body, first
head-up then settling and turning. C448.0–448.1 briefly show the pale
underside; the exact cause/input and animation timing are unknown. This
local study does not change the earlier forest flip or infer an original
physics or animation script.

## Native visual calibration

The previous implementation gave the entire model a full 360-degree
revolution every 23 updates, producing a prolonged near-white inverted
middle-flight silhouette. The new raised-pond pose uses a 32-entry fixed
point pitch curve: initial nose-up, smooth neutral at apex, modest nose-down
settling, and a separately eased tail-joint drop. It retains all meshes,
materials, body/paw geometry, heading, root, collision and jump physics.

The pose family is selected at actual takeoff or support loss on a raised
pond surface, not by re-evaluating the X boundary in mid-flight. Ordinary
forest jumps and water-origin flips remain the old animation. The origin
flag is render-only and resets with the existing cat state. No new game
mechanic or exact original animation timing is claimed.

## Controlled native comparisons

Two camera orientations follow the same diagonal D-pad + Cross cap jump
and first crystal. Each supplies 23 matched controller records: 13 changed
raised-air poses and 10 exact standing, landing and separate water-origin
flip poses. The sampled roots, velocities, requested yaw, heading, age,
flip/landing/pickup and wet/contact counters match exactly. The temporary
actor-removed diagnostic runs the exact same controller sequence and phases
and suppresses only the raised-air actor draw. Actual native pixel
differences are localized to its silhouette bounds, with no viewport edge
contact.

| Selected middle-flight colored pixels | Old red / pale | New red / pale | Red fraction |
|---|---:|---:|---:|
| Source C447.0–447.5 | 8157 / 338 | — | 96.02% |
| Native rear/diagonal | 5948 / 16622 | 15782 / 4116 | 26.35 → 79.31% |
| Native side | 7327 / 15960 | 14788 / 4593 | 31.46 → 76.30% |

The ratios are selected local red/pale appearance, not an accuracy
percentage. The source/native camera and actor scale differ; the original
tail shape/underside and exact pose timeline still need refinement.

- 66,888 rear and 66,291 side actor-local changed pixels, EXE and CUE
  images exact. Actual actor-removal diagnostic bounds rear x89..214,
  y35..205; side x97..243,y39..188. All other pixels exact outside those
  bounds. Separate water-origin sampled flip/landing remains pixel-exact.
- All 29 established pond/cap/edge frames and state records are exact.
  Ten actual late-crystal route states remain exact; only the three
  raised-air actor poses change. The earlier aerial cap green-bleed fix
  still gives zero selected green pixels; three contacts, revisit, reset
  unchanged.
- All 164 earlier gameplay/conversation/idle/lateral/camera/flight views
  and 14 menu/return views per format are exact. 240 controller checks
  per format and older archived/current regressions pass. Pond 300/600
  updates (922 max polygons), witch 300/600, daylight 150/600 and bird
  thresholds unchanged, zero overflow.

All textures, level geometry and collision code remain the same. Native
emulator-only verification; no original ROM or physical console test.

## Additional held-out native controller probes

- Shore-origin Cross jump crosses X=-4300 at age 11: root
  (-4290,-130,5954) at age 10 and (-4301,-132,5954) at age 11. All five
  sampled native images are pixel-identical to v0.73 in both formats,
  confirming that the pose family is not switched at the boundary.
- Plain raised-pad walk-off starts at (-4444,-18,5954). At (-4422,-18,5954)
  age 1 the support is lost, with no Cross flip increment; at
  (-4411,0,5954) age 5 the existing wet contact occurs. Ten matched states
  per format, six images exact and four bounded actor-pose differences.
  Flip count 4 and mask 1ffe6 unchanged; contact count 1→2. No new jump
  or water behavior.
- Clean independent EXE/CUE rebuilds match exactly; all 777 BIN sectors
  match outside timestamp/EDC/ECC metadata. Linker end grows 500 bytes;
  nominal RAM gap 204,828 bytes (~200 KiB) before stack/heap.
