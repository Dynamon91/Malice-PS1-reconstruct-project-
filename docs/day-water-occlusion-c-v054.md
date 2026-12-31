# C 6/1/5: water / haze priority (v0.54)

## Evidence and defect

In C605 and C610 the far tree pillars, spires and faint silhouettes remain visible through a broad blue haze; the nearby cyan cellular water belongs below that distant landscape. These frames do not determine the original geometry, depth sorting, or exact fog algorithm. In our v0.53 native model the finite rectangular water plane projected up into the skyline when the camera looked sideways or back from the first island. Its angular blue upper edge covered distant silhouette artwork and sometimes clouds. This was an ordering defect in our independent renderer, not an asserted defect in the original prototype.

## Native correction

The day water grid uses background ordering bucket OT_LEN-1, as do the existing fade strips. The panorama is submitted before the water, so the reverse PS1 ordering table draws the water first and the opaque skyline over it. Previously the base grid used ordinary depth buckets while the fade strips correctly drew behind the panorama. Foreground terrain and objects retain their prior depth ordering, geometry, texture coordinates, light modulation and collision. No additional VRAM, packets, textures, or per-frame loops are introduced. The horizon is still an approximate panoramic backdrop; no original map topology or exact fog algorithm is inferred.

## Reproduction and verification

Run `bash tools/test_day_horizon.sh` and `python tests/check_day_water_occlusion.py`. The latter also accepts the private archived v0.53 native captures as its optional argument to independently verify the old/new pixel classifications. The public JSON stores numeric checks and hashes only.

Across ten native controller-orbit captures (including return and settled views), 62,734 upper pixels that were previously blue water are replaced by the skyline, of which 7,721 are restored warm tree/spire silhouette pixels. All 384,000 lower-half pixels (38,400 per capture) and all non-water pixels in the old upper region are byte-identical. Counts refer to pixels in these particular captures, not percentage similarity with the original. The same results are verified in both EXE and BIN/CUE. The entire previous v0.53 regression (445 lower-boundary samples, exact nearby water and skyline crops, four runtime texture hashes) is retained, along with v0.52's orbit, seam and palette checks. The C610 blue band sample remains improved. The camera, controls, topology and physics are not changed.

## Remaining work

The current fog width and height are still approximate; the native flat fixed-height panorama is not recovered source terrain. The local floating island shapes are still generic heptagonal cones and require dimensional/material refinement against C footage. Other documented areas, models, animation, UI and gameplay also need further fidelity work. Physical PS1 hardware has not been tested.
