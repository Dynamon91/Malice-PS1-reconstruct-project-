# Compact feline front assembly and camera framing (v0.61)

## Evidence

C 375–381 / 460–470 s remains the later PS1 reference. Supplementary J
32, 34–35 and 37 s show a relatively compact front body, flared pale inner
ears and green eyes, with the much larger striped tail behind. The exact
model, hidden surfaces, pose and camera parameters remain unknown. J is
corroborating PS1 footage, not proven to be the same build.

The previous torso descended from a long narrow neck between the tail and
head; the ears looked nearly edge-on. The four torso rings are now closer
together, the cranial assembly is shifted 55 local units toward the tail
junction and widened 9/8, and the short paws are repositioned/shortened.
The existing muzzle, facial UVs and texture are retained relative to the
head. Each closed ear has a red outer rim, pale subdivided triangular inner
front and red outer back planes. Subdivision avoids an initially reproduced
occlusion of an overlapping pale decal in the PS1 ordering table.

All tail vertices, material and articulation remain as v0.60, apart from
normal depth occlusion at the compact joint. No physics, input or collision
is changed. At the previous fixed camera, eight intermediate native
captures in both formats show 11,775 pixel changes limited to the head/body
regions; the outside, including the brush, is exact. Two side lengths move
from 150 to 130 and 148 to 130 native pixels, with the tail endpoint retained.
The frontal pale-ear windows change from 8 to 58 and 2 to 59 pixels.
These are directional native appearance checks, not a percent similarity to
the original; proportions and hidden geometry remain approximate.

## Actual clipping error and camera correction

The normal cat camera inherited a shallow humanoid pitch, cutting off
the brush or muzzle in rear/front orbit and during jump/flip. A new
cat-specific pitch (fixed-point cos/sin 2720/3062; approximately 48°)
frames the model from above. Normal distance/height remain 447/570;
close-up uses 405/515, remaining closer without clipping the flip.
The requested view yaw remains the same control basis. The fixed C
reference-comparison pose (R2), nest and witch scripted camera overrides
are untouched.

A native normal-input harness samples 8 orbit views at each of normal and
zoom, then 6 actual samples each for flip, startle and swipe per zoom:
52 poses per format. In the previous build, 31 of these rendered model-color
regions touch a vertical screen edge. In the new build, none do; the
tested model-marker extents are x67..249, y20..209 within 320×240.
EXE and CUE are pixel-identical for every paired capture. All 52
controller simulation roots, headings, yaw, jump phase and action counts
match the previous build. This covers the sampled poses, not every possible
world position or original camera function. Two rejected camera candidates
clipped the zoomed flip/startle near the upper edge; the final fixed zoom
was widened and retested rather than accepting those regressions.

The v0.60 texture-reentry fix remains tested by replay from 6/1/5 back
to 6/1/2 at matching idle phase. No reference footage pixels are used as
textures. See `tools/test_cat_frame.sh`, `tools/test_cat_model.sh`,
and `tests/check_cat_framing.py` with the preserved baseline and
fixed-camera geometry captures.

## Performance and capture validation

The first correctly framed build reduced two measured update-rate benchmarks
(the first forest route and pond). A conservative native fast path skips only
redundant model near-plane clipping when the rotation-center depth is at
least 470 units (the model is bounded within 345); otherwise the original
clip path remains. A vertical frustum check rejects only whole 384×384
ground blocks outside a viewport plane with a rounding margin. All 64
native captures per format (52 framing, eight model angles, four replay)
are pixel-identical to the unoptimized, correctly framed candidate. The
first forest and pond benchmarks return to the v0.60 rates of 600 and
300 updates per 600 VBlanks; the witch remains at 300, without overflow.

The existing day-model inspection harness also needed a capture-only
correction: the open-eye screenshot had landed at the video/trace phase
boundary after the changed cat route timing. The pose sampler now avoids
the blink boundary while requiring the same hair and open-eye state.
The earlier eye visibility thresholds are unchanged.
