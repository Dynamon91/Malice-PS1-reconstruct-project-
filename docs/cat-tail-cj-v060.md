# Feline brush tail and scene-entry VRAM correction (v0.60)

## Evidence and geometry

Primary later PS1 evidence C 375–381 / 460–470 s shows a broad, curved,
striped tail which can be lifted through the cat's jump/flip. Supplementary
J 34–35 s is a closer side view with a blunt low end, raised arch, jagged
red-to-pale underside and separate dark tapering bands. Exact build ID, mesh,
camera and hidden cross-sections are not recovered. J is corroborating PS1
evidence rather than an interchangeable build.

The seven octagonal tail rings retain the previous local joint, gait, sweep,
startle and whole-body flip. Their centers and radii now sculpt a lower
blunt end and higher arch, with a tapered junction. A separate hand-authored
64×64 RGB555 material uses five detached tapering dark bands, scarlet crown,
irregular pale lavender underside and a pale end. The previous body and face
arrays are unchanged. The tail material uses 3,066 losslessly packed words
and the existing upload scratch; its VRAM rectangle (960,192,64,64) is disjoint
from the cat's earlier body, face, nest, ground and dialogue tiles.

Eight matched pad-driven native orbits preserve all outside-tail pixels,
including the established head, and exact player roots, headings, simulation
ticks and requested yaw. 26,479 pixels change within the eight tail regions.
In two lateral views, the median colored lower contour at the tip minus
middle changes from −4 to +8 and −18 to +6 pixels (positive means the middle
is raised). This is a directional native shape check, not an original-game
accuracy score; the supplied camera/pose are unknown. The source's more
pronounced silhouette, close neck, ear detail and front framing remain
approximate.

## Reproduced texture error and correction

A normal-input transition from 6/1/2 to 6/1/5 and back exposed a defect:
the day scene reuses the cat body and face VRAM pages and the forest's bark
and pod pages for daylight textures and horizon. They had been uploaded only
at boot. On returning, the cat had a dark body and blue face, and the trees
sampled unrelated textures. Returning to the A study after daylight produced
bright multicolored trunks and a corrupted pod.

The cat now restores body, face, new tail and shared forest materials on every
area entry. A forest entry restores shared bark/pod/HUD before rendering.
The day area continues to upload its own assets. No collision, input, camera
or local trajectory change.

Actual-pad replay captures in both EXE and BIN/CUE:
- Cat after daylight: 5,280 changed pixels in v0.59; **0** after correction
  when captured at matching idle phase and position (all 76,800 pixels exact).
- A study after daylight: 18,353 differences in v0.59, 921 after correction.
  These 921 are confined to the two legitimate animation windows (Alice hair
  and distant moving blue creatures); all other pixels, including trunk/pod,
  are exact. Matching before/after roots and polygon counts are verified.

`bash tools/test_cat_model.sh`, `bash tools/test_cat_replay.sh`,
`python tests/check_cat_tail_frames.py <v0.59 capture directory>` run both
new and historical native comparisons. The C decoder verifies all 4,096
authored RGB555 tail pixels, SHA256
`3a0ae9fc37703d692766fd648002c7a433ea09976f43b02fb060f453a5d1ccdc`.
No captured reference pixels are incorporated into textures.
