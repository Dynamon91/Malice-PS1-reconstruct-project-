# v0.13 — V2/C title and attract reconstruction

New evidence: user's H (V1) and I (V2), detailed in
video08-video09-title-comparison.md. I 17.5, 19.5, 21.5, 23.5, 25.5,
27.5, 29.5, 31.5, 33.5, 35.5, 37.5, 39.5, 40.5 seconds reviewed in
order. V2 and C show the water stage and only New Game or upper
blinking Demo Mode. V1 forest, lower label and dim menu entries
excluded. The title-stage selector code remains unknown.

## Native attract cycle
Uses VSync elapsed time, not the game's variable render rate.
- 0–1439 VBlanks (24 s at 60 Hz), New Game visible, 3D demo route.
- 1440–1859 (7 s), full black; this represents the observed interval
  approximately, not recovered original loading behavior.
- 1860–3299 (24 s), same local native 3D route from the beginning,
  Demo Mode above logo alternates on/off every 30 VBlanks.
- 3300–3719 (7 s), black; loop repeats. The second black interval's
  exact duration is unverified and is a provisional symmetric choice.
Cross/Start still opens selector; title and demo are interruptible.
No BIOS system screen, external watermark or video playback.

## Route and appearance
16 local keyframes derived from the order of the reference shots.
Initial rock/platform, camera turn, traversal to a raised grey column,
wooden connector, green carved wall and gold-bordered ledge, blue ramp,
dark ornamented round platform, moon-face effect and narrow beam.
Positions, camera yaw and jump arcs are estimated since the overlay and
moving perspective hide geometry and there is no ROM. Newly generated
128x192 RGB555 atlas for stone, carved panels, wood, gold floor and
moon-face effect; VRAM 896,256. Original title lettering still isolated
from the user-supplied C video as documented in video03-analysis.md;
no source video embedded. The moon is an independent screen-facing
world-space visual effect. Scene geometry, texture, animation, lighting,
orb and path will require further accuracy work.

## Tests
51 normal-input checks per EXE/BIN-CUE (48 prior plus 3 timeline/route
regressions). All phases, visible/hidden upper Demo Mode, repeat, menu
input during demo, native world poses, and return to existing gameplay
verified by controller harness. Black screenshot is all zeros.
Source code unchanged for A/B, C 6/1/2, and C 6/1/5 gameplay.
Separate clean build matches EXE; no packet overflow in test.
No physical PS1 test, no recovered original source/ROM.
ELF text 1,210,284, data 2,164, BSS 229,940; _end 0x80170260,
about 575 KiB static headroom before dynamic heap/stack.
