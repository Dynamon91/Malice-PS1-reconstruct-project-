# v0.45 — Normal-form Alice: clothing and boot materials, three-quarter views

User priority is period-authentic models and textures. The close user-10
and user-11 PS1 stills show saturated blue footwear with rounded blue toes,
a distinct cyan upper rim near the ankle, and a pale sole. The apparent
pale toe in C 730s is less reliable due to angle and lighting; the closer
stills corroborate the blue toe/cyan rim arrangement. C 715s and 1332s
show the blue garment and cyan/pale boot accents at different angles and
lighting. The exact build/selector of the supplied stills is unverified.
The original seam layout, source texture pixels, precise palette and
unseen surfaces remain unknown.

The old flat-colored torso/legs and boots are replaced with a single
independent 64x64 opaque RGB555 atlas. Broad blue fabric folds, softly
shaded ivory fabric, blue boot upper, cyan rim, pale sole and a pale
reserve panel fit six bounded tiles. The blue toe and cyan upper rim
replace the earlier pale toe/cyan forward stripe approximation; the
toe outline is slightly extended and narrowed, and the sole bevel is
thicker. The geometry is still low-poly, with the old joint locations,
animation, collision and controls unchanged. The atlas occupies (960,320)
in VRAM, separate from hair (960,448), health (960,0–191) and native area
material pages. The original C face/blink, hair and Bat assets are unchanged.

The controller harness now captures two additional 45-degree
three-quarter angles at yaw 512 and 1536 by ordinary controller input at
fixed position/heading. The v0.44 baseline was independently rerun
with the same added observations. The source still camera and pose are
not exactly recovered, so the comparison is approximate, not a paired
pixel similarity measurement. No original pixels were copied.

The final candidate also maps the ivory fabric onto broadened three-ring
eight-sided short sleeves. A preliminary material candidate was visually
inspected before adding the sleeves; arm joints and skin rendering stay
unchanged.

## Verification
240 controller checks passed per EXE/CUE, including the two new orbit
observations as one check. The v0.44 baseline also passed all 240
checks with this harness. Four new material checks and all prior
model/scene/health/dialog/RLE checks pass. The four clothing checks
now explicitly require the corrected source-supported blue toe, raised
cyan rim and retained pale sole, rather than a large pale toe panel.
The native front footwear ROI blue-class pixels rose 516 to 833, and
its blue-class color variety from 13 to 89. In lower toe rows, blue
pixels rose from 18 to 252; pale bottom-sole pixels remained (36 to 42).
The cyan centroid moved upward from 24.0 to 12.5 within the same ROI.
The blue garment region now has 52 blue-class native colors (previously
7) and the pale shirt region 181 pixels (previously 148).
The new atlas has exactly 80 colors; SHA256
454f75c59b73df04446a0dee89d2b85c534a5393840b3f05b056f6fee225abb5.
These are native measurements, not source fidelity percentages.

Clean EXE rebuild exact; static end 0x801bec68 (approximately 260.9 KiB
before heap/stack). All seven area studies remain partial and physically
untested. The three-quarter comparison still shows face depth, lock and
limb proportions and scene lighting differences; continue visual
refinement before the animation pass.
