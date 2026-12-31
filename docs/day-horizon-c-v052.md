# C 6/1/5 distant skyline (v0.52)

Independent native PS1 reconstruction. C refers to the later user-supplied PS1 recording. The original source, exact map, terrain mesh and skyline coordinates are not recovered. No PS2/Xbox material, reference frame pixels or original texture bytes are used.

## Observed visual motifs and rendering

C605 and C610 show an irregular skyline of pointed brown/olive spires and broad cylindrical tree-like pillars with green caps in a blue haze. C730 also shows those forms behind Alice and clustered cyan-white clouds. Their positions vary as the camera moves. The v0.51 reconstruction had a generic cloudy blue sky and empty distant bands in the island views.

An independent periodic painted panorama approximates the motifs. It is not a claim that the original renderer used a panorama. There are nine deliberately varied green-topped warm trunks, 25 muted distant spires and 23 nearer irregular leaning forms, with low blue-green ridges and period-scale cloud and haze shading. The visual placement and distance are approximate. No new traversable geometry, collision or pickups are asserted.

The 512×64 texture is indexed with a 256-entry RGB555 CLUT. Two 256-texel 8bpp pages occupy VRAM x640..895/y0..63, the CLUT x640..895/y128 (clear of the dialogue rows beginning y168). Each packed-word page is losslessly RLE decoded through the existing scratch upload surface; 12,022 stored words instead of 16,384, saving 8,724 bytes versus raw indices. The lowest texel row joins the native blue clear colour. The visible 112-texel sector follows the actual visual camera yaw; one or two far ordering-table textured quads cover the viewport with no topology changes. Existing water, ground, root, Alice model and other texture bytes remain unchanged.

## Measurements (not original-game similarity)

The source and native views differ in pose/projection. Selected warm pixels in the C605 normalized 320×240 frame, window (3,85,155,150), have RGB median (61,30,19); the native island's right skyline window (220,30,320,110) previously had zero warm pixels and now has 1,355 with median (74,32,16). The L1 palette distance is 18. Selected pale cloud pixels in C730 window (70,0,240,38) have median (120,208,242); the native upper sky window (80,0,320,30) has 1,532 pale cloud pixels with median (139,234,246), L1 distance 49. These limited palette and motif checks do not measure the whole scene. The native skyline remains more regular and simplified than the source.

The existing hard diagonal limit of the distant water grid is still visible from some island angles. This is separate from the corrected v0.51 foreground terrain gap. The next refinement should blend/extend the far water without changing the exact near-water crop or gameplay.

## Verification
- Each native EXE and BIN/CUE: 128 actual controller orbit increments, exactly one full wrap, two page crossings and 54 split-page views. Position, gems, collision and input yaw preserved. After a normal controller pulse and settle at original yaw 512/offset 8, 15,200 selected sky/skyline pixels are byte-identical to the initial view. Selected windows around the two page seams remain clear, and RLE-decoded native RGB555 image hash matches the generated independent asset.
- Prior exact five character pose masks, ground palettes, camera 128-increment route, and v0.51 terrain clipping (2,502 false blues to zero; real water crop 6,400 pixels exact) all pass. The skyline adds five disconnected warm background pixels in the root inspection rectangle: the actual foreground connected root component is now verified by exact v0.51 mask SHA, and the previous v0.49/v0.51 ratio checks remain available and pass against their archived frames.
- All 240 controller regression checks per format; daylight benchmark unchanged at 150 updates/600 VBlanks, max 1,473 polygons, zero packet overflows. PCSX-ReARMed r26 e18c574 HLE. Static end `0x801c8afc`, approximately 221.3 KiB headroom before heap/stack. Clean EXE/CUE byte-identical; 780 disc sectors match except ISO recording times and dependent EDC/ECC at 16/22. No physical PS1 test.
