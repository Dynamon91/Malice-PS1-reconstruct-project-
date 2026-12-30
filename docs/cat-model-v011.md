# v0.11 — native feline model refinement

Target: later PS1 reference C (6/1/2), not the PS2/Xbox game. Dedicated to
the work of the original Argonaut Games PS1 art, design and programming team.

## Visual evidence
C 375–381 s shows the side silhouette, short front limbs, pointed ears, and
large tail changing shape; F 32/34 s clarifies the pale lavender underside and
irregular dark bands. C 460–470 s provides a separate silhouette check
against a dark background (including C 463 s, not used to set ring sizes).
F is probably a related B presentation, not an independently proven build;
G matches A in every decoded video frame. Neither changes C gameplay/UI.

The v0.10 single taper is replaced with distinct 7-section octagonal tail
and 4-section octagonal torso (88 ring vertices), a closed angular head,
side muzzle, ears and four short articulated paws. Tail rotates in local
space around the base, independently of torso/normal jump flip; Circle
raises it and Square sweeps it. The stripe texture is independently generated
and pale underside widened. Exact original hidden geometry, colors, rig,
animation curves, and tail joint weights unavailable. This is a more
articulated approximation, not an exact recovered model.

## Regressions
Compared v0.10 and v0.11 source before and after the drawing region:
no gameplay/collision/control code changed. Generated texture arrays compared:
24 total, only cat_body_tex changed. No added VRAM allocation.
All 38 normal-input tests pass per EXE and BIN/CUE. Identical route endpoints,
17-pickup availability, scripted pages, 3 mushroom elevations, lily jumps and
pond route. C initial clearing 600/600 game ticks per VBlank, max 401 polys;
witch 300/600, max 1062; pond 300/600, max 811. Same cadence as v0.10, no
packet overflow. Spore observation window 540 VBlanks versus 539 before;
script code unchanged, 1-VBlank observation difference not original timing.
No claim of hardware testing. ELF text 1,023,024, data 2,164, BSS 229,808,
_end 0x8014265c; static headroom ~758 KiB before heap/stack.
