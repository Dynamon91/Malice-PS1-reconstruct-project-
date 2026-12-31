# C 6/1/5 foreground terrain clipping (v0.51)

Independent PS1 reconstruction. C refers to the later user-supplied PS1 recording. The original source, camera and renderer algorithms are not recovered. This corrects a reproduced renderer defect in our independent build, not a claim about the original game.

## Reproduction and diagnosis

The near-trunk v0.50 zoom (player -165,0,611; actual camera eye 199,-360,501, angle 3264) shows a triangular blue/cyan gap along the bottom of the screen. It is not a real water boundary: unprojecting all 14,400 pixel rays in the lower 45 rows onto the established grassy bank plane places each inside its collision/layout rows, with a minimum side margin of about 491 world units.

The existing renderer rejected a whole triangle when one vertex was too near the camera. A near-plane-only candidate did not fix the displayed hole: clipped triangles can still project to spans exceeding the primitive's raster limits. For example, an affected grid region contains a vertex at depth about 56; after clipping its visible polygon has projected y coordinates about 198–781, an oversized vertical span.

## Implementation

- Clip crossing land polygons against a 112-unit near plane using fixed-point outside-to-inside edge interpolation. Preserve world position, UV and three independent Gouraud RGB channels, then triangulate.
- For oversized projected triangles, recover the unsaturated projected coordinates only where the GTE clamps them and clip to the 320×240 draw rectangle with affine UV and RGB interpolation. Preserve the triangle's ordering-table depth bucket. A one-pixel conservative guard on viewport-clipped land polygons eliminates six residual blue seam pixels created by integer raster rounding; ordinary triangle vertices, materials and water remain unchanged.
- Apply the new clipping path only to the established grassy bank surface (ground pass 2). Water, flared roots, side banks and other renderer paths use their prior direct packet emission. Broader initial clipping candidates reduced the 600-VBlank benchmark or failed a pre-existing route check; they were rejected. No blanket recolouring or added geometry.
- No changes to camera, movement, collision, original material bytes, character meshes or animation.

## Verification method

The separate controller-only camera route captures initial approach, full 128-increment orbit, zoom and departure in both formats. The harness asserts that land triangles cross the near plane, oversized screen triangles are clipped, and visible clipped output is emitted. The pixel test independently reconstructs the floor rays from the trace, requires zero false blue pixels in the known interior ground ROI (previously 2,502), and checks the SHA-256 of an actual 6,400-pixel water crop after departure against v0.50. It also requires no slowdown relative to the prior daylight benchmark and no packet overflow. The archived v0.50 zooms reproduce the defect exactly.

## Verified final result
- Both EXE and BIN/CUE: 16 land triangles cross the near plane at the zoom, three visible clipped triangles are emitted and four oversized screen triangles take the viewport path. The lower-screen false blue pixels are 2,502 → 0. The independent 6,400-pixel real-water crop remains byte-identical.
- Final targeted path retains 150 updates per 600 emulated VBlanks, max 1,473 polygons, zero packet overflows, matching v0.50. The 128-increment camera orbit, zoom and departure are unchanged.
- 240 controller regression checks per format; all earlier model, palette, scene, health and RLE checks retained, including exact five prior pose masks. PCSX-ReARMed r26 e18c574 HLE.
- Static end `0x801c2844`, about 245.9 KiB before heap/stack. Clean recompiled EXE and CUE byte-identical; 767 disc sectors match except ISO recording timestamps and associated EDC/ECC in 16/22. No physical PS1 test.
