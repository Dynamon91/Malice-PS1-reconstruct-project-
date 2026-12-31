# First feline woodland clearing: light, paving and fringe (v0.62)

## Evidence and scope

C 293.2–293.4 s is the primary later PS1 evidence for the first 6/1/2
clearing. The earlier fit in `cat-camera-fit.json` supplies the 13-point
stone contour and relative R2 reference camera. It estimates scale and
lens; it does not recover the original map. C 295–302 s corroborates the
emerald light around dark copper paving, cool dark foreground and an
irregular yellow/olive moss fringe. The later witch path has a different
material and illumination and is not mixed into this first clearing.

The old floor was substantially darker and less saturated than the
reference near the patch, with a mostly flat regular paving texture.
The new independent 256×256 RGB555 atlas uses an asymmetric emerald
light pool, cool blue-green foreground shadow, separate irregular stone
cells with directional worn facets, and a broken grass/moss fringe.
The existing contour, floor geometry, world positions, collision and
other scene materials remain unchanged. The first contour's original
two triangles per leaf clump are now oriented outward along each edge
with varied tip height, lean, and green/olive shading; there is no
increase in the nominal leaf-triangle budget. Later patch geometry is
untouched. No source pixels are copied or embedded.

## Comparison

The user's C293.4 frame is normalized to 320×240, then sampled in six
local regions. Corresponding native R2 regions are selected by scene
position, not forced pixel alignment (camera/geometry remain approximate).
The source-derived numeric means are retained in
`tests/cat_clearing_reference.json`, with no frame pixels distributed.

Three lit grass regions improve their mean RGB distances:
- left 15.34 → 1.85, central 23.76 → 0.93, right 26.68 → 1.36.
- foreground uses **all** pixels in two unobstructed floor regions, not a
  green-only mask that discards cool teal shadows: 7.21 → 3.15 and
  5.30 → 4.04. The revised foreground is still slightly too blue in these
  samples; the green-only subset is recorded separately as a diagnostic.
- warm stone mask 6.16 → 1.89; whole sample including dark cracks
  17.93 → 10.66.

The sum of these six **local mean-color distances** is 84.44 → 13.22.
This is a directional color study, not a percentage of game fidelity
or a claim that the original material or lighting was recovered.

Four actual-pad local views (R2 comparison, normal, approach, orbit)
and 52 existing normal/zoom action and orbit views confirm 200,558
selected colored actor/HUD/collectible pixels exact across the matched
captures. Controller states, root, heading, yaw and collection remain
identical. The R2 upper 14,400 pixels remain exact; no source camera
change. EXE and CUE produce matching native renders in both revisions.
The v0.60 scene-entry texture fix remains exact at matching idle phase,
and A forest replay is unchanged.

Only the first `cat_ground_tex` array changed; the other 23 RGB555 arrays
are exact. Independent execution of the full procedural atlas generator
regenerates all 24 arrays exactly. The new generator does not perturb
the earlier RNG sequence of the other assets.

See `tools/make_cat_clearing_ground.py`, `tools/test_cat_ground.sh`,
and `tests/check_cat_ground_frames.py` with preserved native baselines.
The next local subject is the dark trunk roots and the later witch path's
distinct teal leaf fronds, flagstones, and dwelling lighting.

Full native route benchmarks are unchanged from v0.61 (cat 600, witch
300, pond 300, daylight 150 updates per 600 VBlanks, zero overflow).
All 240 controller checks per format pass, with a clean independent
EXE/CUE rebuild and matching disc data outside generated timestamp
metadata.
