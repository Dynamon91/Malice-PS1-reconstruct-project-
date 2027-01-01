# v0.162 — Alice's pale shoe sole silhouette

## Source-guided correction

User-supplied PS1 still 10 shows a substantial pale sole beneath the blue boot toe; still 11 and recording C around 730 seconds support this shape. These views are not camera-matched to the reconstruction. The native articulated boot's two intermediate ring heights change from 5 and 0 to 2 and -1, with the upper, ankle and lowest ground-contact rings unchanged. This broadens the pale side sole without changing its material, UVs, rig, gameplay, collision or camera. No pixels were copied from the sources. The original boot topology is unknown.

Two exploratory toe-top marking designs were rejected because they changed real bird-route timing and later root positions; neither is included in this build. The pale side-sole correction preserves that route exactly.

## Actual verification

Both native formats pass all 240 controls, all bird timings and positions, and measured update rates; daylight maximum polygons decrease by one (1467 to 1466). Among 72 paired fixed/orbit views, 70 differ by 9,655 pixels confined to the actual boot-only omission footprint, with 520 normalized guest records exact. Pale sole counts improve in all eight fixed-angle captures (67→105, 87→151, 93→140, 106→179, 94→136, 90→148, 75→145, 61→105). These are local changes, not a reconstruction fidelity score.

All 122 previous feline/witch frames and native states are exact; the four regional directional-jump and blocked-gait probes and two sandy-area collision probes retain matching tagged states and 54 shoe-local views. Of 320 full controller-suite images, 194 differ by 16,223 inspected shoe-local pixels; 126 are byte-identical. EXE/CUE views match.

Clean EXE/CUE byte-identical; 838 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f5220 leaves a 44,496-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [native proof](../verification/test-human-sole-v162.log) and [proof checker](../tests/check_human_shoe_sole.py).
