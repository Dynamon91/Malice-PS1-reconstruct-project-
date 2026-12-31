# v0.46 — Normal-form Alice: facial profile and angular UV continuity

Visual authenticity takes priority over new animation. In C 730s and the
close user-10/11 PS1 stills, the large green eye remains visible at
a lateral / three-quarter angle. The previous native 90-degree view
compressed the visible iris to a narrow strip: the texture was mapped
by planar X position instead of across the head surface. The source
still exact camera and pose remain unknown.

The independent cranial shell now uses eight sixteen-vertex rings
(previously twelve vertices per ring), a fuller forward cheek/lower
jaw and a small modeled nose ridge. Both open and closed face maps
use an angular arc across 225 degrees, from one temple to the other,
so the near eye remains visible as the camera moves around. Narrower
temple locks sit behind the projected eye surface, and side-dependent
texture modulation provides a restrained shaded cheek. The continuous
blue band, hair atlas, face/blink maps, body, clothes, shoe, Bat,
joint locations, physics, and A/B mode are unchanged. No source pixels,
original geometry or original lighting parameters have been recovered.

## Verification
In bounded native face ROIs (excluding dark green background), visible
green-class pixels in the projected near eye increase from 8 to 55 at
the side view and 48 to 91 at the front three-quarter view. The side
span increases from 3x8 to 10x13 pixels. The frontal green-class
coverage remains comparable (83 to 81), with both eyes present.
These measurements demonstrate projection improvement, not image
similarity to the surviving prototype. The previously added native
45-degree views remain in normal controller testing. Three new
profile checks and all prior 27 model checks pass; 240 controller
checks per EXE/CUE and all existing scene, health, dialog and asset
RLE tests pass. Neither expression map has changed; clean executable
rebuild exact. Static end 0x801bed18 (approximately 260.7 KiB before
heap/stack). No physical console test.

The observed portrait still differs in pigtail silhouette and
cheek/face shape, current skin palette and lighting, pose, limbs
and environmental materials. This is a more accurate candidate,
not the final or an exact recreation. Continue visual calibration.
