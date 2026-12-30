# C 6/1/5 — bone, skull and two observed pickups (v0.17)

## Important correction from dense continuous late-build C evidence
The floating-island sequence at 624–628 s ends in a fall, and there is a
reset/intro at 650–665 s. It is not a continuous sequence of carrying
the island key into the skull route. Exact-time visual sampling
690–715 s confirms:
- 692–694.25: Alice jumps toward a yellow-green bone above cyan water;
  hovering gold key is visible beyond it. At 694.5 a bright effect
  appears; HUD key count first visible 1 by 694.75 (flashing).
- 695–698: text "This key looks like one of many...!" while player
  remains in motion. Skull has two dark slanted eye sockets, triangular
  nose, pale blue-gray rock face and a pale effect in left socket.
- 698–706: gold key in right socket remains visible through attempts
  to approach/jump; no confirmed collection here. Count remains 1.
- 707–711.25: Alice moves away onto grassy clearing; second golden
  key visible in grass. It disappears amid yellow sparks by 711.75;
  HUD count 2 by 712. Source also shows onward gems, water platforms
  and creatures; these remain pending. No new door/quest inferred.

Early V1 E visual rock/key corroboration only, no original rule inference.
Source J cat short is archived separately for later cat refinement.

## Native local reconstruction
Separate main-shore route extends from yellow mound to gold bone
at x440,z3310 top y-30, then local grass shelf around skull and clearing.
Bone modeled with eight tapered octagonal sections; conservative
collision. Bone key x440,z3380, collects locally once, triggers timed
210-VBlank caption without freezing movement. Skull front (x350,z3660)
is a faceted 3D shell, 109 vertices/156 front triangles: independently
generated polygon tessellation covers full defined face area excluding
two socket and nose loop holes; recessed dark cavity walls, stone
material, tapered rear, visible pale left crescent and right gold key.
The socket key is deliberately visual only until a confirmed pickup.
Local collision prevents entering the rock; side path goes around it,
but exact original ground shape/route unverified. Next grassy key
x980,z4110. Native key mask bits 1 island (previous inferred one),
2 bone, 4 meadow; distinct unique pickups, HUD counts 1/2/3 supported.
Do not infer original health/damage or inventory carryover.
No source frame pixels in new stone or key textures.

## Verification
71 PASS per EXE/BIN-CUE, previous 67 plus 4. Normal controller witness
starts from stage reset, skips speculative island pickup and finishes
previous nest/mound ground path with key count 0. Bone x440,z3339,y-30,
count1 mask2, 1 bone landing; caption permits jump to bank at
x440,z3581,y0; failed socket approach produces collision and no count
change; grass x1001,z4120 count2 mask6, exactly 2 pickups; no duplicate
on idle. Reset clears key, bone, skull, and previous state. No packet
overflow, old cap 600 VBlanks/200 ticks max1060 polys. Build separately
recompiled identically. ELF text 1,301,332 data 2,164 BSS 230,116,
end 0x801866c0 (~486 KiB static headroom before stack/heap). Additional
area assets will need memory optimization, not yet physical hardware
tested. No recovered original ROM or audio.
