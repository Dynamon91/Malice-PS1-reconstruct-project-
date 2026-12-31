# Incremental build and disc-pair reliability

The v0.117 explicit header dependency list omitted cat_crown_texture.h. This could leave an incremental output stale after a crown-only edit; it does not establish a problem in the verified clean downloads. The make target also tracked only BIN, not the CUE output.

From v0.118, all native scene/texture headers are prerequisites of the one translation unit, and the BIN/CUE pair is a GNU Make 4.3+ grouped target. A scratch v0.117 clean build, a crown-header timestamp-only change and deletion of only the CUE exercised the repair. The header change triggered recompilation, and the missing CUE regenerated both outputs. The executable and CUE remained byte-identical; 818 disc sectors matched apart from generated timestamp fields and dependent EDC/ECC. See [verification](../verification/build-graph-v118.log). The repair does not alter game code or assets.
