# C 6/1/13 — fluted blue pillar material (v0.83)

C1330–1333 show broad irregular vertical blue flutes, deep paired
horizontal collars and blue highlight ribbons. An independent C1334
view supports the pattern but has brighter illumination. The original
UVs and mesh remain unavailable; the reconstruction geometry is unchanged.

## Implementation and correction

- Independent 32×64 opaque RGB555 material with two broad curved flutes
  per existing face, dark double collars, irregular stone variation.
  Generated and compressed losslessly; all 2,048 words are nonzero and
  bit 15 clear. No captured source pixels were copied.
- Isolated native VRAM rectangle (768,320,32,64) and column UV range
  (0,64)–(31,127) preserve the earlier floor, wall, bark and moss
  materials. Only the pillar drawing material is changed.
- A reproduced incremental build defect was corrected: changing the
  newly generated header previously did not trigger a rebuild because
  it was missing from the Makefile dependencies. An actual dry run
  now schedules recompilation; the regenerated executable changed
  and clean independent output matched.

## Verification

- 22 actual controller views per format, 288,460 changed pixels
  confined to isolated column support; old/new column-off backgrounds
  pixel-identical. Exact gameplay states. Five near-column snapshots
  emit 2–3 extra packets; the other 17 packet counts are unchanged.
- Local source-blue palette quantile distance in five selected native
  views improved 564→193; independent C1334 holdout aggregate
  625→514 (four improve, the ledge view worsens 125→134).
  These are local appearance metrics, not whole-game accuracy.
- Dedicated encounter benchmark: 100/600 VBlank updates, peak
  2101 polygons, zero overflow, unchanged.
- 240 controller checks per format; matched non-Area13 full-suite
  images byte-identical.
- Existing side-threshold visual occlusion identified separately:
  the original geometry is not changed in this material-only step.

Next: correct the pre-existing threshold occlusion and refine
the distinct local carved stone border against C1396–1399.
