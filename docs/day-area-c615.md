# C 6/Level1/Area5 — first grassy patch (v0.12)

C selector 532.75–533.75 s confirms 6/1/5; initial load/cutscene at about
541–559 s, camera pans from the striped hut/riddle speaker across separated
green rock platforms to the large tree beside a red mushroom. The exact
path connectivity and hut cinematic remain pending. This milestone starts
at the subsequent playable/tutorial patch rather than representing that
cutscene as recovered.

## Observations
- C ~559–583 s: rear view of human Alice, bat in hand, tree left, bright
  green irregular grass and pale bank adjacent to cyan water/blue background;
  red flattened mushroom off the bank, distant rocky islands.
- C ~584 s: Square tutorial says slash an enemy in front of you.
- C ~586–588 s: Circle makes a quake which hits all enemies nearby.
- C ~589–600 s: turning around enormous trunk, small purple/blue form,
  yellow crystals and visible attack effects. Identity/actual damage logic
  unresolved; no HP count inferred.
- C ~601–603 s: Alice approaches red cap, winged creature appears and
  dialogue invites a jump to catch a ride. Actual ride, adjacent islands,
  intro sequence, nest, key opening and later areas still pending.
- Early V1 E 14–30 s corroborates tree, grass, mushroom and bright water.
  V1 UI/gameplay not imported. Primary later C build retained.

## Native implementation
Separate scene 3 selected by 6/1/5, with a bounded 3D terrain of eight
longitudinal cross-sections, tessellated independently drawn grass, bank,
bark and cyan water; tree trunk/roots, grass tufts, red cap and three
distant decorative islets. Sky backdrop independently painted; no video
frame pixels used in the new atlas. Three approximate local crystal sites.
Reuse the existing provisional human Alice mesh/club as a placeholder;
slashing and quake poses vary by timer. Three native dialogue pages lock
movement, advance on Cross after reveal.

Square is a forward local cone; Circle is distance-based and can hit behind.
Ranges, animation and a single purple/blue creature proxy disappearing
after a hit are experimental, not recovered original combat. Tree
collision, native jumping onto red cap (height -68), walking off a ledge,
and local safety reset on fall. No inferred damage or full original
death sequence. Exact world scales, camera, textures, physiology, and
rendering need more fidelity work. No C gameplay carried from V1/B.

## Regression
48 checks for each EXE/BIN-CUE, including original 38 checks unchanged.
New: selector, 3 pages/freeze, slash misses behind, forward hit, quake
behind, gem/tree collision, shore-to-cap landing, 600 VBlanks stability,
safety reset, return restores A atlas. Controller route from native menu;
no emulated RAM writes. On cap x781 z611 y-68; 600 emulated VBlanks
200 game updates (20 Hz), max 802 polys, no packet overflow. Physical PS1
testing not done. Performance needs refinement before eventual full game.
Memory ELF text 1,157,000 B, data 2,164 B, BSS 229,896 B, end 0x80163214,
about 627 KiB static headroom before shared heap/stack. Future area asset
streaming or palette compression should be considered as more maps added.
