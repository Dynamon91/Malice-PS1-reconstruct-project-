# v0.283 — Alice: distinct lower iris reflection and tapered lower eyelash

Supplied PS1 images 10/11 and C730.0–730.2 show a prominent pale upper eye reflection and a separate smaller lower reflection against the dark pupil and emerald iris. The v0.282 reconstruction displayed one dominant glint and a nearly uniform dark lower pupil. Retained existing low-poly head, UV coordinates, silhouette and open/half/closed timing while independently authoring the lower RGB555 iris gradient, secondary pale catchlight and softer tapered lower lash corners. No original texture or image pixels are directly used. Two controlled variants share the same 103 open and 82 partial-lid texels. The stronger second variant renders a pale lower reflection in 99 actual fixed-root poses at nine angles (220 pixels newly pale in formerly dark locations), versus 88 poses at eight angles (110 pixels) for the first trial. The native crops are not exact source camera matches; these counts verify visibility of the authored detail, not a percent of fidelity.

PASS closed and bat words exact; 103 open and 82 intermediate local RGB555 words modified; marker support both trials exact; strip FNV-1a fdf2519c
PASS full 252 actual native records equal
PASS full 322 views / format; 78 changed; 2081 pixels all within actual eye marker union; EXE / CUE exact
PASS phase 226 actual native records equal
PASS phase 224 views / format; 121 changed; 5664 pixels all within actual eye marker union; EXE / CUE exact
Trial 1 pale lower reflection in 88 poses, 110 pixels, 8 angles
Trial 2 pale lower reflection in 99 poses, 220 pixels, 9 angles
PASS exe: two actual 2048-word strip readbacks, both neighboring rectangles 6144 words exact, 4096 open and 4096 closed words exact per readback
PASS cue: two actual 2048-word strip readbacks, both neighboring rectangles 6144 words exact, 4096 open and 4096 closed words exact per readback
exe PASS actual endurance state exact; last record: PASS STRESS seed 123456789 14 area entries incl re-entry, 18836 actual updates, 61182 requested VBlanks, 18848 video frames, peakbytes 70712 maxpoly 1654 no GPU errors or watchdog timeout
cue PASS actual endurance state exact; last record: PASS STRESS seed 123456789 14 area entries incl re-entry, 18836 actual updates, 61182 requested VBlanks, 18848 video frames, peakbytes 70712 maxpoly 1654 no GPU errors or watchdog timeout


Reproduce the selected RGB555 model from v0.282 via tools/make_eye_reflection_v283.py CHECKOUT 2; run tools/test_eye_reflection_v283.sh. Closed texture, other components, gameplay, camera and collision remain unchanged. No physical PS1 hardware tested.
