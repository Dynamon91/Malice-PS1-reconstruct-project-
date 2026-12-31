# C 6/1/5: articulated flying creature and rider (v0.57)

## Reference and scope

C613–623 shows an elongated gold head with a small red crest and dark antenna-like detail, a thin curved neck, a pointed scarlet torso, narrow dark red segmented appendages that extend or fold through the flap, and a striped red/gold lower grip. Alice hangs beneath, legs forward and bent, with the Bat hanging down from the other hand. The species, exact rig, hidden geometry, source textures, camera headings and flight animation curves are not known. This is a separate native visual interpretation, not recovered source mesh or a new gameplay mechanism.

## Native model

The old symmetric diamond and two broad wing triangles are replaced by three asymmetric six-sided closed forms (torso, larger gold head, striped grip), a bowed neck, small orange beak, crest/antenna detail, short lateral appendages and narrow three-segment wings with phase-lagged shoulder/elbow/wrist hinges and forked detail. The 64×32 independent RGB555 material is generated at stage load in shared scratch; four 16×32 strips are scarlet body, burgundy wings, mottled gold head, striped grip. Native FNV b85f9dfc. VRAM x896–959/y160–191 (adjacent to the earlier cyan form fade and nest atlas; no overlap); no new static image data. Close-flight and small stationary invitation use the same silhouette and phase model, with lighter invitation detail.

The rider uses a visual-only -768 heading offset from the requested flight heading, so the profile, bent legs, raised left hand and downward Bat are visible in the recreation. The existing model scale is retained. The scaled left wrist (-22,-230,15) relative to Alice matches the lower grip (-22,100,15) relative to the flyer center (player.y-330) exactly, including their common rotation. Right hand grips the Bat separately. The actual ride trajectory, logical heading, input lock, invitation, release at tick 540 and touchdown at 600 remain unchanged. No other character pose or mesh is altered.

## Native performance and tests

Higher-detail candidates were rejected for dropping the established cap benchmark from 150 to 120 updates per 600 VBlanks or reducing distinct local fog transition updates. Compact six-sided closed meshes, view-facing narrow struts, early face rejection, reduced stationary detail and the existing raw projection route (only while a distant rider camera center is >600 units from Alice, far beyond the model envelope; scene scale/mode restored immediately after draw) retain 150/600 and 47 monotone fog updates with maximum step 127/4096. Main max 1437 polygons, flight max1215, no overflow. The native flyer itself submits at most 52 polygons.

Both formats record 74 distinct update samples across eight phase bins: tip y -292..236, span 8..568, both wings submitted, exact grip contact. Eight actual native screenshots have distinct red wing masks. In five comparable invitation/flight/touchdown shots, the unaffected outer 198,000 backdrop pixels are exact. Previous v0.56 exact haze checks and earlier historical tests remain executable against their verified archived native captures; current foreground changes are intentionally different. The current local haze transition and 79 shore / 49 open orbit views remain intact. All 240 prior controller assertions per format and unrelated native visual/RLE regressions are retained.

A small C618.5 gold head sample is 23×28 pixels, median RGB(188,100,4); perspective differs from the native views. The native selected largest gold component changes 17×15→16×19 at catch and 18×17→17×20 in the island flight, closer to that sampled aspect. Native distinct shades increase 5→52 and 7→51, palette L1 98→69 and 115→57 respectively. In early flight the component changes 17×15→16×18, shades4→58, palette L1 98→73. These are local appearance metrics, not whole-game similarity or original source reconstruction percentage.

Run `bash tools/test_day_horizon.sh` and `python tests/check_day_flyer_frames.py` (NumPy/Pillow/SciPy). Optional archive argument checks actual previous native frames; numeric manifests contain no private video pixels. Original hardware test remains pending.
