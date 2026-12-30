# C 6/1/15 — eclipse and first stone corridor (v0.25)

Primary later PS1 evidence C, build number not verified. The selector
6/1/15 is visible at 1477–1478.5s, followed by cutaway and corridor.
Exact 2-second sample frames 1480–1550 inspected.
- 1482–1484: moving blue-gray clouds on black, heart 5/5.
- 1486–1488: dark stone-like circular face, yellow/green spiral sun
  and spiked corona, separate against clouds.
- 1490–1492: disks align and face appears illuminated green; at 1494
  the corona disappears and face shrinks/dims. 1496–1502 black.
- 1504–1506: Alice in a narrow green/gold stone passage, tiled floor,
  irregular masonry and carved spiral-like lower wall band.
- 1508–1512: darker turn, hanging chain silhouette, green-lit carving.
- 1514–1520: dark corridor with warm lit opening and lamp further away.
- 1522 onward: room encounter and orange/pale object, flashes, health change;
  not part of this milestone. Exact enemy and subsequent maze remain pending.

Earlier V1 N at 8–20s supports the sun/face/eclipsing visual motif only.
N loads a different cyan-water outdoor forest, so do not import its
terrain, route, HUD behavior, or level order into this C area.

## Native reconstruction

Separate scene id 4, opened through genuine selector 6/1/15. Native intro
uses newly painted procedural 64×64 cloud, spiral sun and dark face
textures. These are moving GPU surfaces, not extracted source footage,
nor the original disc assets. Timed VBlank sequence: 0–279 clouds,
280–539 separate discs, 540–739 alignment, 740–859 shrinking/fade,
860–1319 black, then player control; local timeline estimated from C.
No movement during cutaway. START local restart; SELECT+START title.

First passage built in independent local 3D geometry with tiled floor,
irregular masonry and carved relief trim; green/gold colored distance
lighting, native chain links and stylized flames. No original exact map,
light positions, camera or collision coordinates are known. Local layout:
main N/S corridor x±190, z−340..900, left corridor x−1070..−190,
z535..900, lit chamber x−1420..−1070,z415..1025. Left turn auto-aligns
camera as a reconstruction control; original linking and geometry are
not asserted. D-pad, Cross jump, L1/R1 orbit, SELECT zoom. Uses the
native revised Alice/Bat model and C-only health gauge; no imported
V1 pause or key logic. Chamber end is bounded; later encounter and
links not invented. The route and proportions are still a first study.

## Verification

114 controller checks passed in each PS-X EXE and BIN/CUE format (PCSX-ReARMed HLE). The 13 additional checks cover selector, intro stages, input freeze, corridor collision, bend camera, first chamber, jump/landing, boundary, local reset and return to A. All 17 lossless dialogue pages and six unique health states remain verified. Static end address 0x801739c8, approximately 562 KiB before heap/stack. No original audio is included or physical PS1 tested.
