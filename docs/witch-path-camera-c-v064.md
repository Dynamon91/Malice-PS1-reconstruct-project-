# Witch path: folded teal foliage, slate and doorway camera (v0.64)

## Evidence and scope

C330–375 and C400 show long, low folded pointed leaf blades in dense
clumps along the slate path, with green/turquoise highlights near the
dwelling. C375 shadowed paving and brighter C400 paving are treated
as different local lighting observations; J34 supplies supplementary
visible stone colors. The exact source camera and individual leaves
are not recovered, and the original maps/assets remain unavailable.

The old paired upright triangles at each path edge are replaced by
24 local clump centers at the same approximate path widths. Precomputed
long narrow tapered blades (132–195 world units), lower crest
(18–32), folded midrib facets and green/teal Gouraud shading approximate
the observed low foliage. Near clumps show up to four folded blades;
the distant level of detail uses fewer/lower-complexity blades.
No path bounds, collision, mushroom supports, NPC or dialogue state
are changed. Shading fades toward the shadowed side, not a generic
bright green meadow.

The two local 64×64 RGB555 tiles are independently repainted:
irregular periodic slate cells, worn facets, dark fracture veins,
and dark teal moss. A local static tint graduates from darker path
to warmer/brighter near the observed dwelling. No reference frame
pixels are embedded. The remaining 22 texture arrays are unchanged;
the full independently regenerated atlas is exact.

## Native path/foliage comparison

Each revision has a separate diagnostic build omitting only its own
path leaf drawing (the ground material remains that revision's material).
Actual matching input/pose captures isolate visible leaf-related pixels
from the changed underlying texture: approach 1,153→8,766;
first dialogue 362→500. This is native visible coverage, not an
original-scene match percentage. The early approach, dialogue and
items poses preserve 4,001 selected actor marker pixels; the two
dialogue upper house and caption regions remain pixel-identical.

Five source-local color measurements in `tests/witch_path_reference.json`
support the movement toward the references: shaded slate 13.45→9.31,
lit slate 35.40→18.99, J corroborating slate 26.26→16.43, shaded fronds
52.41→26.68, lit fronds 38.47→11.96 (Euclidean RGB mean distances).
Source and native camera/illumination are not exactly aligned. The
bright slate remains too cool/dark in some components; source frond
density and the dwelling proportions still need refinement.

## Actual doorway camera obstruction fixed

Normal input at the reconstructed doorway (x0,z6680) previously allowed
orbiting inside the support tree or behind the solid house. Four of
nine sampled normal/zoom views lost nearly all of the cat; the side
view had zero selected actor color markers. The new local camera
correction protects the sight segment from the two reconstructed
support trunks (conservative camera margins 315/235) and keeps the
eye out of the doorway wall region, choosing a nearby clear view
and limiting angular steps on its clear arc. The requested yaw
remains the controller basis. It applies only in the doorway corridor
 during free cat play; scripted dialogue, nest, and R2 comparison
cameras are untouched.

In the actual pad-controlled test, all ten sampled camera rays and
eye positions are clear; requested yaw and doorway root are exact.
Four formerly obstructed rendered views become zero of nine,
including zoom; selected colored actor markers range 2,178–2,954,
and the former side view improves 0→2,299. This validates the tested
doorway pose, not every possible source camera or other tree.

Seven path/dialog/door states preserve root, heading, yaw, page and
gem mask. The first three simulation phases match exactly; later
capture phases can differ due to timed cutaway/VBlank scheduling.
All earlier 76 native cat/forest captures per format are pixel-identical.

All route benchmark rates remain at v0.63: cat 600, witch 300, pond
300, daylight 150 updates per 600 VBlanks, with zero overflow.
All 240 controller checks per format pass. The independent clean EXE
and CUE rebuild is byte-identical; 800 disc sectors match outside
timestamp metadata and dependent EDC/ECC. The no-leaf diagnostics
are not playable release builds; their EXE SHA256 values are
old `e6dfb77ca85f2f44aad28cab43b72ddbf0a149ca7e030d60e554ccdd19f6d93f`,
new `2c0c2121454c1afe0cf552c4af28992f5910e9756f619eca4ad5799902f5f1ee`.
Their native matching images are preserved privately.

The changed timed witch path can shift the later normal-form idle
capture phase. A three-pixel excess in the old frontal red-hair sample,
and a different open-phase hash, were verified as different animation
samples rather than model changes. The previous five exact pose hashes
and all original silhouette thresholds are retained on the archived
v0.63 pose captures. Current rear/side meet the original bounds;
the matched frontal blink-phase hair has exactly 1,786 retained
pixels at identical positions and RGB, the normal-form model source
is byte-identical to v0.63, and current open-eye/face checks pass.

The same change in route timing selects different sampled daylight
flight phases and one fewer maximum submitted polygon (1436 versus
1437; still 150 updates per 600 VBlanks, zero overflow). The exact
historical fern and eight flyer mask tests remain intact on v0.63
captures. Separate current checks verify unchanged daylight scene,
bird and normal-form source hashes; 75,500 identical pixels of the
landing view with differences confined to the local actor/idle region,
unchanged fern crop and cap projection, 96,000 exact lower coastal
pixels, all 32 island support bits, 47 haze updates, 74 distinct
flyer samples, eight distinct rendered masks, the original material
hash and exact grip, and all current horizon views identical between
EXE and CUE. Different flight phase captures are not represented as
the same old pixel mask.
