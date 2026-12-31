# C 6/1/13 — threshold occlusion correction (v0.84)

A side-route visual defect was reproduced in the v0.82 and v0.83
native programs. The height/movement rule accepts normal controller
roots (±220,-215,4440), but the tall decorative threshold pillars
extend into that allowed space and obscure Alice's face and body in
both default and close views. This is a reconstruction defect,
not evidence of an original PS1 bug or collision specification.

C1396–1399 from the later PS1 evidence shows a low carved blue stone
border/pit next to the green ledge. Tall round opening-style columns
are not supported in these local views. The hidden exact original
geometry is not established.

## Correction

- Substitute two low beveled blue stone ribs for only the two
  threshold columns. Bounds: |x| 285–350 outside the traversable
  |x| ≤ 260 ledge, z4345–4535; base -75, top -225 to -259.
- Reuse the earlier blue stone material; opening fluted columns
  and all other textures remain exact. No new collision, health,
  controls, escort path or quest outcomes are introduced.

## Native proof

- 11 matched real-controller views per format: arrival, center,
  both side approaches and both overlap witnesses, each sampled
  in the default or close camera as appropriate.
- Independent threshold-only-off (old and new) render backgrounds
  are pixel-identical. An additional old threshold-off/Alice-off
  diagnostic identifies the actual 54,210 reference-visible Alice
  pixels across the 11 captures. v0.82 and v0.83 both preserve
  40,491 of these; v0.84 preserves 54,198 (74.69% to 99.98%).
  Twelve local edge pixels remain hidden; this is a local visibility
  metric, not overall fidelity.
- In the left close side witness, 2,823→7,884 of 7,884 visible
  pixels; right close witness 5,174→10,019 of 10,019. All observed
  state traces, health 4/5, contacts, lands and wall counters exact;
  zero overflow.
- 240 native controller checks per format, prior budgets and
  area progression unchanged. Clean independent native build compared.

Next: refine the curved teal root and irregular moss material using
the later PS1 opening footage.
