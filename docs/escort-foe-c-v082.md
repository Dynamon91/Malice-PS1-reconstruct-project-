# C 6/1/13 — bright angular form (v0.82)

The later PS1 evidence C1357.25 shows an extended blue/slate plate,
pale angular panels and small emerald/blue accents. C1370.00 and
C1370.50 show the flaring orange-cream shell and lower bright rim;
C1379.75 is a separate side observation. The hidden mesh, creature
identity and precise original contact semantics remain unknown.

## Implementation

Only the distinct bright form's native draw function changes:
four pale angular panels, four eight-point flaring shell rings,
orange/gold and cream facets, a long faceted slate foreplate with
teal-blue raised ribs, small emerald plates and reddish lower crest.
The root, visibility, bob/flap and flash timing, escort path, pale
follower, collision, contact and existing provisional reaction
semantics are unchanged. No reference pixels were copied.

## Verification

- 12 matched real-controller views per format, including the first
  encounter at z2660, second approach at z3150, Bat reaction and
  health transition from 5/5 to 4/5. Eleven changed; pre-encounter
  exact. All 22,504 changed pixels are confined to actual marker
  and independently isolated actor-on/off support. Actor-off
  backgrounds are pixel-identical and state traces exact.
- In the selected first-72 native view, the largest slate-class
  component changes from 14×10 to 26×45 pixels and teal-class
  pixels from 0 to 563. Second approach: 11×7 to 21×37 and 0 to
  384. These are local visible appearance metrics only, not a
  measure of whole-game fidelity or original model dimensions.
- Actual dedicated 600-VBlank benchmark remains 100 updates;
  peak polygon count 2056→2101, zero overflow.
- Full 240 controls per format retain earlier budgets, behavior
  and contact sequence. Clean native build independently compared.

Next: improve the local pillars, carved stone materials and clearings
against the later PS1 evidence.
