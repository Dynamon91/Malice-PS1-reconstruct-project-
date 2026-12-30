# C 6/1/5 — behind tree, red lobes, wicker opening, yellow mound (v0.16)

Later PS1 reference C 669–671 s walks along green bank behind giant tree.
~672–676 s red clustered lobes occupy a brown branch-side ledge; Alice
jumps around the lobes. ~676.7–679 s a bright angular white crescent-like
effect rises; red forms shrink/disappear, exposing a dark wicker-rimmed
opening. ~680–681 s Alice moves around trunk toward the next grassy area.
~682–687 s another purple/blue enemy and green combat effects; ~688–691 s
yellow raised terrain with three crystals. No exact trigger, species,
original hitboxes or global coordinates recoverable. The red shapes
are deliberately described as lobes, not assigned an unverified identity.

The three new user-supplied ResetEra ultrawide captures are archived
separately (41 distinct static references), useful for trunk, banks,
weapon, creature and eventual hut details. Emulated camera FOV and
lighting not imported into C. No source pixels used in this new geometry.

## Native local reconstruction
- Behind-tree route from existing shore, not a fictional connection from
  floating islands. Extended continuous green polygon terrain through
  z3200, preserving prior rows through z1750.
- Brown branch attached to trunk; local ledge (-140,960) top y-55.
- Red clustered lobes, local top y-138 at (-240,1000), wicker rim y-85.
  Provisional first landing starts the 140-VBlank effect (not inferred
  original attack rule), visible white crescent and particle rise,
  then red lobes vanish permanently until START reset. Support falls
  from y-138 to rim y-85. Player can move; not a replay of source footage.
  Existing wicker material reused in VRAM, no added texture footprint.
- Yellow climbable mound center (300,2270), radius 340 and variable slope
  height, three additional provisional local crystals at (120,2100),
  (300,2270), (420,2440), bits 16/32/64. Warm rock behind mound is
  a decorative silhouette. Combat and skull route deferred.
- All existing title, A/B, cat, ride and island mechanics preserved.
  Distance-based rendering avoids drawing heavy branch/hill assets
  unnecessarily from the cap. No original ROM or physical test.

Next: enemy and interaction near mound, bone-like objects and giant skull
with dark sockets, key(s) and continuation. User expects whole documented
game, not just this patch.

## Verification
67 PASS per EXE/BIN-CUE, 61 prior plus 6 new. Normal input to ledge
x-110,z963,y-55; land red top y-138; effect completes at 140 VBlanks,
empty rim x-231,z963,y-85, 2 landings and 1 clear. Camera orbit without
state loss, then route to mound center x319,z2250,y-129 and final crystal
x440,z2371,y-96, bits 0x70 collected. Full reset clears state. Cap
600 emulated VBlanks, 200 native ticks, max 1060 polys, no overflow.
ELF text 1,258,604, data 2,164, BSS 230,088, end 0x8017bfb4; static
headroom about 528 KiB before heap/stack. Separate clean rebuild matched.
