# v0.98 — layered sandy-area rock forms

## Evidence and implementation

The later PS1 evidence C842–850 shows pale lavender-grey angular rock layers and dark rough sides in the first clearing. C876–905 shows darker mossy caps in the later section. Exact original meshes and placement are not available. The independently authored native rock mesh uses irregular rings, conservative visibility and outward face winding, replacing uniform circular moss cylinders. The pale early rock and olive later moss cap use a dedicated 96×64 indexed RGB555 atlas with rough slate sides. The cap reaches the original rectangular collision footprint and retains its exact height. No new collision or hidden route is inferred.

## Verification

- 21 paired early-rock views, all changed (228,794 pixels); 12 paired later-rock views, 11 changed (73,404 pixels). Suppressing the rock renderer in two diagnostic builds proves all changes are restricted to its support; backgrounds, gameplay state and HUDs are preserved.
- An early trial slowed the previous plant route from 120 to 100 updates per 600 VBlanks. Conservative visibility and closed-mesh face culling restored the final 120 updates exactly, without changing collision or materials. Early and late rock routes maintain 150 and 120 updates per 600 VBlanks respectively.
- 256 normal/close orbit updates around the early rocks with zero rejected GPU submissions, peak 44,480 / 114,688 bytes; 24 sampled early/late HUD masks. The previous plant's 256 stress updates and 16 HUD masks and 3,072 prior Area13 updates and 384 HUDs remain verified.
- 240 controller checks per format; independent clean rebuild and historical regression evidence.

This is a local visual and technical study, not original model recovery or full game completion. Physical console testing remains pending. See [native proof](../verification/test-sand-rock-v098.log).
