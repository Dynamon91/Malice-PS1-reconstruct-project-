# v0.101 — local illumination on the shared human Alice model

Later PS1 reference C1308/C1332/C1348 shows the character and Bat receiving cool blue/green surroundings, muted dark red hair and cobalt/cyan clothing. C1504–1548 shows the character moving between warm pools and deep green shadows in the lunar corridor; the fiery area has warm and carmine local casts. Exact original light maps, source materials and exposure are not known, and perspectives differ. This is a new native approximation, not the original lighting data.

The three scene renderers use their existing local illuminance fields to modulate **only the human character's emitted polygons**. The PS1 packet postprocessor checks available header bytes, DMA length and F3/FT3 packet type before changing RGB bytes; no UV, command, OT linkage, vertex position, or other packet is changed. The damage flash retains its existing colours. Daylight, sandy areas, wing rider, feline and earlier A/B mode are unchanged. The environment models themselves are unchanged.

The experimental per-triangle light path caused a real update-rate regression on an unlit route (120 to 100 updates per 600 VBlanks). It was rejected. The final bounded model-packet postprocess restores the earlier rate without adding per-triangle overhead to unlit scenes.

## Actual verification

- 320 paired native BIN/CUE full-suite views, with 82 changed actor-lit views and 238 unchanged. The diagnostic light-disabled build is identical to the former build for all 320. Separately suppressing the actor identifies the visible model support: 322,334 changed pixels are confined to that support including 32 immediately adjacent pixels where previous model and background colour coincided. HUDs are unchanged.
- Three manually selected later PS1 red-class hair crops give native median color distance 418 → 173, relative to their local reference samples. This is a limited color calibration across differing poses, not a percent similarity to the historical game.
- 240 controller checks per format; 3,584 matched stress updates with zero rejected GPU submissions; previous benchmark update counts retained, including the unlit sandy route. Guarded packet implementation renders identically to the tested preceding implementation.
- All historical source and visual checks preserved, native independent clean build exact.

See [native proof](../verification/test-actor-light-v101.log). More scene materials, character proportions, animation, and visual fidelity remain. No original ROM or physical-console test.
