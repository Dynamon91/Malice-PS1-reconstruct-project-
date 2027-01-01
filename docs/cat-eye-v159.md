# v0.159 — elongated green feline eyes

## Evidence and scope

Re-examination of user-supplied later PS1 recording C at 460.75 and 462.00 seconds shows a prominent tall green iris enclosed by a dark oval socket, pale surrounding cheeks, narrow bright highlight and a tapered red crown. Selected local green-color regions in those two 640×480 images measure 10×22 and 13×21 pixels. Their camera and pose are not the same as the native comparison cameras.

The independently authored 64×64 RGB555 face material changes the eye and nearby pale cheek regions: taller, more oval sockets; more vertical dark pupils and green highlights; higher pale lateral boundary where the source shows it. Exactly 1,253 of 4,096 words change, confined to rows 10–45; every pixel remains opaque. The face generator regenerates the entire checked-in atlas header from the previous one, and all other arrays, forehead outside those changes, head geometry, UVs, rig, tail, gameplay and collision code remain unchanged. No captured pixels were copied to native art.

Matched native three-quarter green-eye regions increase height/width from 5/11 to 7/9 and 5/10 to 7/9; frontal individual eye regions from 6/10 to 8/8 and 7/10 to 8/8. Two side-view green counts increase 7→10 and 7→9 at the same bounds. These are local directional measurements, not a reconstruction fidelity score, and the original face topology is unknown.

## Actual verification

Both native formats pass all 240 controls. Of 106 paired native orbit/action/pond images per format, 56 differ; all 2,981 changed pixels fall within the actual separately rendered opaque face-only GPU marker. All 106 state/poly records and EXE/CUE views match. Cat→day→cat re-entry produces byte-identical before/after captures within each build; 116 face-only differences at the matched re-entry pose, and the normal forest replay remains exact. All 64 previous day foliage/foe views and 512 records per format and five measured performance benchmarks remain exact. The 320 fresh controller-suite images contain 11 inspected face-local changes (492 pixels) and 309 byte-identical images.

Clean EXE/CUE byte-identical; 838 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f4e80 leaves a 45,424-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [native proof](../verification/test-cat-eye-v159.log), [independent face material generator](../tools/make_cat_face.py), and [proof checker](../tests/check_cat_eye_material.py).
