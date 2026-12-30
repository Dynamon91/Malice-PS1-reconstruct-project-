# H and I — user-supplied V1 and V2 title/demo teasers

H filename: Malice PS1 Unreleased Prototype v1  Title Screen and Demo Mode Teaser.mp4.
Library [private reference omitted], 23,702,985 bytes;
1280x720, 60000/1001 fps, 5098 encoded frames, 85.051633 s.
SHA-256 46ebd72c181ff7607286ef474c57f4ed98dbb246768cbf734e6a9b11e531d4be.

I filename: Malice PS1 Unreleased Prototype v2 Title Screen and Demo Mode Teaser.mp4.
Library [private reference omitted], 24,454,907 bytes;
1280x720, 60000/1001 fps, 4525 encoded frames, 75.492083 s.
SHA-256 6087507584fba771384148157847d5d7589bb8e2a3a8b5e6f0325c2441451d59.
Visual-only; 3s overview and 0.5s transition samples, exact-time stills at
V1 31, 63.5, 64.5 s; V2 24, 50, 50.5, 51, 51.5, 54.5, 55 s.
Game crop x171..1107 (936x720); PtoPOnline watermark and intro external.
PlayStation boot logo system screen is not game content; do not reproduce
the platform ROM/BIOS. No source audio extracted or reused.

## Distinct evidence
V1: approx 26–50 s title (first clearly lit 26.5s), animated icy Malice
logo over blue/dark woodland ground, cyan water, oversized magenta/purple
mushrooms, torches and Alice in motion. New Game is bright; Load Game
and Options are dim at the lower right. No evidence that the latter
two are functional. After black transition, demo of similar woodland
scene (about 58–82 s); blinking Demo Mode near bottom center (63.5 and 64.5
visible, 63 and 65 absent). Earlier build only.

V2: approx 17–41 s title (17.5 clearly lit), icy Malice logo, *only*
New Game lower right. Water/stone stage with columns, slabs, carved
ornament, narrow connectors, waterfalls, yellow collectibles, a wooden
bridge and white moon-face effect. Following approximately 7 seconds
of black, demo 48.5–72.5/73 s. Demo Mode *above* logo, alternating
visible and absent in exact sampled frames (50 absent, 50.5 visible,
51 absent, 51.5 visible, 54.5 visible, 55 absent). Approximate half-second
blink intervals (exact internal frame logic unproven). Both visible title
and demonstration portions are about 24 s; the video may include editing
or load time, not evidence that the black pause was a fixed program timer.
This matches C title/attract visuals and menu layout independently;
exact same executable is not established by visual similarity alone.
C 60 and 95 s cross-check images.

## Implication for the project
- Keep the newer V2/C single New Game entry and upper blinking Demo Mode;
  do not bring in V1's dim Load Game/Options or lower demo label.
- v0.12 menu already preserves the C layout, but simplistic
  240-game-tick alternation between labels is not these observed phases.
  Refine with actual ~24s appearance, ~0.5s blinking in demo, independently
  measured timing and transitions. Do not copy external PtoPOnline overlay.
- The V2 full teaser supplies a contiguous reference route for native
  title scene reconstruction: stone-island platforms, waterfalls, columns,
  dark narrow beams, wooden bridge, collectible effects and moon-face orb.
  Existing title_world is still approximate. No proof of title-stage
  selector association; do not automatically label it as 6/1/15.
- V1 dark woodland can only be used as secondary compatible visual evidence.
  Earlier V1 menu and gameplay are not merged into C.
Nine submitted video files: G is decoded-visual duplicate of A, eight
nonidentical files with heavily overlapping contents. Sum after excluding G:
3480.186 s = 58:00, not unique footage or playable-time coverage.
No executable changed in this research step.
