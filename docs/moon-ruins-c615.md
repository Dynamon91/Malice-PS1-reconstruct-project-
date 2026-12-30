# C 6/1/15 — moss-covered ruins and broken passage (v0.27)

The 1540–1632 excerpt was sampled at four-second intervals, with denser
one-second samples around 1551–1576. Brightened copies were used for
private visual analysis of the dark footage, not as game textures.
Observations (source C, primary later PS1 evidence, build unverified):
- 1540–1548: repeated dark green stone passage and illuminated relief.
- 1551–1556: Alice airborne above dark open space, then a green-covered
  ledge with dark brown side faces.
- 1557–1571: uneven mossy platforms, torch flames, massive green carved
  blocks/pillars with spiral-like bases, and brown rail/support shapes.
  Camera partly obstructed by the geometry. Exact jump count, dimensions,
  adjacency, height differences and input timing are not established.
- 1572–1608: return to dark masonry passages and repeated green-lit
  relief alcoves; subsequent paths not fully visible across cuts.
- 1612–1628: numerous gold shapes, a bright purple/pink object and
  luminous moving effect. These later interactions are pending study.

## Native local reconstruction
A lateral entrance from the previous relief corridor leads to a first
mossy ledge, a gap, a second raised ledge, another gap, a third ledge
and a short raised stone corridor. These are local approximate geometry,
not a recovered map. Walkable x ranges −1140..−650 at y=0,
−500..−70 at y=−35, 60..430 at y=−55, and 430..970 at y=−55;
z range 2100..2370 (2150..2370 in the final corridor). Gaps admit
airborne movement but stop grounded walking at the brink. The normal
jump can cross both gaps; the fall recovery is an explicitly provisional
development safeguard, preserving health/collected state, not evidence
of the original death rules.

Independent procedural low-resolution moss and timber textures in a
128×64 RGB555 atlas, stone pillar and spiral trim geometry, native
animated torch polygon meshes, segmented floor and brown supports.
No game frames used directly as textures. The corridor camera turns to
follow the reconstructed path and retains manual orbit/zoom.
The earlier eclipse, chamber, health and gold-object interaction remain.
The end is deliberately bounded until the gem-filled chamber and
purple/pink object are independently studied. No source audio embedded.

## Continuity evidence (sample-level; not a recovered layout)

| Last / first observation | Alice and anchor | HUD | Evidential limit |
|---|---|---|---|
| 1540 → 1548 | Lit relief behind; Alice moves along very dark green walls | 4/5 at both | No unique wall identity after the turn |
| 1548 → 1551 → 1555 | Stone passage, then airborne beside circular trim; later green ledge | 4/5 at sampled frames | Near-black intervening space hides adjacency and distance |
| 1559 → 1563 → 1569 | Torches and spiral-base masonry around green platforms; camera briefly blocked by pillar | 4/5 | Repeated torch motifs are not unique position anchors |
| 1571 → 1572 → 1573 | Green ledge, airborne Alice at a stone opening with spiral threshold, then tiled corridor | 4/5 | Movement suggests local transition; exact geometry still occluded |
| 1580 → 1584 → 1608 | More turns and lit reliefs | 4/5 in sampled views | Repeated reliefs cannot establish whether rooms repeat or connect |
| 1608 → 1612 | Dark corridor then visible gold shapes | 4/5 at 1608 and 1612 | No verified map link to the later object chamber |

The two playable jumps and connecting lateral path are an independent
bridge between observed modules. Their order is an interpretation, not
evidence of exactly two original gaps or the original map.

## Verification
125 controller checks per format in PCSX-ReARMed HLE, six new checks:
lateral entrance, grounded brink collision, one void recovery, first
and second successful jump landings, and the final stone corridor.
Prior area behavior and health preserved. Independent EXE rebuild
matches byte-for-byte; no physical PS1 test. Static end address
0x80179b74 (about 537 KiB before heap/stack). The held-out 1574.5-second
frame is included in the private progress comparison, not used to fit
geometry or treated as a measured match. The source walls are darker
and less regular; platform proportions and camera occlusion remain
important refinement tasks.
