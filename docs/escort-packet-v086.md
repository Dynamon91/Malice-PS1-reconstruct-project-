# C 6/1/13 — native renderer packet starvation correction (v0.86)

Additional real-controller camera orbits reproduced an existing
rendering failure in the later Area 13 corridor and clearings.
The packet arena fills when the camera exposes many distant
surfaces, causing later actor and health HUD submissions to be
rejected. This is a reconstruction defect, not evidence of an
original PlayStation bug.

The old 96 KiB arena rejected 157,421 submissions during an
initial 13-orbit stress route. Increasing the arena to 112 KiB
alone still rejected 71,736; that approach was rejected.

## Correction

- At late Area 13 player z≥4750, conservatively discard only
  whole environment quads and glowing ground triangles whose
  camera-space vertex depths all exceed 2500. This is a dark
  corridor reconstruction draw-distance estimate; original
  draw distance and fog behavior are unknown.
- Increase each bounded packet arena from 96 to 112 KiB.
  Existing overflow guards remain. Three appended 32-bit trace
  fields record completed-frame bytes, polygons and refusals.
- No changes to movement, collisions, near geometry, actors,
  existing materials, quests, health or other scene code.
- Linker end 0x801dc450, nominal 146,352 bytes before the
  2 MiB limit, not measured heap/stack headroom. Real PS1
  hardware compatibility remains unverified.

## Actual verification

- 22 full camera orbits, 2,816 simulation frames per format,
  including center and side positions, default and close
  cameras and extreme late ledge positions x±490. The
  instrumentation-only old build and candidate have matched
  controller state and frame sequence. An uninstrumented old
  build independently reproduced the initial refusal counts.
- Old: 401,613 rejected submissions across 431 sampled frames;
  candidate: zero. Completed-frame packet high-water drops
  98,304 (saturated) to 94,572 of 114,688 bytes; actual
  20,116-byte measured packet margin in this tested route.
- 352 matched sampled screenshots per format. A known native
  HUD template contains 615 red/bright glyph pixels; all
  352 new captures preserve all of them exactly, versus 297
  complete and 55 completely absent before. EXE/CUE identical.
- The corrected renderer restores visible actors and HUD even
  where the old arena starved. Full 240 controls per format,
  earlier rendering benchmarks and unrelated captures retained.

Next: distinct slate slab and blue masonry materials for the
threshold and inner corridor.
