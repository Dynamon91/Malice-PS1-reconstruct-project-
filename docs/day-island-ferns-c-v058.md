# C 6/1/5: island ferns, closer local view and distant fog cut (v0.58)

## Reference and scope

C624–626 shows dark green fern-like tufts with highlighted curled leaves on the floating caps, especially the small rosette to Alice's side in C625. In the landing sequence the near grassy cap and Alice occupy more of the view than in our previous recreation. The open blue field has dark island silhouettes, not the conspicuous unsupported yellow-brown floating tree proxy used in earlier native drafts. Exact original fern placements, mesh dimensions, camera position, map and draw distance remain unknown.

## Independent native correction

Five small non-colliding foliage patches on the four current island tops use folded Gouraud blades, a dark root base and two pairs of tapered side leaflets on close larger fronds. Each estimated position and conservative blade extent lies inside the already-tested circular platform support. The patch close to Alice is a dark rosette; a local ordering bias keeps the nearly coplanar leaves visible instead of losing them behind the large grassy top triangles under the PS1 reverse ordering table. Smaller distant views omit subpixel leaflets. No textures are copied from footage; the pre-existing grass, cap mesh, elevation and collision remain unchanged.

Only the local landed view's full-haze camera distance/height change from 500/630 to 395/500 world units (same logical and visual yaw, existing pitch, unchanged controls). Flight camera and actual release/touchdown timing remain intact. The visual fog draw distance declines smoothly with the existing position-dependent haze field, culling the three old unsupported distant bark proxies when beyond the local draw range; the genuine coastal tree and ordinary shoreline remain untouched. No new topology or object collision is inferred.

## Visual evidence and tests

The measured selected green cap component in a normalized near-island crop is 112×82→142×103 native pixels; C625's 640×480 sample is 305×220 (152.5×110 on a 320×240 scale). Selected red hair / blue shoe vertical extent changes from 59→82 native pixels vs the C625 sample 149/2=74.5. Both projected size measurements move toward the source, not a reconstruction of its camera or a claim that relative mesh proportions match exactly. The top central ROI has 2,729→18 warm brown/yellow pixels, against zero in the selected C625 background; zero distant proxy meshes are submitted in the full-haze orbit. The remaining warm pixels belong to the unchanged near-top panorama.

A separate native diagnostic compilation, with only the fern draw call omitted, used the same actual controller entry route and landing camera. Final main tuft differs in 142 pixels in a 22×15 extent within the selected crop; dark-green pixels 0→11, pale-green pixels 139→192. The final diagnostic variant was independently rebuilt byte-identical (EXE SHA256 f9a08e890129eed3fa6f421f5477533b2ce5aba98575581acfae5c258fee9782). Diagnostic capture is private evidence, not shipped as a playable build. This proves visible low vegetation rather than just submitting hidden triangles.

Actual EXE and CUE controller orbit covers 128 increments, all five patch IDs (union 0x1f), max 142 leaf polygons, zero old far bark proxies, 79 shore-facing and 49 open views, 3 forms, max507 total orbit polys. Native 5,764 scarlet pixels and masks from all eight flyer phases are byte-identical to v0.57. Another 96,000 selected lower coastal pixels across five pre-flight views are exact. Previous 150/600 main benchmark retains max1437 polys and 47-step haze transition max127/4096, flight 74 samples/exact grip and all 32 support edges remain. 240 controller checks per format; historical full-frame checks run unchanged on archived verified frames with documented capture/log root options. No physical PS1 hardware test.

Run `bash tools/test_day_horizon.sh`, then `python tests/check_day_fern_frames.py` (NumPy/Pillow/SciPy). Optional native prior baseline and no-fern capture paths verify recorded before/after hashes. Public data contains numeric samples and native hashes only. The reconstructed models and camera remain estimates.
