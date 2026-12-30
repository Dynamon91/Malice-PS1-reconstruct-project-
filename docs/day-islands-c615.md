# C 6/1/5 — adjacent islands and key HUD (v0.15)

C 623.5–625.5 s confirms first green island and a gold key-shaped
object on a neighboring island. The source player tries a jump around
626–627.5 s but falls; it does not prove a successful pickup from
this islet, nor the exact island dimensions. On a separate sequence
after reset, C 670–681 s shows route behind the trunk/nest; C
695–706 s shows a giant skull-shaped rock, a key in its dark eye
opening and a gold key icon/count 1 at upper left after collection.
C 712.5 s shows count 2. Hence key pickup and a key counter are
established mechanics, but successful collection on the adjacent
island is a local estimated implementation. No invented original
lock/door/quest requirement.

The four rendered island caps now share center, height and support
radius with collision:
| Index | x | z | top y | visual r |
|---|---:|---:|---:|---:|
| 1 | 1840 | 1600 | -230 | 205 |
| 2 | 2250 | 1670 | -180 | 150 |
| 3 | 1760 | 2180 | -420 | 155 |
| 4 | 1410 | 1720 | -270 | 190 |

Three of four cap landings have playable normal-input verification;
the higher cap's route remains unverified. Circular support uses
radius minus 18, a conservative local approximation. Island 2 key
at (2250,1645) is a rotating upright native mesh. Pickup only grounded
on cap 2 within radius 82; collected key vanishes, sparks, count 1
persists on movement and provisional safety fall reset. START resets.
An independent 64x32 RGB555 texture (VRAM 768,256, no source pixels)
contains gold HUD key and count glyphs 1/2, but only one key currently
collectible. No health or door modification inferred.

## Tests
61 passed per PS1 EXE/BIN-CUE (57 prior + 4):
- normal jump first to key islet after walking near edge, x2214,z1600,y-180;
- unique pickup and HUD count 1 (no re-pickup on idle);
- return jump to first cap x1939,z1600,y-230 with key retained;
- westward jump to third tested cap x1466,z1721,y-270, four total island
  landings including ride and return. Local fall/reset retains key,
  START clears key/ride state. Prior title and A/B/C regressions retained.
- cap stability 600 emulated VBlanks, 200 native ticks, max 1000 polys,
  zero overflow. Not physically tested. EXE clean rebuild identical.
- ELF text 1,251,484, data 2,164, BSS 230,044, end 0x8017a3b8,
  about 535 KiB static headroom. Future area memory optimization.

Next: actual separate C 670–681 route around tree to red nest-like forms
and opening, then yellow mound and giant skull key area. No evidence that
the island-key route is directly connected to that path.
