# v0.158 — elongated feline brush silhouette

## Source study and geometry

User-supplied later PS1 recording C at 375–381, 447.60 and 460–463 seconds shows a large red/black brush with a long gradual taper, a slim overhead outline and a curved rounded side silhouette. The brush really is oversized relative to the small feline head; it should not be replaced by an ordinary cat tail. The previous native cross-section was overly broad when seen from above and produced a stiff triangular side silhouette.

The new independent seven-ring rest mesh reduces the transverse maximum radius from 85 to 57 local units, redistributes the thickness and bends the cross-section planes halfway toward the inferred centerline normal. Precomputed fixed-point vertices replace per-frame rest-ring calculations. The final root ring, rig, gait, swing/flip controls, materials, UVs, head, body, paws, collision and camera logic remain intact. No reference pixels were copied to native art. Exact original topology and hidden surfaces remain unknown.

One local source crop (C447.60, 640×480, x295..364/y329..448) gives a red/dark brush bounding aspect of 48/117 = 0.410 using the documented threshold in the test. Actual native marker measurements of two rear-view pond poses change 69/89 → 46/89 (0.775 → 0.517) and 70/88 → 48/85 (0.795 → 0.565). The cameras and poses are not identical; this is a directional silhouette measurement, not an original-game accuracy score.

## Native verification

All 56 rest-ring vertices and the cap are deterministically generated; the established root is exact, corresponding longitudinal vertex order is retained, and a conservative articulated bound of 333.88 units remains below 345. There are 106 paired native orbit, normal/zoom action and pond poses per EXE/CUE. All 246,976 changed pixels fall inside the union of separately rendered old/new GPU tail-only marker masks. Neither brush marker touches any viewport edge in those sampled normal views. The 106 tagged simulation records match exactly except 51 polygon-work samples; both game formats have identical images. All 240 control checks pass per format, 64 previous day foliage/foe images and 512 records per format are exact. The previous blocked-cat gait, boundary, jump and retreat state records remain exact. Five measured update rates are retained (200/600/300/300/120 per 600 VBlanks), no overflow. The 320 fresh full controller-suite images contain 32 inspected cat-tail-local changes (75,680 pixels) and 288 byte-identical images; the old fixed reference-comparison camera is separate from the sampled normal views.

Clean EXE/CUE byte-identical; 838 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f4e80 leaves a 45,424-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [native proof](../verification/test-cat-brush-v158.log), [deterministic mesh authoring](../tools/make_cat_tail_mesh.py), and [proof checker](../tests/check_cat_brush_geometry.py).
