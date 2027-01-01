# v0.164 — Carved gold and green stone reliefs

## Source-guided correction

User-supplied original PS1 recording C at 1522 and 1540 seconds shows a carved arch around a tapered, illuminated central ornament in the gold and green stone corridors. Three existing decorative placements now use independently authored beveled radial stone segments, central plaque, dark backing and plinth instead of overlapping rectangular boxes. A new 32x32 RGB555 stone texture occupies local moon-region atlas space. The third placement is a repeated approximation, not independently established original geometry or identity. No footage pixels were copied.

Four exploratory variants were rejected: flat material, excess depth reaching the old root limit, shallow faces disappearing behind wall triangles at oblique angles, and a drawn backing obscuring the front. The final shallow geometry follows the three actual wall planes with a geometric clearance of at least 40 units from the relevant root limits. Locally layered ordering-table depths help keep backing, bevel and front distinct; near the actor, no layer is moved ahead of its geometric ordering bucket. This is not a full-body collision guarantee or a general depth-buffer replacement. Gameplay and collision source are unchanged.

## Actual verification

Both native formats pass all 240 controls, all bird timings and positions, and measured update rates. In 73 matched native camera views, 37 differ by 87,665 relief-local pixels inside the paired actual omitted-relief support; the diagnostic omission runs faster, so its matching local poses rather than raw frame numbers are compared. Before and after retain actual frame numbers and 1,024 orbit records except packet bytes, with zero dropped packets. Four measured update rates remain 120/150/150/120; maximum polygon counts decrease by 41 at each site. Three load/reload timings and nine screenshots are exact.

Among 320 full controller-suite images, 17 differ by 12,931 inspected local pixels and 303 are byte-identical. All EXE/CUE views match. Some extreme close wall angles still show native ordering limitations; no claim of perfect original geometry or rendering is made.

Clean EXE/CUE byte-identical; 841 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f6b60 leaves a 38,032-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [native proof](../verification/test-moon-relief-v164.log), [probe](../tools/test_moon_relief.sh), and [proof checker](../tests/check_moon_relief_v164.py).
