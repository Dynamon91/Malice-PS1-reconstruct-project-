# v0.23 — Alice normal model and Bat, C 6/1/5

The primary source C is PtoPOnline's 2014 Testing Twitch PS1 recording; its
specific executable/build number is not stated. B is explicitly Version 2
(2013). E/N and H are explicitly early V1 sources; do not merge gameplay, UI
or weapon shape by default. Local section C 6/1/5 near 717, 728–730s shows
normal Alice with red/orange swept pigtails, gold ties, blue band, broad green
eyes, peach cheeks, white sleeve/collar, blue clothing and chunky blue shoes
with pale/cyan accents. The large Bat has a wooden polygonal body, pale
metal-like collar and visible end grain; carried close to the right shoulder.
ResetEra January 2021 still 1 corroborates the bright coast view, and still 2
now has a strong location motif match to early N at 28s (cyan water, spiral
pad, key and raised rock), but still 2's build/selector code is not proven.

New independent native geometry: fuller cheek/head with four octagonal rings
and textured anterior facets; five-ring tapered articulated pigtails, warm
red-orange surface shades and gold ties; fitted blue torso, collar, sleeves,
socks and cyan-tipped chunky shoes. The Bat has six polygonal cross sections,
wooden shaft and end rings, a separately textured metal band with rivet
details, and hand-relative movement for slash/quake. Four hand-drawn 64x64
RGB555 textures (normal and blink face, wood, collar), no original pixels
extracted. Textures use day-only unoccupied VRAM at (640,448), (704,448),
(832,448), (896,448), 64x64 each, UV v192–255. Existing A/B and title model
continues on its previous code path; geometry/physics/player state untouched.
The exact rig, original skin, material/shading, dimensions and unseen surfaces
remain approximations. The latest source C's fighting/timing are not yet
fully reconstructed; visual changes do not assert identical appearance.

93 checks for each EXE and CUE through ordinary controls, including four new
rear/side/front orbit and attack checks. 600 VBlanks daylight: 200 game
updates, max 1115 visible polygons, no packet overflow; physical PS1 untested.
Existing A/B/cat/menu and complete local C route remain in regression tests.
17 dialogue pages and malformed input checks still pass. Static end
0x8015dc54 (~648 KiB before heap/stack; runtime peak not measured).
