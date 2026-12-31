# v0.106 — witch silhouette and articulated model

Later PS1 reference C350/375/377/379 shows a tall gold/indigo tapering coiffure with a separate offset bun and dark ridges, a dark blue coat, wide shoulders, flared sleeves and long pale bent fingers. The source footage does not establish exact original geometry, proportions, rig or animation timing.

The independent native model refines the hair rings and dark vertex bands, the face/chin and body silhouette, the broad sleeves, pale palm and articulated fingers. Existing gesture phase, dialogue root, collision, controls, environment and the playable feline/human models are unchanged. No source pixels or original game files are included in this new model.

## Actual verification

- 44 paired native images per format (12 free-play and 32 dialogue idle), 40,222 pixel changes restricted to observed model support. Distinct model-off diagnostics use matched absolute update phases; all neutral images and underlying game state are identical.
- The ordinary dialogue benchmark retains 300 updates per 600 VBlanks, with no overflow. Previous 5,632 stress records and 39 current human model poses remain exact per format.
- All 240 actual controller checks per format pass; unrelated images and clean native EXE/CUE rebuild are verified.

See [native proof](../verification/test-witch-silhouette-v106.log). This is still a partial PS1 reconstruction; no original prototype ROM or physical-console test.
