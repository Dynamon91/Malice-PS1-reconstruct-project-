# v0.41 — C normal-form Alice: compact swept hair silhouette

The primary later PS1 evidence C (exact build unknown) shows clearly different
hair from the elongated outward ribbons of the old recreation. At 730s the
front three-quarter view shows two raised, thick red lobes beside the head;
1308s and 1332s show the dark red swept hair occupying the sides and back,
with compact downward ends. 1363s is a separate three-quarter observation
consistent with the rear-swept shape. Video lighting and compression make
absolute colors and exact hidden geometry uncertain.

Independent geometry: each lock now has six articulated rings of six
vertices, narrow root, raised crown, broad rounded lobe, and slimmer
downward/backward end. The width is reduced relative to the head; roots,
gold ties, blue forehead band, and the sway relation to the existing
animation are retained. Rear scalp and cap are redder and slightly fuller.
The face/blink maps, body and footwear, Bat geometry and materials, movement,
physics, camera, attack timings and older A/B rig are unchanged. This pass
addresses the head silhouette, not the complete proportions or original rig.

## Native comparison

Using the same native orbit checks and a red-pixel classifier in bounded
regions, the rendered red width changes from 115 to 83 pixels at rear and
94 to 70 at front. The side extent changes from 50x69 to 53x61 pixels,
consistent with a less spread, more compact lobe. These are measurements of
the change in our own renderer, not estimates of accuracy to the archived
footage. The classification deliberately excludes the yellow-brown bark
and most muted face/handle colors. See tests/check_alice_hair_frames.py.

237 controller-driven checks per EXE and CUE; three native hair frame checks,
seven retained Bat material/frame checks and all existing health, scene,
dialogue and texture RLE checks. Exact clean rebuild of EXE. Physical
hardware untested. Original geometry, face fringe details, surface
art, pose cycle and complete character proportions still pending.
