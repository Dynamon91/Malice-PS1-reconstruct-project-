# C 6/1/5: flared roots and broad folded foliage, v0.49

Independent reconstruction from the later PS1 recording C; no original prototype, assets or geometry recovered. V1 and B (declared V2) remain supplementary; no PS2/Xbox material. Source footage is private.

## Observations and implementation

C 580–600s shows a broad irregular taper at the tree base, pointed rooted areas and dark green-to-teal blade clusters along the shore. In C 590–595s, small broad-leaved plants are visible near the trunk. Native v0.48 still used six simple separate triangular root faces; its border plants consisted of nearly invisible, evenly spaced blades.

- A continuous five-ring twelve-sided trunk with irregular lower radial extents, tapered middle rings and a slight upper bend. Root panels share vertices with the trunk and use the same bark atlas and native vertex lighting, rather than disconnected triangles. Existing player collision radius and world coordinates are unchanged.
- Ten variably spaced bank clusters, plus three small nearby tree clusters. Each folded frond has a raised midrib, tapered tips and dark edges, with independently shaded halves. Nearby larger clumps use ten fronds, distant clumps use five, and the small plants use six. Existing gameplay and collision are untouched.
- The root and foliage positions/sizes are derived by visual judgment; exact topology and hidden geometry remain unknown. The source camera differs from the native test angles.
- Residual visible issue: the close approach near the trunk in the native `day-gem` frame partly occludes Alice, already present in v0.48. Camera avoidance and dynamic framing need a dedicated pass. Broader landscape / distant silhouettes are still absent; those are not addressed by this milestone.

## Native pixel checks
The tests capture the same native controller positions in v0.48/0.49, not identical viewpoints from the video. They count the largest 4-connected component of olive bark in fixed lower-trunk regions, and teal/green pixels in fixed bank regions.

| Native capture/selected region | v0.48 | v0.49 |
|---|---:|---:|
| Initial, connected lower trunk | 4,116 | 4,499 |
| Gem approach, connected lower trunk | 11,281 | 13,764 |
| Initial, bank teal/green | 658 | 1,053 |
| Gem approach, bank teal/green | 885 | 1,032 |

The checks are shape/palette regressions, not globally measured original-game similarity. Prior exact five-view red-fringe and lock masks and prior RGB palette targets remain unchanged; no threshold weakened. Native source and replacement visuals are all independent art.

## Verification
240 controller-driven checks passed for each EXE/BIN-CUE, PCSX-ReARMed r26 e18c574 with HLE; daylight 600 VBlanks/150 updates, maximum 1,473 polygons, zero packet overflows. All previous model, health, scene and RLE checks retained. Static end `0x801c0338`, about 255.2 KiB headroom before heap and stack. Clean EXE and CUE byte-identical; 763 disc sectors match outside timestamps and corresponding EDC/ECC in sectors 16 and 22. No physical hardware test.
