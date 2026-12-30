# v0.42 — Normal-form Alice: overalls and shoes

C (later PS1 recording, exact build number not verified) shows a pale upper
shirt/collar between red hair and blue overalls, thick blue footwear with
a strongly cyan toe accent and light-colored sole. The clearest front
three-quarter view is 730s; 715s shows blue/cyan footwear from the side
during movement; 1332s is a rear view in different lighting. The 1363s
three-quarter view is used as a separate corroborating observation.
Exact seam pattern, hidden surfaces, shoe dimensions and colors under the
original lighting cannot be recovered from these frames.

The previous model used two circular torso tubes and stacked ellipsoids
for shoes. New independent torso is a five-ring, eight-vertex tapered
mesh, pale upper material, blue bib and simple straps. Each shoe has
five eight-point layers, a beveled sole, blue heel, cyan forward band
and light toe/sole accent. The shoe is still attached to the existing
ankle and the torso to the existing bob. They are local visual estimates,
not recovered assets. Hair, head/face textures, Bat, arm/leg joint positions,
physics, collision, hit logic, camera and earlier A/B rig remain unchanged.
No additional VRAM or texture arrays.

The native orbit and strike checks and prior visual/RLE regressions are
retained. The new native render checks measure pale/cyan material regions,
not a similarity percentage. First render inspection caught a reversed
shoe side winding; side winding and front bib orientation were corrected
before final verification. No physical PS1 test.

## Verification
The front footwear material span widened from 35x27 to 41x31 native pixels;
pale pixels in the bounded front ROI rose 65 to 296, blue 392 to 516.
Side pale material rose 78 to 179; rear blue 410 to 684. The front
pale-shirt region rose 118 to 163 pixels. These are local classification
measurements, not fidelity against the source video.

The unchanged hair sway can obstruct the side view of the Bat. Rather
than relaxing prior limits, the controller harness now captures 28
successive side idle updates, checking fixed camera/position/heading and
no overflow each time. The previous material and silhouette thresholds
still have to pass in a representative sampled pose; the head/hair/Bat
source prefix and texture arrays are unchanged. This adds one controller
check, four clothing checks, and retains seven material and three
silhouette checks. Both formats pass 238 controller checks. The independent
clean build matches the EXE exactly. Static end 0x801b9d14 (approximately
280.7 KiB before heap/stack).
