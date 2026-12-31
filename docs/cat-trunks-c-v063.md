# Feline woodland trunks and roots (v0.63)

## Evidence and reconstruction

C293.4 (the earlier R2 relative-camera comparison) shows deeply shadowed
left bark and a green-lit lower right trunk, with flared roots at ground
level rather than uniformly brown, straight cylinders. C296–297
corroborates close olive-green highlights on illuminated bark and dark
blue ridges on other faces. Different source camera/pose and individual
tree identity remain uncertain.

The 15 local trunk render meshes retain their earlier centers,
collision radii, five rings and eight radial vertices. Each base ring is
irregular but clamped inside the earlier collision radius, then narrows
and bends with increasing height. Lower ring height is h/8, upper
rings at h/3, 2h/3 and h; gentle radial variation and bend depend on
trunk placement. Low decorative root buttresses fan out at ground
level: paired faces for the two prominent first-clearing trunks,
single faces for the other local trunks. Hidden roots are estimates,
not recovered collision objects. Existing collision logic is unchanged.

A new independent 64×64 RGB555 material uses curved longitudinal ridges,
fine grooves and a mossy lower gradient. Each face's static tint is
precomputed from its placement, direction toward the earlier light pool,
height and shadow orientation; the observed right low face receives
more green. Blue is subtly visible on shadow-facing ridges. The earlier
shared A forest bark/pod textures and nest branch texture are untouched.
The separate cat tile is uploaded on each cat scene entry at
(704,64,64,64), disjoint from cat face/body/tail, witch and dialogue
tiles; the A scene reload remains intact. No source pixels are copied.

## Native comparison

Five local bark-color samples, four from C293.4 corresponding regions
and one close C297.2 blue-ridge corroboration, are recorded numerically
in `tests/cat_trunk_reference.json`. Color distances move 7.85→3.70,
6.78→3.07, 4.75→3.69, 6.88→0.95 and 6.56→3.32, respectively;
aggregate 32.82→14.73. The lower right native green mean is 9.41
versus the source 8.72 (old 3.71). Close blue-ridge marker pixels
increase from 0 to 3,584; the close native blue is still somewhat stronger
than the source, and the camera/individual tree are not aligned.
These are local directional measurements, not a game-wide similarity
score or evidence of original recovered lighting.

A normal-input contact route reaches x−561, z850 with 49 collisions in
both revisions. Eight subsequent camera angles preserve roots, headings,
yaw, frames, mask and collisions. A separate native diagnostic omits only
the trunk render loop, preserving the same physics and input; it isolates
local projected tree coverage. In contact orbit 2, the selected lower
root rows increase median coverage from 21 to 48 pixels while mid
trunk rows narrow from 97 to 86, consistent with a flared base.
Occlusion changes by tree silhouette are expected; colors of model
markers visible in both views remain exact. The diagnostic is not the
distributed game build.

Four local views and 52 initial normal/zoom orbit/action views retain
200,558 selected actor/HUD/collectible marker pixels. All six earlier
v0.62 ground sampling regions are exact. Cat re-entry from daylight at
matching idle phase is pixel-identical before/after; A replay unchanged.
The 4,096 RGB555 bark words losslessly decode with the same C decoder;
the previous cat atlas remains byte-identical.

All full native route benchmarks remain at the v0.62 rates: cat 600,
witch 300, pond 300 and daylight 150 updates per 600 VBlanks, with
zero overflow. All 240 controller checks per format pass. The independent
clean EXE and CUE rebuild is byte-identical; disc sectors match outside
generated timestamp metadata. The separate diagnostic source differs
only by omitting the trunk render loop; its EXE SHA256 is
`1d4f27a877026393c895837452cdc1c9bd9e7f936dd65ef55fa11b5f864da0b3`.
The native diagnostic images and prior captures are preserved privately.
