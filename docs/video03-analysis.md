# Reference C — Malice for PS1 (Unreleased Prototype), Testing Twitch

User-supplied H.264 recording, 1280×720, encoded 60 fps, 104583 frames,
1743.050 seconds (29:03). SHA-256
966d045873580e6bf327f1f781f5d34750dc19e1e6cee75bb6505e0d9e5af888.
174 ten-second sample windows plus exact-time menu and selector observations;
additional rapid sampling 4–20 per second verified short code changes.
The recorded game image changes active width (early widescreen capture then
pillarbox at approximately x171..1107). The recording includes console host
menus, resets, black load intervals and testing; do not treat these as native
game screens or continuous story progress. Audio was not extracted.

## New UI evidence
0–121 s: icy white-blue animated Malice logo superimposed on a moving water
stage attract demo, "New Game" lower right or "Demo Mode" above logo. Source
C shows only New Game in the analyzed title period; an archived standalone
collector screenshot recovered separately shows dimmed Load Game and Options,
build unknown. Do not merge those into C or assume they were implemented.
123–168 s: selector headed "Wheres she going now?", four horizontally
centered rows (Subcontinent, Intro or Level, Area Code, Return), dark blue
background, highlighted active row. Later selector appears black or blue,
apparently after leaving different areas. Observed Subcontinent 1..6 (2
at 124.6 s window, 4 at 162.75 s window), Intro 0/1 and Level 0/1, Area Code
0..15 (8 at 1159.05 s; 10 at 1297.40s window, 11/12 then 13; 14/15 at
1476.75–1477s). This does NOT establish original maximum values, all
combinations, control bindings, or which codes boot.
255–260 s: black Continue? screen with Yes highlighted cyan and No dark.

## Area links actually supported by selector-to-load observations
See video03-area-evidence.csv. Seven C selector values link to tested
environments (all Subcontinent 6, Level 1). The codes were read BEFORE the
following scene, not inferred simply from an exit menu. Source C does not
establish where the A blue forest segment belongs. Some areas end in failed
camera/void behavior or host resets. Preserve those as evidence, not intended
design. Other menu-only values must not be presented as playable areas.

## v0.05 native C UI study
The title overlay is derived ONLY from the user's supplied video C as a
cleaned transparent RGB555 texture: robust low percentile across 11 views
isolates the static logo while moving backgrounds are discarded, then
reconstructed blue glow. Menu lettering is isolated from uniform selector
and Continue frames, plus title prompts from repeated frames. These are
reference-derived visual textures, not recovered original game files.
The full source video and external still images are excluded from the build.
Independent 3D demo water, rock platforms, waterfalls, gems and Alice use
the native renderer; the map, demo camera and timing are approximate.

Boot opens title. X/Start opens selector. D-pad changes highlighted row
and catalogued values. Return on unimplemented combinations displays explicit
unavailable notice (no fabricated area). Circle backs out. Triangle opens
the existing A forest study via a clearly documented development shortcut.
L1+R1 at title previews the observed Continue UI; this is a development
shortcut, not a proven original trigger. Select+Start from play returns
title. A/B control tests remain accessible. B mode unchanged.

Both EXE and BIN/CUE tested: 6 Subcontinent values, 4 type/level examples,
16 Area values, unavailable guard, Continue preview, title/selector
navigation and texture switching with regression A and B tests. No physical
console test; complete stage reconstruction remains outstanding.

## C tutorial leads for subsequent implementation
At about 2:54–3:12 the red winged-figure sequence contains on-screen guidance
to tap Cross, use the crouch/leap delay and get upright quickly when down.
At about 9:20–9:44 the equipped weapon is explicitly called Alice's Bat and
Square is described as striking the enemy in front; keep this distinct from
B's unarmed Square kick. These are leads for precise later frame transcription
and behavior work, not implemented in v0.05. C also has prolonged interaction
with the witch/striped cat and an escort mission in area 13.
