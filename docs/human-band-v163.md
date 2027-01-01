# v0.163 — Alice's blue forehead band

## Source-guided correction

User-supplied original PS1 still 10 and recording C around 730 seconds show a vivid blue forehead band with a narrow pale-cyan highlight. The independently authored native band uses eight rows (512 words) of previously unaddressed RGB555 face atlas space; all previously addressed texels and other atlas arrays are unchanged. Its upper ring is raised by two local units, with the same closed pair of facets per segment. The original mesh and material data remain unknown. No source pixels were copied.

An initial textured trial passed control checks but incorrectly retained a dark blue band during the character's red damage flash. That trial was rejected. The final guest retains the existing flat red response during damage, with the same new ring geometry. All seven affected captures have only local red changes compared with the first trial; the remaining trial and final images match.

## Actual verification

Both native formats pass all 240 controls, all bird timings and positions, and measured update rates; daylight maximum polygons increase by two (1466 to 1468). Among 72 paired fixed/orbit views, 70 differ by 9,054 pixels confined to the actual band and neighboring upper-strip omission footprint, with 520 normalized guest records exact. Blue counts increase in all eight fixed-angle captures (171→227, 34→47, 70→103, 138→174, 161→206, 139→184, 86→117, 37→53). These local directional measurements are not a reconstruction fidelity score.

The four regional directional-jump and blocked-gait probes and two sandy-area collision probes retain matching tagged states and 54 band-local views. Of 320 full controller-suite images, 209 differ by 19,720 inspected local pixels; 111 are byte-identical. All seven actual damage-phase comparisons preserve red at every changed pixel. EXE/CUE views match.

Clean EXE/CUE byte-identical; 839 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f5430 leaves a 43,968-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [native proof](../verification/test-human-band-v163.log) and [proof checker](../tests/check_human_forehead_band.py).
