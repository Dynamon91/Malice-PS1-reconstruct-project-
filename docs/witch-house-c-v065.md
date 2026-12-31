# C 6/1/2 witch house, v0.65

The late PS1 reference C at 330/350/375/400 seconds shows a warm
irregular stone facade, tapered luminous windows, a blue sweeping
roof with an upturned right tip, a pointed over-door cap, hanging
yellow lanterns, and thick curved dark-green woodland roots. The
older alternate source is corroboration only. The exact rear
architecture, mesh, UVs and colors are unknown.

The native scene now uses independently authored 64×64 RGB555
rounded staggered masonry and 64×32 blue roof tile material, with
local warm falloff on the facade, a pointed separate lintel, broader
skewed pane geometry, and a nine-strip roof with upturned tip.
Five tapered lantern cages use camera-facing yellow glass planes,
a visible suspension and separate brass cap/base. The two curved
support trunks use thirteen precomputed octagonal rings, native cat
bark in its correct VRAM UV region, local dark green lighting, and
six low root buttresses. These are estimated geometries, not the
original model. Existing house and trunk collision centers/radii,
dialogue camera overrides, foliage, pickup triggers, controls and
witch actor are not modified.

The first candidate accidentally addressed the wrong bark V
coordinate and ran at 200 updates per 600 VBlanks. The UV range
is now correctly 64–127 on the cat bark page. Camera-facing cage
and ring submission eliminates hidden planes and restores the
v0.64 300/600 witch update rate. Maximum 1,291 submitted polygons
and zero overflow in the tested route. The initial false texture
and slow build were never published.

Six measured local C350 color samples improve in Euclidean RGB
mean distance (source and native angles differ; no pixel alignment):
warm masonry 17.32→11.33, lower stone 44.87→20.35, left root
14.87→6.71, right root 11.57→4.42, roof 42.64→12.25, yellow
lantern 40.56→9.29. Root and roof coverage increase in selected
regions; the lamp sample grows from 63 to 153 selected native
pixels. This is local evidence, not a percent-complete claim.

Both formats preserve all seven sampled pose/state/phase records
and ten actual camera ray records. The nine doorway shots retain
21,984 previously visible actor marker pixels exactly per format.
Four lower dialogue regions and approach pixels below y=58
remain exact. Earlier 76 cat/forest captures per format remain
identical. All 16 current witch-path views match across EXE/CUE.
Only the two house atlas arrays differ, and all 24 arrays were
independently regenerated exactly. The source footage is kept
private; only numeric samples and new authored assets are public.

Remaining work includes closer source-matched dialogue camera
composition, witch character proportions and gestures, and unseen
architecture details that cannot be confidently recovered.

Current later-area regression: all 26 daylight horizon/flight
captures per format are also pixel-identical to v0.64, including
the earlier exact fern and flyer timing samples. Native full route
240 checks per format pass. Independent rebuild produced identical
EXE/CUE and 802 BIN sectors with only PVD/directory timestamp
metadata (and dependent EDC/ECC) differences in sectors 16 and 22.
