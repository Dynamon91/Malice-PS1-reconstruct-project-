# v0.99 — human Alice model and equal-pose study

The user requested greater character/design fidelity based on the surviving PS1 footage and their supplied stills. The visible cues are broad, angular swept red locks, small golden ties, a narrower curved blue headband, sculpted cheek volume, tall green eyes and blue flared trouser cuffs. C730, C1308, C1332 and C1348 are later PS1 evidence; close user-10/11 stills corroborate several features but their exact build remains unknown. Angles, pose and lighting vary. Nothing here recovers the original meshes, UVs or texture pixels.

The independent native model refines the cheek/jaw and nose profile, reshapes the two locks into wider, deeper angular lobes, narrows the band, redraws the open and blink eye patterns and widens the lower trouser cuff while retaining joint positions, ground contact and the Bat grip. The shared body is used in five documented areas; the head is also used directly by the wing rider in 6/1/1. Cat and earlier A/B mode are independent. The Bat geometry/material and environment code remain unchanged.

## Verification

A separate controller-only capture mode reaches the established Area5 study and records eight 45-degree camera angles at the same idle hair phase, no blink, fixed root and heading. The native red-lock span increases from 91 to 113 pixels in the rear view and 77 to 95 in the frontal view. In eight matched views, 25,315 pixels change exclusively within the character-render support measured with separate diagnostic builds. No background or HUD change in these views. These measurements describe the independent native renders, not a percent similarity to the historical images.

The 240 controller checks per format include the normal idle and swing, native movement and camera, riding and jumping, wing rider and unarmed sandy/fiery routes. Earlier stress tests and benchmark update counts are retained with zero rejected GPU submissions. The former model's historical acceptance checks are rerun unchanged on its preserved native evidence and source; new model acceptance is evaluated separately rather than pretending its deliberately changed silhouette is pixel-identical.

See [native proof](../verification/test-human-model-v099.log). Further proportion, clothing, hair, lighting and animation corrections remain. No original ROM or physical-console test.
