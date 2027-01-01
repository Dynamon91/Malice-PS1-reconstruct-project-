# v0.153 — feline forest floor collision boundary

The feline forest previously permitted walking and jumping off the rendered ground into unsupported space. The native movement guard now uses a conservative 112-unit paw square against the three actual rendered floor regions; this is a boundary of the reconstructed geometry, not an inferred original invisible wall. Existing trees, camera, textures, movement speeds and jump physics are unchanged. The pond route remains connected.

## Actual verification

An actual controller replay from the documented forest selector reproduces the old defect: the cat walked to x=-1969 at ground height with no collisions (west forest edge x=-1536), then jumped to x=-2277 through unsupported space. The corrected guest stops at x=-1419, 117 units inside the edge; 51 blocked walking updates and 27 blocked airborne updates, unchanged jump apex -132, retreat +330 and reset. The host exhaustively checks the actual extracted production predicate against independent rectangle interval coverage for all 71,669,971 integer clamp coordinates: 40,490,623 accepted with complete paw-square support, 31,179,348 blocked. The z=5950 pond route remains continuous. Both EXE and BIN/CUE native controller tests passed 240 checks; the before/after probe images and state records match across formats. All 320 fresh controller-suite images byte-identical to v0.152, and both prior foe and leaf routes retain 64 images and 512 state records per format exactly. Clean EXE/CUE byte-identical and 835 disc sectors match outside timestamp/EDC/ECC fields. Native linked highest address 0x801f3790, geometric gap 51,296 bytes (not runtime free memory). PCSX-ReARMed HLE only, physical hardware untested.

See [native proof](../verification/test-cat-boundary-v153.log).
