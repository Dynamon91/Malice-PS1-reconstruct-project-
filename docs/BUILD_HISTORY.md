# Malice PS1 — native reconstruction study v0.96

Independent reconstruction of Argonaut's cancelled PlayStation project from
fourteen user-supplied video files (approximately 63:32 summed durations excluding four known overlapping duplicates; overlap remains). Not a recovered original
prototype, nor a conversion of the later Xbox/PS2 game.

The independent recreation honors the original Argonaut Games PS1 team.

## Milestone: lossless Area7 texture memory optimization

Exact 8-bit dictionaries for two 8,192-word RGB555 atlases, existing staging buffer and unchanged VRAM. Payload saving15,794 bytes; linked static saving15,632 bytes and reserve113,376→129,008 bytes before heap/stack. Host decoder bounds/canaries and reproducible generators pass. All actual native images, 256 Area7 and 3,072 Area13 stress counters, 240 controls per format and three cold/re-entry loads per format exact. No visual or gameplay changes. See docs/sand-indexed-v096.md.

## Previous work: C 6/1/7 orange-green plant

Independent broad folded leaves, ribbed green-yellow bulb and orange angular crown from C858–861. Existing root, sway and gameplay unchanged. 23 matched views per format, 22 changed; 329,356 changes confined to plant support. Selected local crown aspect 1.05→0.61 (source 0.72; perspectives differ). Detailed trial pace corrected to 120/600 VBlanks; 240 full controls and 256 new Area7 orbit stress updates, zero rejects and 16 sampled HUDs. All prior 3,072 Area13 stress counts and 384 HUDs unchanged. See docs/sand-plant-c-v095.md.

## Previous work: C 6/1/13 final green-lit trunks

Independent native 64×64 opaque RGB555 bark atlas, irregular creases and local shading based on C1459.5. Only the two final trunks change material, with existing geometry, route and collision unchanged. 17 actual matched views per format, 15 changed; 212,058 altered pixels exclusively within two-trunk support; selected aggregate palette distance 3790→1463, all five selected comparisons improve (not overall fidelity). Full 240 controls, all 3,072 stress updates and 384 sampled HUDs exact, zero rejects. See docs/escort-final-trunk-c-v094.md.

## Previous work: C 6/1/13 final organic arch

Independent 64×64 native opaque RGB555 olive bark and moss atlas with periodic organic variation and muted per-facet shading based on C1458–1461. Existing geometry, route and collision unchanged. 17 actual matched controller captures per format, 213,229 altered pixels exclusively within arch support; selected aggregate palette distance 1825→684, all six selected comparisons improve (not overall fidelity). Full 240 controls, all 3,072 stress updates and 384 sampled HUDs exact, zero rejects. See docs/escort-arch-c-v093.md.

## Previous work: C 6/1/13 final violet plant

Independent pale crooked stem with widened bulbous base, rounded angular violet head and tiny cyan highlights, based on C1457.5–1462. Existing placement and gameplay unchanged. 17 actual matched controller captures per format, 25,265 changed pixels entirely within plant support. Selected local violet head width/height ratio 2.50→1.53 (source crop 1.54; perspective differs). Full 240 controls, 3,072 stress updates and 384 sampled HUD masks per format; zero rejected submissions. See docs/escort-violetcap-c-v092.md.

## Previous work: C 6/1/13 blue bent stalk

Independent tapered angular blue stalk with faceted widened base, blue/cyan faces and deep indigo lower shading based on C1423–1426.50. Existing root and all gameplay unchanged. 18 actual controller views per format, 11,014 changed pixels only within stalk support. Selected local lower/mid width ratio 1.23→2.42 (source crop 2.56; perspectives differ). Full240, 2,816 late and 256 early camera stress updates per format, zero rejected GPU submissions, 384 sampled HUD masks consistent. See docs/escort-bluestem-c-v091.md.

## Previous work: C 6/1/13 magenta flowers and rendering safeguards

Independent six-sided tapered magenta heads, segmented brown/pink stems, blue collars and small warm flecks from C1391–1395/C1415/C1430. Existing placements and gameplay unchanged; 22 actual controller views per format, 26,392 changes only in bloom support. The high-detail trial caused real late-camera packet starvation (135 rejects); conservative complete-bloom visibility and corrected closed-mesh face winding restore 100/600 VBlank fidelity-test pace and zero rejects across 2,816 stress updates. Added separate 256-update first-cluster camera route, zero rejects and all 384 sampled HUD masks consistent per format. See docs/escort-bloom-c-v090.md.

## Previous work: C 6/1/13 luminous angular green form

Independent faceted tapered leaf-like shield, three paired hooked lobes with genuine gaps, irregular upper triangular frame, diagonal green prongs and blue/cyan braces, based on later C1445–1447. 16 actual matched controller views per format, 43,439 changes confined to the form, state and unrelated pixels unchanged. The broad lower silhouette is locally closer to the observed motif; exact original shape/identity unknown. 240 controller checks per format, 2,816 stress updates zero rejected GPU submissions, all 352 sampled HUDs intact. See docs/escort-luminous-c-v089.md.

## Previous work: C 6/1/13 broad-leaf green material

Independently generated 64×64 opaque RGB555 foliage atlas with 72 layered periodic broad leaves and subtle shading; only existing atlas contents change. Actual 20 paired views per format isolate 390,878 changed pixels to green floor support. Aggregate local source palette distance 480→68, selected native pixels with green channel ≥240 drop from 37,718 to zero; ten of eleven approximate motif comparisons improve (bright upper scene remains darker). Actual gameplay, geometry and packet counts unchanged. Legacy saturated-green test retained for archived v0.87; current vegetation coverage and highlight assertions verify intentionally reduced saturation. 240 controller checks per format; all 2,816 stress updates zero rejected GPU submissions, 352 complete sampled HUDs. See docs/escort-green-c-v088.md.

## Previous work: C 6/1/13 slate and blue masonry

Independent opaque RGB555 slate/masonry atlas, local UV and depth shading based on C1399–1404; exact route, collision and unrelated draw code retained. 15 actual views per format isolate 591,486 changed pixels to the stone support; all seven local palette comparisons improve (entrance 723→571, interior 384→307). No overall fidelity percentage. 240 controller checks, 2,816 stress updates with zero rejected packets, 352 sampled HUD masks exact, and independent rebuild. See docs/escort-stone-c-v087.md.

## Previous work: C 6/1/13 rendering packet starvation correction

Reproduced prior late-camera packet starvation on actual emulator routes. Larger bounded arena alone failed; conservative wholly distant environmental culling plus 112 KiB buffers now removes all 401,613 rejected submissions across 22 full camera orbits / 2816 updates per format, restoring all 352 sampled 4/5 HUDs. Actual high-water 94,572 of114,688, no collision/route changes. Full 240 controls per format. See docs/escort-packet-v086.md.

## Previous work: C 6/1/13 curved root and moss material

Independent opaque native 96×64 RGB555 bark scales, irregular moss fringe and cap; separate VRAM upload and local UVs preserve all other materials and geometry. Actual 16 paired controller views isolate 421,943 changes exclusively to root support. Local teal color quantile distance 3415→886, brighter close reference 2111→968 aggregate, visible moss 1156→784. Active-root benchmark 120/600 unchanged, 240 controls per format. See docs/escort-root-c-v085.md.

## Previous work: C 6/1/13 threshold occlusion correction

Reproduced prior side-route occlusion in v0.82/v0.83, where tall decorative threshold pillars conceal Alice at valid controller roots. Low carved blue ribs outside the traversable ledge reflect C1396–1399 and leave collision/gameplay exact. Independent native threshold/Alice-off proof across 11 views preserves 54,198 of 54,210 reference-visible Alice pixels versus 40,491 before (local visibility only, twelve pixels remain). Full 240 controls per format. See docs/escort-threshold-c-v084.md.

## Previous work: C 6/1/13 fluted blue pillar material

Independent opaque RGB555 flutes and dark double collars, separate native VRAM material preserving other scene textures. Actual 22 paired controller views per format isolate 288,460 changed pixels to the pillars. Local five-view color distance 564→193; independent holdout aggregate 625→514 with one local regression. Reproduced missing incremental dependency corrected. 100/600 VBlank updates retained, 240 controls per format. See docs/escort-pillar-c-v083.md.

## Previous work: C 6/1/13 bright angular form

Independent flaring orange/cream shell rings, long slate-blue plate, pale angular panels and emerald lower facets reflect the later PS1 footage. Actual 12 controller views per format isolate 22,504 changed pixels exclusively to the creature; one pre-encounter view is exact. Contact/Bat/health trace and 100/600 VBlank updates retained, all 240 controls per format. See docs/escort-foe-c-v082.md.

## Previous work: C 6/1/13 pale follower model

Independent four-fan native geometry follows the pale radial silhouette, purple cup and pointed teal sepals visible in later PS1 footage. Three fans are visible in source views; the hidden fourth is inferred. Across 24 actual paired controller poses per format, 26,818 changed pixels are isolated to the actor; state and actor-off environments are exact. 120/600 VBlank updates retained, all 240 controls per format. See docs/escort-follower-c-v081.md.

## Previous work: C 6/1/2 feline torso material and transparency correction

Independent native 64×64 RGB555 body material narrows the pale ventral field and tapers the three dark dorsal marks. The selected side red/pale proportion moves 64.09% to 97.81% against source 96.39% (local appearance only, not global accuracy). The previous body atlas contained 66 zero-valued transparent words; actual transparent-body diagnostic proves 48 background-green pixels in 12 pond captures are now corrected. All 32,017 changed visible pixels across 143 matched poses per format are confined to the body mask; all geometry, controls, state and packet counts retained. See docs/cat-body-material-c-v080.md.

## Previous work: C 6/1/2 lateral crown and red outer-ear markings

Independent native 64×32 RGB555 RLE texture adds narrow dark bars across the two lateral crown sectors and red outer ear folds; original geometry, pale inner ears, eyes and gameplay are preserved. Actual old/new F3/FT3 diagnostic masks isolate 10,016 changed pixels across 143 matched controller poses per format. Three separate visible marks now appear in both sampled side views, as observed in the local C461 source crop, not a global accuracy score. Real cat→day→cat replay restores pixel-identical material after shared VRAM reuse. See docs/cat-crown-c-v079.md.

## Previous work: C 6/1/2 feline forehead markings

Independently authored three tapered dark forehead strokes instead of the earlier squat brow spots. Exactly 651 native RGB555 words change in the upper face atlas, while all other arrays, geometry, UVs and gameplay remain unchanged. The central frontal stroke's local height/width ratio changes 1.000 to 2.333 (supplementary J37 local reference 2.333, not global accuracy). A native face-only diagnostic isolates 2,046 changed pixels across 143 matched controller poses per format; all green masks and state/packet counts exact. See docs/cat-forehead-c-v078.md.

## Previous work: C 6/1/2 feline swept-back ear silhouette

Three symmetric ear-tip vertices now sweep rearward and sit lower in local space, with slightly wider outer points. The existing folded topology, inner pale and outer red materials, eye/cheek visibility, head vertex cache and all gameplay remain unchanged. Actual independent ear-only GPU diagnostics isolate 24,756 changed pixels in 143 matched controller poses per format. The selected native side tip-to-eye rearward/rise ratio moves 0.345 to 0.717 toward the source-observed direction; this is a local perspective-dependent metric, not global accuracy. See docs/cat-ears-c-v077.md.

## Previous work: C 6/1/2 feline cheek silhouette and native head vertex cache

Independently modeled pale faceted cheek lobes reaching back toward the ear root, plus two subdivided lateral head facets. Eyes, UVs, nose, ears and body/tail remain unchanged. The visual candidate initially reduced the pond benchmark from 300 to 200 simulation updates per 600 VBlanks; exact shared head vertex transforms are now cached once per pose, restoring 300 without dropping any geometry. 143 actual paired poses per format show 7,552 visible changes exclusively in actual old/new head masks; native frontal selected pale fraction improves 28.72% to 37.35% compared to source 52.85%, with green-eye pixels unchanged. See docs/cat-cheek-c-v076.md.

## Previous work: C 6/1/2 feline brush-tail material

Independent native RGB555 64×64 red/black tail with narrowed pale underside, warm orange-red closed tip and five separated dorsal stripes. Actual same-geometry native marker diagnostic confines all 92,579 changed visible pixels across 143 matched poses per format to the tail; the menu route cat entry adds 819 tail-only pixel changes. The selected side red/pale proportion moves from 76.30% to 95.69% (source 96.02%, not a whole-game accuracy score); inverted white underside remains visible. Mesh, rig, camera, physics, state and all 240 controls per format retained. See docs/cat-tail-material-c-v075.md.

## Previous work: C 6/1/2 feline raised-pond leap animation

A render-only origin flag and smooth native pitch/tail curve calibrate the elongated red/black cap departure in C446.9–447.9. Two actual native camera orientations, matched actor-removed diagnostics and preserved separate water-origin flips verify. All physics, textures, models, level geometry and prior controls remain unchanged; exact original animation timing remains unknown. See docs/pond-jump-c-v074.md.

## Previous work: C 6/1/2 late pond crystal contacts

Three provisional locally positioned yellow crystals based on the simultaneous visible objects in C445.5–448. Existing 17 sites and pickup/reset logic remain; optimized visible-face rendering retains the pond benchmark. Real diagonal cap leap, airborne/wet pickups and non-duplicate revisit verified, including a reproduced aerial cap/leaf bleed correction. Exact original positions, pickup order and black interval remain unknown. See docs/pond-gems-c-v073.md.

## Previous work: C 6/1/2 raised blue mushroom cap

Rounded sixteen-point indigo/violet cap, curved dark bevel, three-ring cyan stalk and cached native geometry. All sixteen actual fixed-point top edges cover the unchanged 120-unit support disc. A reproduced side-over-top drawing artifact is corrected with local ordering; sampled dark approach and bright close-top source colors move closer. Twenty-eight matched native pond/cap views plus the held-out short jump, all controls and previous scenes verify. See docs/pond-cap-c-v072.md.

## Previous work: C 6/1/2 pond water material and shoreline

Independent periodic RGB555 cellular/cloudy water, native Gouraud shoreline gradient and a small decorative overlap to correct the reproduced edge hairline. Actual guest RAM verifies all 40 outer rim points unchanged and all 80 earlier lily-pad rim records exact. Selected source-local water palette distance improves 73 → 34; isolated dark shoreline pixels 48 → 2. A held-out short controller jump validates formerly over-deep notch support. All 240 controls per format and 300/600 pond benchmark unchanged. See docs/pond-water-c-v071.md.

## Previous work: C 6/1/2 pond lily pads and folded blue flowers

Five independently sculpted sixteen-edge pads, radial native material, three folded six-petal blue flowers and once-built fixed-point geometry cache. The old deep notch displayed water inside the existing collision disc; actual guest RAM now validates all 80 support edges without changing collision or movement. Sixteen matched controller views per format isolate the native changes; selected C436/437/438/440 leaf-color distance improves 98 → 37. Initial slowdown corrected, 300/600 pond benchmark and all 240 controls per format retained. See docs/pond-lily-c-v070.md.

## Previous work: C 6/1/2 independent storybook dialogue lettering

Twelve native RGB555 caption textures now use independently authored narrow calligraphic glyphs, pale-to-blue shading and circular controller badges instead of the earlier ordinary bold serif. Four local source-line widths move closer to C330/350/370 (combined absolute error 119 → 9 pixels). Real controller captures cover all twelve pages, partial reveal and prompt at identical states; changes remain within the caption bounds. Script, camera, controls, panel and non-dialogue atlas assets are unchanged. See docs/witch-font-c-v069.md.

## Previous work: lossless menu atlas RAM reserve

Five bounded strips in the existing native VRAM staging buffer reproduce every original atlas word and every UI UV. Actual GPU readback verifies repeated title loads; the linker end moves down 80,112 bytes without changing the existing art. See docs/menu-atlas-memory-v068.md.

## Previous work: C 6/1/2 main conversation framing and translucent panel

Separate locked perspective and render-only feline orientation, native half-black blend under unchanged caption glyphs, focal-dependent culling and deterministic cached tile selection. The centered benchmark returns to 300 updates per 600 VBlanks. A brittle later bird-terrace test boundary was diagnosed against v0.66 and corrected without changing the route mechanics or dropping progression assertions. See docs/witch-dialog-c-v067.md.

## Previous work: C 6/1/2 witch actor and gestures

Independent octagonal ring model with tall coiffure, separate bun, local gradients, cyan eyes, nose, narrow coat, articulated sleeves, pale fingers and source-observed pointed hand detail of unknown identity. Matched no-actor diagnostic views isolate the native changes, and twelve live free-play poses validate gesture variation without altered root, collisions or dialogue. See docs/witch-actor-c-v066.md.

## Previous work: C 6/1/2 witch house architecture

Independent rounded warm masonry and dark blue roof, nine-strip upturned eaves, larger skewed panes, pointed lintel, five tapered lanterns and thirteen curved support-root rings. Six local C350 color comparisons improve. A candidate UV error and performance regression were corrected before release; existing collision, controls, dialogue states and prior camera clearance remain intact. See docs/witch-house-c-v065.md.

## Previous work: C 6/1/2 witch path foliage and doorway camera

Low folded tapered teal leaves at 24 path clumps, independently painted periodic slate/moss tiles and local lighting. Separate native no-leaf diagnostics quantify visible foliage; five local reference colors improve. A reproduced doorway camera bug that hid the cat behind the support tree or house is corrected across nine sampled orbit/zoom views, preserving control yaw and root. See docs/witch-path-camera-c-v064.md.

## Previous work: C 6/1/2 curved trunks and dark bark

Independently authored native bark material, bent/narrowed five-ring silhouettes, low flared root buttresses and placement/height-dependent green and cool-blue shading. The fifteen original collision centers and radii remain untouched. Five local bark colors move toward C reference samples, while all six v0.62 ground regions and 200,558 model/HUD/collectible marker pixels remain exact. A native no-trunk diagnostic verifies the projected root change without changing physics. See docs/cat-trunks-c-v063.md.

## Previous work: C 6/1/2 first woodland clearing materials

Repainted independent RGB555 atlas for the first clearing: asymmetric emerald grass lighting, cool dark foreground, worn copper paving and broken green/olive fringe. First contour's paired leaf triangles lean outward without adding clumps. Six local mean RGB distances to the C293.4 sample improve, while model/HUD/collectible markers are exact across 56 matched native views. See docs/cat-clearing-c-v062.md.

## Previous work: C/J 6/1/2 compact feline body and camera framing

A shorter front assembly, broader cheek/head proportions, closed pale-inner ears with partitioned front faces and shorter paws bring the model closer to the observed C/J silhouette. Eight fixed-camera intermediate native orbits preserve all outside-head/body pixels. The old camera visibly clipped 31 of 52 sampled normal/zoom orbit and action frames; a cat-specific pitch and corrected zoom remove every observed edge contact while preserving all controller states. See docs/cat-body-camera-cj-v061.md.

## Previous work: C/J 6/1/2 brush tail and shared VRAM restoration

The seven-ring tail now has a broader low blunt end, elevated arch, independent losslessly packed five-band RGB555 material and pale jagged underside. Eight matched native controller orbits preserve all outside-tail pixels and earlier head/control state. A reproduced return-from-daylight VRAM contamination is fixed: cat replay changes from 5,280 mismatched pixels to zero; returning to A restores the trunk and pod textures, with only 921 legitimate animation pixels differing. See docs/cat-tail-cj-v060.md.

## Previous work: C/J 6/1/2 feline head and face

The old flat block head is replaced with three closed octagonal rings, tapered ears, a small modeled muzzle and independently painted cheek/eye material. Primary C observations and supplementary J views support the pale cheeks, green eyes and red crown. Eight native pad-driven angles in each format confirm 5,854 changed pixels confined to the head; unchanged scene, body, tail, controller state and camera timing. See docs/cat-head-cj-v059.md.

## Previous work: C 6/1/5 island vegetation and local scale

Five native low fern rosettes with folded leaves and close leaflets, a closer camera for the landed local caps, and a fog-linked draw distance that removes unsupported distant bark proxies. All platform support and controls remain intact. Projected cap size and selected actor extent move toward the C625 reference; controlled diagnostic proves the new rosette is visible, and all eight red flyer masks are exact. See docs/day-island-ferns-c-v058.md.

## Previous work: C 6/1/5 articulated flyer and rider

A new independent red/gold flyer silhouette, bowed neck, faceted grip and three-segment phase-lagged wings, with a native generated RGB555 material. Alice's visual riding pose now has a raised left hand and separate downward Bat; exact grip contact and eight native wing phases verify over 74 actual updates. 150/600 cap and 47-step haze benchmarks preserved. See docs/day-flyer-c-v057.md.

## Previous work: C 6/1/5 flight haze and isolated cyan forms

A local fixed-point flight/landing field continuously restricts the old water grid toward the shoreline, translating the skyline up and interpolating the view pitch/height. Three six-ring decorative cellular forms with independent RGB555 lower fades restore the blue space and cyan features observed in C616–628. 47 monotone updates, 79 shore-facing and 49 open orbit views verify the transition; the old shoreline/gameplay remain. See docs/day-flight-haze-c-v056.md.

## Previous work: C 6/1/5 four local floating islands

Four irregular eight-point caps now have distinct shoulder and truncated base profiles, radial grass light, and a 64×64 runtime-generated shaded grass/earth material. All 32 native fixed-point top edges enclose the unchanged conservative circular support. Distant LOD and backface rejection retain 150 updates per 600 VBlanks. The local C625 underside and rim palette improve; 399,601 masked unaffected pixels remain exact across ten orbit views per format. See docs/day-islands-c-v055.md.

## Previous work: C 6/1/5 water / skyline render priority

Corrects a reproduced native ordering defect: the finite water grid projected above and hid the distant landscape when orbiting the first island. The native background bucket now draws both base water and its fade strips behind the opaque panorama. Ten controller-driven views verify 62,734 corrected upper pixels, 7,721 warm silhouette pixels restored, and all 384,000 lower pixels unchanged per format. The previous edge transitions and physics remain intact. See docs/day-water-occlusion-c-v054.md.

## Previous work: C 6/1/5 distant water transition

Four fixed-point native RGB555 fade surfaces extend the visual water grid into the blue distant backdrop, using the existing water edge texels and a smoothstep blend generated once at stage entry. The existing near-water tiles, skyline, player physics and collision remain untouched. Selected lower-grid edge colour changes decrease substantially in five orbit views; no daylight benchmark slowdown. See docs/day-water-fades-c-v053.md.

## Previous work: C 6/1/5 distant skyline panorama

Independent periodic 512×64 native 8-bit skyline, with warm capped trunks, irregular pointed silhouettes, cyan-white clouds and blue haze based on C605/610/730. Two RLE-compressed VRAM pages and an RGB555 CLUT rotate with the actual visual camera, without inventing collision or map topology. The panorama restores the selected pixels exactly after a full camera orbit. See docs/day-horizon-c-v052.md.

## Previous work: C 6/1/5 foreground terrain clipping

Fixes a reproduced foreground ground gap using native near-plane and oversized viewport polygon clipping for the grassy bank, with affine UV and RGB interpolation and preserved ordering-table depth. Ordinary water, side banks, roots and other rendering routes retain the previous packet path. The native camera and collision are unchanged; in two format-specific zoom captures the false blue interior pixels fall from 2,502 to zero and the real water crop is byte-identical. See docs/day-clipping-c-v051.md.

## Previous work: C 6/1/5 near-trunk camera correction

Corrects an observed native reconstruction defect: the close tree approach hid the body and Bat. The camera checks a fixed-point horizontal sight segment against the tree and smoothly adjusts its visual orbit while preserving input yaw. The shallow decorative root shell now stays near ground level outside the established collision radius. Cinematic/ride cameras, player movement, collision and character assets are unchanged. See docs/day-camera-c-v050.md.

## Previous work: C 6/1/5 flared roots and leaf clusters

A continuous five-ring twelve-sided trunk replaces the separate triangular root faces. Thirteen independently placed, low, folded leaf clusters refine the meadow and tree bank, with variable blade length, width and native Gouraud colours. Materials, collision, controls and normal-form model preserved. Four selected native root continuity and foliage pixel checks, not a reconstruction of exact original geometry. See docs/day-foliage-c-v049.md.

## Previous work: C 6/1/5 terrain, water and tree materials

Five independently generated native RGB555 material regions, subtle green ground variation, irregular olive bark, shore gradients, cyan cellular water with distance-dependent blue lighting, and soft cloud clusters. Smooth PS1 Gouraud textured primitives replace flat modulation on the local shore/tree/water; no collision or character changes. Four selected native colour medians move toward C reference samples, five red lock poses match the v0.47 render pixels exactly, and all other generated day assets are byte-identical. See docs/day-environment-c-v048.md.

## Previous work: C normal-form swept hair volume and golden bindings

Seven eight-point rings per lock in a fixed-point 3D tangent frame, higher broad crowns, shorter thicker swept tips and narrow encircling golden bindings, with the original local strand atlas and sway retained. Head, facial UV, clothing, Bat and local gameplay unchanged. 240 controller checks per format; four new hair shape/binding and 30 prior model checks. See docs/alice-locks-c-v047.md.

## Previous work: C normal-form facial profile and angular UVs

Eight sixteen-vertex cranial rings, fuller cheeks and nose ridge, angular texture mapping across the temples so the near green eye remains visible at lateral and three-quarter views. Existing face/blink maps, hair, clothes, Bat and local gameplay unchanged. 240 controller checks per format; three new profile checks and 27 prior model checks. See docs/alice-profile-c-v046.md.

## Previous work: C normal-form clothing and boot materials

Independent 64x64 RGB555 cloth/boot atlas with mapped blue folds and pale fabric, blue toes, cyan upper rim and pale sole, based on C footage and user-10/11 close PS1 stills. Native 45-degree front/rear three-quarter comparisons, expanded pale short sleeves, 240 controller checks per format and 27 model checks; geometry, materials and lighting still require further fidelity work. See docs/alice-materials-c-v045.md.

## Previous work: C normal-form Alice cranial mesh and textured hair

Eight-ring twelve-sided cranial mesh, integrated curved blue headband, eight-vertex swept lock cross sections and independent opaque 64x64 RGB555 strand atlas. Face, clothing, Bat, gameplay unchanged. 239 controller checks per format; four new hair/head checks and 19 prior model checks. Visual fidelity remains the priority and the model is not a final match. See docs/alice-head-c-v044.md.

## Previous work: C normal-form Alice face and blink texture refinement

Independent 64x64 RGB555 open/closed expression maps with broad red fringe, brighter green irises, dark upper lashes, warmer pale skin and subtle cheeks, drawn using C 730 and PS1 stills user-10/11 as visual references. Bat textures, face UV and geometry unchanged. 239 controller checks per format; five new expression checks and 14 prior model checks. See docs/alice-face-c-v043.md.

## Previous work: C normal-form Alice overalls and shoes

Independent tapered torso with pale upper shirt and blue bib/straps, five-layer beveled footwear with blue heel, cyan toe band and light accents. Calibrated against source C 730/715/1332 and separately corroborated by 1363. Hair, face textures, Bat, joint positions and gameplay unchanged. 238 controller checks per format; 4 new clothing material tests and a 28-update side-sway sequence preserving prior hair/Bat thresholds. See docs/alice-clothing-c-v042.md.

## Previous work: C normal-form Alice compact hair silhouette

Six articulated rings per red swept lock, narrower rear and front silhouettes, fuller rear scalp, retained blue band and gold ties, same sway/pose and gameplay. Source C 730/1308/1332 and separate 1363 view. 237 controller checks per format; three new native hair silhouette checks and seven retained Bat material checks. See docs/alice-hair-c-v041.md.

## Previous work: C normal-form Bat shape and material fidelity

Independent beveled eight-sided head with four broad engraved flanks, olive-yellow spiral end cap and brown grip, based on C 728/1308/1332/1348 plus a held-out view at 1363. Unchanged face/blink RGB555 assets, native VRAM footprint and gameplay; 237 controller checks per format plus 7 material/frame checks. See docs/bat-shape-c-v040.md.

## Previous work: C 6/1/13 last green clearing and selector return

Independent luminous angular leafy form, local lower/upper green ledges, pink blooms, carved stump, crooked pale stem with purple cap and green arch. The observed 4/5 remains unchanged. Explicit local SELECT+START at terminal boundary shows black and returns to area-13 selector; original reason and quest outcome unknown. 237 controller checks per format; see docs/escort-final-c6113.md.

## Previous work: C 6/1/13 carved interior and brighter green terraces

Local blue passage, rising steps, independent native foliage material with vertex lighting, additional gold contact, pink blooms and slender blue stalk, lower path and jump to raised green ground. The observed 4/5 remains unchanged; no inferred nest delivery or reward. 230 controller checks per format; see docs/escort-green-c6113.md.

## Previous work: C 6/1/13 later clearing, flying forms and pink blooms

Local gap jump and provisional recovery, dark blue-walled clearing, three provisional gold contacts, two visible-reaction studies with 5/5 then 4/5, close Bat reaction, three pink blooms and raised blue stone threshold. All seven documented selector codes partially playable; original encounter identity, triggers, nest and reward remain uncertain. 223 controller checks per format; see docs/escort-clearing-c6113.md.

## Previous work: C 6/1/13 dark foliage, carved pillars and escort request

Separate native opening scene with curved turquoise trunk, dark foliage, Bat-carrying Alice, carved blue stone tiers and mossy ledge, pale winged form and observed escort caption. Four local tier jumps and request acceptance/following are playable; original topology and quest behavior remain estimates. All seven documented selector codes now partially playable, not the complete original. 213 controller checks per format; see docs/escort-opening-c6113.md.

## Previous work: C 6/1/9 final recorded corridor and bright opening

Narrow amber-lit continuation, overhead violet forms, observed HUD recovery from 0/5 to 1/5 with provisional trigger, return near concentric pad and pale puff, side corridor with bright yellow polygon. Local black hold and interior replay retain 1/5, then model the observed 1/5 to 0/5 red reaction. The intervening outdoor glimpse and original destination are unverified and not reconstructed as a connector. 200 controller checks per format; see docs/fire-final-c619.md.

## Previous work: C 6/1/9 later interior and zero-health movement

The local route extends through pale puff reaction, 4/5 to 3/5 then 0/5 HUD sequence, dark/magenta chamber, violet clusters, green leaf-like form, jumpable triangular purple shelf and large red concentric pad. The recording visibly retains movement at 0/5, so no automatic ending or original death logic is assumed. 192 controller checks per format; see docs/fire-late-c619.md. Local placements and triggers remain provisional.

## Previous work: C 6/1/9 warm inner corridor and red chamber

Independent opening scene with maroon ground, warm sloped walls, concentric wood ring, violet growth, gold facets and local sparks, dark hanging shapes, red-lit chamber, raised purple shelf, provisional 5/5 to 4/5 reaction. Six of seven documented area codes are now partially playable. 185 controller checks per format; see docs/fire-interior-c619.md. Four earlier RGB555 textures losslessly compressed with isolated proof of 42,176 net static bytes saved and byte-identical decoded pixels.

## Previous work: C 6/1/7 later clearing, mottled wall and purple shelf

Extended local walkable route with descending ramp, additional mossy rocks, provisional gold-contact effects, transient footprint-like ground marks, smooth textured Gouraud illumination from a thin white bulb, pale curved wall and raised purple shelf. Observed 5/5 retained. No inferred original destination, level completion or cause for the subsequent recording blackout. 173 controller checks per format; see docs/sand-late-c617.md.

## Previous work: C 6/1/7 sandy clearing and violet ramp

Separate native scene: dark sloping entry, ochre clearing, mossy raised rocks with collision and jump, provisional gold-contact sparks, violet ramp and orange-green plant. The observed 5/5 gauge remains unchanged. Five local object placements and topology are estimates, not recovered map data. 167 controller checks per format; see docs/sand-clearing-c617.md. The remaining footage from this area is pending.

## Previous work: C 6/1/1 later forest, striated interior and Continue

Independent local flaming arches, stumps, Danger signs, six provisional gold placements, visible heart without an inferred reward, red interior and black fade to the observed Continue menu with HP unchanged. Yes returns to tutorial; No selector as development choice. 157 controller checks per format; see docs/wing-late-c611.md.

## Previous work: C 6/1/1 tethered forest tutorial and first local run

Six native tutorial pages, separate woodland scene, red wing-like appendages, luminous orb and thin tether, provisional advance and steering, crouch-delay jump, contact/health and double-Cross recovery. The original map, object identity and exact physics remain unknown. 147 controller checks per format; see docs/wing-forest-c611.md.

## Previous work: C 6/1/15 gold shapes, suspended object and terminal fade

Independent local chamber with twisted green pillars, mottled floor, gold shape contact flashes (eight estimated local placements), magenta/gold suspended shape and animated luminous streak. Observed 4/5 to 0/5 and blackout reproduced with provisional trigger, no invented next map or score. 134 controller checks per format; see docs/moon-final-chamber-c615.md.

## Previous work: C 6/1/15 moss-covered ruins and broken passage

Independent native moss and timber materials, raised ledges with two estimated jumps, carved green pillars, animated torch flames, provisional void recovery and return to a stone corridor. The recorded layout and exact original jump rules remain uncertain. 125 controller checks per format; see docs/moon-ruins-c615.md.

## Previous work: C 6/1/15 illuminated chamber and dark continuation

Local independently modeled orange/pale luminous hazard, one health loss and spark reaction, provisional wall resting state, raised golden/green wall reliefs, chamber ceiling and dark corridor with a gold object. Identity, map and object behavior remain estimated, no unsupported rewards. 119 checks per format; see docs/moon-encounter-c615.md.

## Previous work: C 6/1/15 eclipse and first passage

Native moving clouds, eclipsing sun and stone face, timed blackout; independently modeled green/gold tiled passage, relief trim, chain and first chamber. Camera, collisions, jump, restart and return to title verified. Geometry, timing and illumination remain approximate. 114 controller checks per format; see docs/moon-c615.md.

## Previous work: C 6/1/5 meadow combat and health

Local independently modeled orange/pale club-carrying opponent, timed attack, damage immunity, red feedback, two provisional hits and fragments. Dynamic C-only 0–5/5 gauge; Square forward and Circle nearby. Exact AI/damage timing and original Game Over remain unknown. 101 controller checks per format; three dynamic HUD glyphs visually verified. See docs/day-combat-c615.md.

## Previous work: C 6/1/5 refined Alice and Bat

Independent four-ring normal face, articulated five-ring pigtails, fitted clothing, cyan/white shoes, hand-attached six-section wood/metal Bat with new materials. 93 checks per format; see docs/day-alice-bat-c615.md. Source C is primary later PS1 footage, exact build not verified; B is explicitly V2. See docs/SOURCE_INDEX.md.

## Previous work: C 6/1/5 highest ledge and orange aperture

The three lowered heads now form a traversable ascent, leading to a
blue-cliff ledge and an orange octagonal metal entrance with a seventh
observed key. The recording is obstructed after pickup; the local
alcove deliberately does not claim a recovered destination.
89 checks per format; see docs/day-exit-c615.md.

## Previous work: C 6/1/5 tall nest creatures and six-key route

Three native modeled tall red/green creatures over woven nests, with
jointed legs and a provisional key-triggered fold to jumpable heads.
Three further unique local keys bring the ground-route count to six.
84 checks per format. See docs/day-birds-c615.md. Original PS1
story/quest leads from PlayStation Museum and surviving pearl dialogue
are catalogued in docs/plot-ps1-source-notes.md, separately from
unverified links and later retail plot.

## Previous work: C 6/1/5 cliff caps and third observed key

Continued from the prior skull/meadow key route: dark blue cliff,
three rounded red/magenta stepping caps, raised grass terrace and
third observed key with unique pickup. Geometry and landing heights
are approximate. Fight, health changes, later tall nest creatures and
orange-rimmed entrance are not yet reconstructed.
79 checks per format; see docs/day-cliff-c615.md.

## Previous work: C 6/1/5 opening riddle

The stage now begins with a native 3D approximation of the observed
skeletal figure, red/orange hut, pyramids, two timed captions and
camera pullback, followed by the existing Bat tutorial. 74 checks per
format. All source audio tracks have been inventoried, but their native
music/effect provenance is not yet confirmed. No source audio included.
See docs/day-intro-c615.md.

## Previous work: lossless dialogue storage for native PS1 RAM

All 17 witch/Bat dialogue pages are compressed losslessly, verified
pixel-for-pixel against v0.17 (233,472 RGB555 pixels). Static RAM headroom
increased by 323,248 bytes, from 486 to 802 KiB before heap/stack.
Existing 71 controller checks pass for each format; 17 page and five
malformed-stream verification cases also pass. No new scene in this
maintenance milestone. See docs/ps1-memory-v018.md.

## Previous work: C 6/1/5 bone, skull and two observed pickups

Native bone platform, moving-player key caption, faceted skull with
recessed eyes and nose, grassy continuation. Dense C footage distinguishes
the successful bone and grassy pickups from the visible but uncollected
socket key; no original carryover from floating islands inferred.
71 checks per PS1 format. See docs/day-skull-c615.md.

## Previous work: C 6/1/5 behind-tree branch and yellow mound

Extended main-shore route around the giant tree, a connected branch ledge,
red lobes and a timed white crescent effect exposing a wicker-rimmed
opening. The local trigger and coordinates are estimates. Walkable
yellow mound and three additional crystal sites. See docs/day-nest-hill-c615.md.
Three new user-supplied ultrawide stills separately documented; 41 distinct
static references. Skull route and its key interactions remain pending.

## Previous work: C 6/1/5 adjacent islets and key HUD

Four visible local caps have conservative collision; normal-input landings
on three verified, including the neighbor with rotating key. A local
unique pickup and native count icon are implemented, based on the visible
key and later observed successful key pickups on the skull route.
Exact original neighboring-islet pickup and path remain uncertain.
61 checks per PS1 format. See docs/day-islands-c615.md.

## Previous work: C 6/1/5 winged carrier and first island

The red cap now introduces the observed ride invitation; a boosted
jump attaches Alice to an independent articulated flying proxy.
A provisional native trajectory releases her above the first grass
island, with one additional crystal and a visual neighboring key.
Original route, attach controls and damage rules remain unknown;
neighboring islets are decorative for now. See docs/day-ride-c615.md.

## Previous work: V2/C title and native attract route

Title and demo now follow approximate observed V2 phases (24 s visible,
black interval, 24 s demo with upper half-second blinking label). The
3D backdrop follows a 16-keyframe route through stone platforms, a wooden
bridge, carved walls, water ramp, moon-face and dark beam. Geometry and
timing are illustrative, not recovered original assets or code. V1 menu
entries remain excluded. See docs/title-v2-v013.md and visual comparison
docs/video08-video09-title-comparison.md. 51 checks per PS1 format.

## Previous work: C 6/1/5 first grassy shore

New independent selector entry 6/Level1/Area5. Bounded playable area with
grass, monumental tree, cyan water, red mushroom platform, three local
crystal sites and visually estimated distant islands. Three observed Bat
tutorial pages introduce forward Square slash and Circle proximity quake.
The original ranges/target reactions are unknown; a single provisional
creature proxy enables testing of the documented semantics. Human Alice
model remains a provisional approximation. Hut cinematic, riding creature,
actual floating-island topology and onward route pending; see
docs/day-area-c615.md. Both PS1 formats pass 48 normal-input checks.

## Previous work: C 6/1/2 articulated feline model

Separate tapered torso, broad articulated tail, four short paws, extended muzzle,
and independently drawn striped material. See docs/cat-model-v011.md.
Controls, collision and route logic remain unchanged; 38 checks per format.
The full-game scope is tracked in docs/whole-game-roadmap.md.

## Previous work: C 6/1/2 side path and pond

Reference C's title attract screen, area selector and Continue prompt now have
native UI studies. The static icy lettering is cleaned from the supplied video
rather than the changing scenery; textures from the reference are explicitly
identified in source. The water/rock demo backdrop is independent native 3D,
not a captured video or the exact recovered original stage. Source C associates
seven area codes with observed environments. Area C 6/Level1/Area2 now loads an initial bounded cat-form clearing,
with five crystals, jump/flip, trunk collision and spark effects. Two additional
local clearings with two more gems extend the path; a native 3D nest camera
cutaway and observed caption play once, then return to the player. The approach extends to the witch house with four more crystal sites, a
3D façade, stained-glass windows, lamps, a character proxy and the observed dialogue pages. The spore demonstration now grows four provisional
3D mushroom platforms, followed by the remaining three control-dialogue
pages and a separate missing-ingredients response on revisit. Circle and Square
trigger different estimated poses; no monster or item logic yet. Geometry,
triggers, character and animation remain provisional. The lateral route now reaches a provisional 3D pond with turquoise water,
notched lily pads, blue flowers, six additional gems and a raised mushroom.
Two lily jumps and the raised cap were validated; further floating gems and
exact water physics remain unresolved. The rest of the area and other C stages
are not reconstructed. The user prioritizes the more recent PS1 build (C as primary gameplay evidence).
Earlier footage A/B, D and newly supplied V1 footage E remain separately documented, not merged by default; surviving public screenshots are catalogued with provenance.
The additional press/collector screenshots are not included as assets.

## Play / controls

- Boot: title. X or START opens the C selector; D-pad navigates values;
  X on Return loads partial C 6/Level1/Area2 or Area5, or shows an unavailable
  notice for unreconstructed C areas.
  Circle returns to title. L1+R1 title previews Continue Yes/No.
  These UI controls/preview shortcut are this reconstruction's implementation,
  not verified exact original input bindings.
- **C cat clearing 6/1/2:** D-pad move, X flip jump, L1/R1 orbit, SELECT zoom,
  R2 comparison, START reset; SELECT+START returns title. See docs/cat-area-c612.md and cat-nest-c612.md and cat-witch-c612.md and cat-spores-c612.md and cat-pond-c612.md. Cross advances the witch dialogue
  once revealed; Circle startle and Square swipe are approximate poses, and
  the blue mushrooms support jumps after the spore demonstration.
- **C grassy shore 6/1/5:** Cross advances tutorial or jumps (boosted from the invited red cap); D-pad moves, L1/R1 orbit, SELECT zoom, Square forward slash, Circle nearby quake, START reset; SELECT+START title. Local safety reset on a fall is provisional.
- **Triangle on title or selector** opens available A forest study.
  SELECT+START from game returns to title.
- **A forest:** D-pad move, X jump, L1/R1 orbit, SELECT zoom, START reset,
  Triangle toggles calibration sandbox, hold R2 for comparison view.
- **B tutorial study:** press L2 in forest to toggle B input and unarmed Alice.
  L1 camera behind, R2+Triangle lookaround, R2+Square/Circle rotate,
  R2+X distance, X twice double jump (quicker second tap higher), Square kick
  pose (no mushroom enemy yet). L2 returns A. Exact physics estimates.
- C's observed area numbers are catalogued in docs/video03-area-evidence.csv.
  Connecting remaining selector entries to accurate level geometry is future work.

## Build and verification

Open build/malice-calibration.cue with BIN in same folder, or the EXE in a
compatible PS1 emulator. Genuine PS1 GPU/GTE. PCSX-ReARMed r26 e18c574 HLE tested
both formats with UI navigation, selector values, unavailable guard and
A/B regression tests and C cat pickup, collision, nest input lock/return, witch approach, dialogue, solid doorway, timed spore cutaway, cat actions, three mushroom
landings, revisit, pond traversal and reset tests. No real PS1 hardware tested, no original video/audio/BIOS
included. No copyrighted music reconstructed. Video-derived C lettering only
is retained, as explicitly documented; public reference screenshots not
embedded.

PSn00bSDK v0.24 (GCC MIPS 12.3, mkpsxiso 2.03): install its official release
with tools/bootstrap.sh or set SDK in Makefile. make builds EXE, make disc
builds BIN/CUE. bash tools/test.sh exercises normal controller input through
PCSX-ReARMed via libretro and reads trace data without game RAM writes.
Generated headers included; rebuilding does not require the source footage.
Source video required only to regenerate the C title texture.

## Evidence

docs/video01-analysis.md, forest-local-study.md, video02-analysis.md,
video03-analysis.md, video04-analysis.md, video05-v1-analysis.md,
video06-cat-reference.md and video07-museum-duplicate.md describe the separate references.
press-reference-notes.md, press-reference-provenance.csv and the supplemental
press-additional-* and press-third-pass-* and user-image-comparison files give surviving
still-image sources, exact links, dates and classification (42 unique static
references, not counting video frames). We do not have
a verified contemporaneous PS1 print-magazine press screenshot. No exact
original level, sequence order, character mesh, or timings claimed recovered.

### v0.97 — ochre floor and shadow study

Independently refined early Area 6/1/7 ground from C835–850 reference. Warm ochre tile, irregular vertex-light shadows near rocks/roots; five local palette comparisons improve (aggregate 1632→784), 23 paired native views. Geometry, movement, collision, other atlas words and prior rendering remain unchanged. 240 controller checks per format, 3328 stress updates with zero rejected submissions, 400 sampled HUD masks. [Evidence notes](docs/sand-ground-c-v097.md).

### v0.98 — layered early and mossy late rocks

Independently authored native irregular rock rings and dedicated 96×64 indexed RGB555 slate/pale/moss atlas based on C842–850 and C876–905. Exact collision height and footprint retained. 33 paired views per format, 32 changed only on actual rock support. An experimental 120→100 update regression on the former plant route was corrected by conservative visibility and outward face culling; final 120/600 VBlanks restored. 240 controller checks, 3584 stress updates and 424 sampled HUD masks. [Evidence notes](docs/sand-rock-c-v098.md).

### v0.99 — human Alice model priority

New independent cheek/jaw geometry, broad angular swept locks, narrower curved band, tall green-eye open/blink textures, more flared trouser cuff. Body shared across five documented areas and head also used by wing rider. Eight equal-idle-phase native controller views; 25,315 changes restricted to character support, unchanged background/HUD; native red span rear 91→113 and front 77→95. No source pixels or original mesh recovered. 240 controller checks each; prior verified gameplay and stress pace retained. [Evidence notes](docs/alice-model-priority-v099.md).

### v0.100 — tapered Bat and boots

Refined the shared human Alice Bat into a tapered olive timber body, angular silver collar and faceted end, with retained axial grip/end and attack/ride logic; boots have broader cyan cuff and slight outward orientation retaining ankle/ground contact. One previously unused 16×32 atlas panel is regenerated, all other words exact. Eight actual equal-absolute-frame controller angles; 15,038 changes solely Bat/boot support. 240 controller checks and 3584 stress records per format, no rejected GPU submissions, unchanged pace. [Evidence notes](docs/alice-bat-boot-priority-v100.md).

### v0.101 — local reflected actor light

Cool shadow in Area13, warm/dark lunar pools, warm/carmine fire cast, independently applied only to actual emitted F3/FT3 human model RGB. Damage flash, geometry, gameplay and environment unaffected. Earlier per-triangle trial slowed unlit sandy route120→100; final bounded packet path retains120/600 VBlanks. 82 native changed views, 322334 pixels on actor support, all other matched views and HUD exact. 240 controller checks and3584 stress records each. [Evidence notes](docs/alice-local-light-priority-v101.md).

### v0.102 — shared human movement poses

Source-guided wider stepping motion, alternating foot lift and bent knees, subtle free-arm swing, connected forward upper-body lean and airborne tuck, preserving root movement, jump/landing and controls. 31 controller-driven matched motion views per format, 24 changing exclusively on visible model support; 274 unrelated full-suite screens exact, 3,584 stress updates each without rejected GPU submissions. [Evidence notes](docs/alice-gait-priority-v102.md).

### v0.103 — coherent environment and illumination integration

Twelve independent native studies of the sandy clearing, fiery interior and lunar eclipse are integrated with the current human Alice model. Irregular bark, later ochre floor lighting and pale flank, smoky fire materials, corrected visible side boundary, forms and eclipse relief/clouds, with lossless lunar atlas compression. 240 controller verifications per format, 39 preserved fixed-phase human model images and 4,864 matched stress updates per format, zero rejected GPU submissions. [Evidence notes](docs/environment-integration-v103.md).

### v0.104 — carved lunar masonry and floor materials

Source-guided broad uneven native wall blocks, deep seams, asymmetric relief and irregular ochre floor slabs; geometry, collision, original lighting field, actor models and eclipse state unchanged. 56 paired actual native corridor views each, 3,297,023 differences restricted to stone support; 768 orbit updates plus earlier 4,864 stress records, zero rejected GPU submissions, 39 preserved human model poses. Selected local color crops 2,981 → 2,680, 4/5 improve; floor still requires illumination calibration. [Evidence notes](docs/moon-masonry-v104.md).

### v0.105 — lunar local light field

Native independent wall/floor color grids, interpolated light on stone surfaces, wall attenuation and existing actor bilinear light. Unchanged geometry/materials and controls. 56 paired corridor views each; 3,747,864 changes restricted to lighting support, neutral images and HUD exact. 768 orbit records plus prior 4,864 stress updates, 39 human model poses and 240 controller checks per format. A performance regression was corrected; entry 120/600 and room/side 150/600 restored. Selected color distance 2,680 → 1,611, 4/5 crops improve. [Evidence notes](docs/moon-lightfield-v105.md).

### v0.106 — witch model silhouette and gestures

Independently authored tapered hair rings, offset bun, darker vertex ridges, wider coat/sleeve geometry and longer articulated fingers following C350/377/379. 44 matched native views each, 40,222 model-only pixel changes; neutral backgrounds and game state exact. 240 controller checks, earlier 5,632 stress records, 39 human poses and actual dialogue pace 300/600 VBlanks retained. [Evidence notes](docs/witch-model-v106.md).

### v0.107 — skeletal riddle speaker

Independent source-guided skull, dark sockets, pale collar, short ragged coat, elongated curved bones and subdued hat from C542–546. 268 same-tick paired actual model-off diagnostic views each, 824,681 changes solely speaker support; 455 timed updates and 1,020 VBlanks exact. 240 controller verifications, 5,632 prior stress records and 39 human/44 witch poses retained. [Evidence notes](docs/riddle-model-v107.md).


## Milestone v0.108: riddle hut architecture

Later PS1 reference C542–548 shows a dark broad eave, mottled horizontal warm shingle roof, bent chimney, weathered slate/teal left panels, warm orange right panels and dark arched entry. The independently authored low-poly geometry and four native 64 × 64 indexed RGB555 tiles refine those local features without importing source pixels. The tiles occupy previously free VRAM; the original architecture, topology and material remain unknown. The existing timed sequence, speaker and captions remain intact. Small scheduling corrections preserve the previous native cue pace.


409 real paired same-tick views per format; 2,490,841 changes confined to hut support, 455 updates and 1,020 VBlanks preserved. All 240 controller checks and the previous 5,632 stress updates remain exact. See docs/riddle-hut-v108.md.


## Milestone v0.109: Riddle scene tapered forms

The irregular six-sided golden forms flanking the hut now use a more faithful tapered silhouette, muted olive shadows and native 32 × 64 indexed texture. Their observed screen placement is refined; exact identity and original world positions remain unknown.

409 same-tick scene views; 1,395,781 changes confined to the two model-support regions. The left visible mask area changes 2,979 to 1,625 pixels (source 1,648), and right 2,875 to 1,463 (source 1,527) in the selected framing. These are local silhouette measures, not global fidelity. Full suite 240 per format. See docs/riddle-cones-v109.md.


## Milestone v0.110: Riddle dialogue UI

Two dialogue pages now use independently hand-authored, irregular blue-white PS1-style letterforms, sequential line revelation and a translucent dark band. The original source typography and exact reveal timing are unknown; the visibility and timing study follows the source without copying its pixels.

409 matched scene ticks per format, 290 visibly altered frames and 6,855,228 changes confined to the caption region; 5,760 quiet band pixels verify the exact native quarter-darkening method. Line revelation is sequential and complete. Full suite 240 per format. See docs/riddle-dialog-v110.md.


## Milestone v0.111: Winged rider visual model

The rear humanlike silhouette from C174–205 now has asymmetrical, articulated red/gold appendages, a shorter lower head, pale collar and a more subdued facial band. The appendages have independent low-poly geometry and native material. Exact identities and the original animation rig remain unknown.

67 actual fixed-phase matched views and 903,266 changes confined to the rider support. The neutral image and tether, orb and existing gameplay states are exact. Selected local palette distance 401 to 113; no overall fidelity claim. Full suite 240 per format. See docs/wing-model-v111.md.


## Milestone v0.112: Local forest illumination

The early winged route uses native Gouraud shaded textured polygons, dark forest surroundings and localized white/gold orb illumination with a cooler cyan strip during movement. Existing geometry, textures, depth order, UVs and player behavior remain unchanged. Actual original lighting equations are unknown.

67 actual paired views and 2,998,987 changes confined to the local illumination support. Neutral rendering and game state are exact. Three of four selected local palette samples improve, with one cyan sample still pending. Full suite 240 per format. See docs/wing-light-v112.md.


## Milestone v0.113: Native bark and forest floor materials

Two independently authored opaque 64 × 64 native texture tiles refine dark teal floor and organic moss bark from C178/205/210. The local light palette is adjusted to preserve the original-style deep green shade and localized cyan illumination. Other atlas words and game state remain exact.

67 actual paired views, 2,609,324 changed pixels confined to the bark/floor support; independent neutral renders exact. All four selected local palette samples improve, aggregate distance 1,059 to 544, not an overall fidelity score. Full suite 240 per format. See docs/wing-material-v113.md.


## Milestone v0.114: Sculpted tree trunks and roots

The early forest trees feature more irregular four-ring flared trunks, taper and five raised textured root buttresses. Actual gameplay centers, collision radii, existing occlusion guard and lighting remain unchanged; root extents stay within earlier bounds.

67 actual paired views, 1,809,943 pixel changes confined to tree support. Independently suppressed rider diagnostics confirm all 415,595 formerly visible rider-support pixels remain visible with 1,193 additional support pixels in five views. No new rider occlusion. Full suite 240 per format. See docs/wing-trunk-v114.md.


## Milestone v0.115: Luminous round orb

The bright white/gold form from C174–218 now uses independent native camera-facing faceted geometry, an uneven amber rim, warm shading and a pale luminous core with a subtle pulse. Existing orb coordinates, distinct leading shape, tether anchor and local light center remain unchanged. The source object identity and original effect implementation are unknown.

67 actual paired views, 88,759 changes confined to orb support; independently suppressed orb images are exact. A separate transition holdout preserves page-6 acceptance with stationary rider and first translated frame at z14, including previous camera values. This verifies existing reconstruction behavior, not original source timing. Full suite 240 per format. See docs/wing-orb-v115.md.


## Milestone v0.116: leading form

The distinct dark leading form now uses independently authored elongated brown segmented volumes, a warm raised taper and selected pale angular highlights from C174/C205/C215/C230. The original form identity and anatomy remain unresolved. Existing orb, tether anchor, illumination and gameplay are preserved. An initial higher-polygon crest caused an update-rate regression; the final optimized six-sided seven-ring crest restores the earlier pace.

67 actual fixed-phase matched views and 26,906 changes confined to the leading-form support per format; model-off backgrounds identical. Independent tether-only suppression confirms every one of the 2,022 previously visible tether pixels retains the same location and color, including steer, jump, knockdown and recovery. The page-six acceptance and first translated frame retain previous camera and root states. Full suite 240 per format. See docs/wing-leader-v116.md.


## Milestone v0.117: forest tutorial UI

All six forest tutorial pages now use independently hand-authored blue-white irregular letterforms, sequential per-row revelation and a dark translucent band. Existing previously transcribed content and 60-VBlank acceptance rule are retained; exact original timing and font data remain unknown. The native reveal completes every line before the existing acceptance gate, with no imported source pixels.

67 actual fixed-phase matched views, 388,567 changes confined to the caption band across 37 changed views; neutral scenes and non-tutorial views exact. A separate 150-view native reveal route verifies ordered starts/completions, exact line extents, 1,439,174 caption-band-only changes, and unchanged stationary acceptance/first gameplay state. All 186 sampled moving updates remain free of GPU rejects and the 200/600 idle pace is preserved. Full suite 240 per format. See docs/wing-dialog-v117.md.


## Milestone v0.118: late tunnel material

The late forest tunnel now uses an independently authored opaque 64 × 64 RGB555 material with rough longitudinal red/amber ridges, deep contrast and a changing warm cast near the fire opening, based on C249–251. The sign and dust textures are exactly retained; tunnel geometry, camera and gameplay remain unchanged. Two initial trial variants were rejected for slower actual native updates. The final cached strip tint restores the exact former pace.

68 fixed-phase late-route views, 29 visibly altered, 570,419 changed pixels constrained to tunnel surface support. Surface-off neutral renders and all actual gameplay states exact. The standalone controller route preserves 329 updates in exactly 1,133 VBlanks, peak packet usage 42,152 bytes with zero rejects and the terminal Continue menu. All 67 preceding wing rider/UI captures remain exact. Full suite 240 per format. See docs/wing-tunnel-material-v118.md.


## Milestone v0.119: late tunnel geometry

The late forest tunnel now has an irregular shared 12-vertex cross section, a lower visible roof and two floor columns using native FT4 polygons with near-plane clipped FT3 fallback. This reduces the previous discontinuities and pronounced affine zigzags without changing gameplay or collision. An initial candidate obscured the rider boots; redundant near-ground wall facets were removed and independent visibility tests now pass. The original source geometry remains unknown.

68 fixed-phase late-route views, 29 visibly altered, 522,720 changes constrained to tunnel surfaces. All 435,140 formerly visible rider-support pixels remain visible in actual RGB; the 339 mask-only differences are identical rendered colors, not lost visibility. The same 329 gameplay updates now use 1,128 instead of 1,133 VBlanks, with unchanged peak packet usage 42,152 bytes and zero rejects; terminal Continue intact. All 67 preceding rider/UI captures remain exact. Full suite 240 per format. See docs/wing-tunnel-shape-v119.md.


## Milestone v0.120: late tunnel flame opening

The late tunnel opening now uses independently authored transparent native flame ribbons with irregular vertical red/orange edges, bright yellow cores and a curved upper opening, inferred from C249–251. The former unused lower-right 64 × 64 atlas tile is used without changing other atlas words. Ground-level flame light no longer incorrectly obscures boots; the effect tapers near the exit as a visual estimate from the observed cut, not an original trigger. Outdoor arches, camera and gameplay remain unchanged.

68 fixed-phase late-route views, 28 visibly altered, 139,775 pixel changes solely in the tunnel flame support. Independent rider suppression measures 429 actual peripheral wing-tip occlusion pixels in two pass-through frames and 5,148 additional rider support pixels; no new visible central head, torso or boot occlusion. The same 329 gameplay updates now use 1,110 instead of 1,128 VBlanks, with unchanged peak packet usage 42,152 bytes and zero rejects; terminal Continue intact. All 67 preceding rider/UI captures remain exact. Full suite 240 per format. See docs/wing-tunnel-flame-v120.md.


## Milestone v0.121: tunnel illumination

The tunnel surfaces now use an independently authored darker entrance, red interior phase and asymmetric amber/gold cast near the fire opening, based on C249–251. The sign and dust texture words, tunnel geometry, flame, camera and gameplay are all unchanged. The source light phase is an approximation, not a recovered original animation.

68 fixed-phase late-route views, 29 visibly altered, 411,831 pixel changes confined to tunnel surfaces. The same 329 gameplay updates remain exactly 1,110 VBlanks, peak packet usage 42,152 bytes with zero rejects. Five selected local RGB quantile comparisons improve in aggregate from 1,889 to 1,332; viewpoints differ, so this is not a global fidelity score. All 67 preceding rider/UI captures remain exact. Full suite 240 per format. See docs/wing-tunnel-light-v121.md.


## Milestone v0.122: golden ground motif

The broad golden ground motif visible in C248 is now represented by an independently authored rough radial 64 × 64 RGB555 texture, an irregular cutout and four native flat ground quadrants. Its exact source identity, elevation and lighting are unknown, so the existing collision height and all gameplay remain unchanged. The earlier more costly fan was rejected; the final quadrants preserve the previous update pace.

68 fixed-phase late-route views, seven visibly altered, 141,064 pixel changes confined to golden floor support. All 440,025 previously visible rider-support pixels remain visible, and the same 329 gameplay updates remain exactly 1,110 VBlanks, peak packet usage 42,152 bytes with zero rejects. Three selected local C248 RGB quantile distances change 1,795→73, 1,834→114, 1,856→151; viewpoint differs, not a global fidelity score. All 67 preceding rider/UI captures remain exact. Full suite 240 per format. See docs/wing-gold-floor-v122.md.


## Milestone v0.123: red heart and leafy base

The bright red angular heart and lime-green leafy base visible to the rider’s right in C247 are now represented by an independently authored low-poly two-lobed silhouette, beveled visible side and five leaf lobes. Placement and visual culling after passage are estimates from the footage; the original function, reward and full geometry remain unknown. The existing seen state, HP, controls and route are unchanged.

68 fixed-phase late-route views, 17 visibly altered, 14,370 changes constrained to heart/leaf support. All 440,025 previously visible rider-support pixels remain visible, with 1,263 additional pixels. The same 329 gameplay updates remain exactly 1,110 VBlanks, peak packet usage 42,152 bytes with zero rejects. All 67 preceding rider/UI captures remain exact. Full suite 240 per format. See docs/wing-heart-v123.md.


## Milestone v0.124: warning signs

The two existing warning signs are now independently modeled as irregular tilted lime/yellow planks, narrow leaning tan posts and uneven red bitmap lettering based on the visible C240 “Danger!” motif. The right 64 × 64 atlas tile changes while the tunnel/dust words, placements and all gameplay remain unchanged. Exact original sign layout and texture are unknown.

68 fixed-phase late-route views, 35 visibly altered, 38,286 changes constrained to sign support. Of the 67 preceding views, 65 remain exact; two at sign approach have 891 sign-only changes. All 441,288 previously visible rider-support pixels remain visible. The same 329 gameplay updates remain exactly 1,110 VBlanks, peak packet usage 42,152→42,072 bytes with zero rejects. Earlier idle pace and 186 sampled advances remain exact. Full suite 240 per format. See docs/wing-sign-v124.md.


### v0.125 outdoor flame arches

The outdoor arches visible in C232 are now represented by independently authored irregular red/orange flame ribbons with a narrow hot yellow streak. The existing flame atlas, centers, collision and hazard logic remain unchanged; exact original shapes and flame timing are unknown. 68 native late-route views, 31 changed, 56,020 pixels confined to the outdoor arch support; 60 of 67 earlier views exact, with 3,040 changes confined to the seven approach views. Rider support changes from 441,288 to 441,381 pixels, with 712 losses and 805 additions inside the flame mask, including 36 losses in the central screen strip. This is measured physical overlap, not a claim of identical visibility. The same 329 actual moving updates take exactly 1,110 VBlanks; packet peak 42,072→42,360 bytes, zero rejects. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [evidence notes](wing-outdoor-arch-v125.md).


### v0.126 outdoor stumps

The two existing outdoor stumps are refined from C242 with independently authored irregular three-ring bark meshes, muted olive cut surfaces, reddish bark fissures and asymmetric dark-to-warm shading. The new packed 64 × 64 RGB555 tile contains both bark and cut surface. Existing centers and collision radii, controls and route are unchanged; exact original dimensions, shading and hidden geometry are unknown. 68 native late-route views, 41 changed, 80,968 pixels confined to stump support; 64 of 67 earlier views exact, with 660 changes confined to the three approach views. Rider support changes from 441,381 to 441,345 pixels: 44 mask losses (43 exact rendered color and one visibly changed stump-overlap pixel), eight additions. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,360→42,328 bytes, zero rejects. Selected source-local RGB distances warm bark 277→133, cut top 1004→89 (not global fidelity). Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format. Static _end changes from 0x801efe90 to 0x801f2010; approximately 57 KiB remains to the end of physical RAM, including stack/heap.

See [evidence notes](wing-stump-v126.md).


### v0.127 lossless wing atlas optimization

The existing wing-forest RGB555 atlas now uses two exact 8-bit dictionaries, one per 128 × 64 half. The existing aligned texture upload scratch surface is reused, and all 16,384 original texture words are restored exactly to the same VRAM coordinates. The atlas payload falls from 32,768 to 16,980 bytes; linked static RAM savings are 15,504 bytes (_end 0x801f2010→0x801ee380). This is a lossless technical optimization, not a graphics redesign. The same 67 early and 68 late actual views are byte-identical per format, as are the traced states, 200 idle updates over 600 VBlanks, 186 sampled advances, and 329 moving updates over 1,110 VBlanks. Zero packet rejects; all 240 controls per format, 5,632 earlier stress updates and 39 human/44 witch/409 riddle poses remain exact. The host decoder verifies original RGB555 words, bounds and canaries; the independent generator reproduces the header byte-for-byte. Approximately 71 KiB remains to the end of physical RAM including heap and stack, versus about 56 KiB before.

See [evidence notes](wing-indexed-v127.md).


### v0.128 late exterior green lighting

The later outdoor forest floor now carries a rich localized green illumination pool based on C240–241, with a smooth fade before the tunnel. This changes only the native floor vertex lighting; the existing textures, meshes, actor and gameplay remain unchanged. The precise recorded spatial and timing correspondence remains an estimate. 68 native late-route views, 45 changed, 1,164,561 changes confined exclusively to floor support, all 441,345 prior rider-support pixels retained. All 67 early views and states remain byte-identical. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,328→42,384 bytes, zero rejects. Selected source-local RGB distance C240 191→26 and C241 257→69, not global fidelity. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [evidence notes](wing-late-green-v128.md).


### v0.129 golden bark material

One existing right-hand trunk is refined with independently authored ochre bark, bent broad ridges, dark knots and asymmetric local gold illumination based on the conspicuous golden trunk visible in C240. Its 64 × 64 RGB555 tile uses a 139-entry native indexed dictionary. The existing tree geometry, center, roots, collision and controls are unchanged; its exact placement and original texture remain unknown. The source branch is not yet reconstructed. 68 native late-route views, 25 changed, 143,404 changes exclusively in selected trunk support; 63 of 67 early views exact, four approach views with 7,989 trunk-only changes. All 441,345 prior rider-support pixels remain visible. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,384→42,728 bytes, zero rejects. Selected source-local RGB distances 767→122 and 596→66 (not global fidelity). Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format. Static _end 0x801ee4b0→0x801ef940, about 65 KiB to RAM end including heap/stack.

See [evidence notes](wing-warm-trunk-v129.md).


### v0.130 golden trunk side branch

The prominent side branch on the golden right-hand trunk visible in C240 is represented by six independent native textured triangles, with a broad angular root, rising taper and a visible side bevel. The existing bark material, trunk, terrain and all collision and controls remain unchanged. Exact source branch depth, placement and hidden geometry remain unknown. 68 native late-route views, 25 changed, 11,594 changes within the added branch support; 63 of 67 early views exact, with four approach views and 640 branch-only changes. Removing the inserted branch restores exact previous source and byte-identical native EXE. All 441,345 prior rider-support pixels remain visible. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,728→42,920 bytes, zero rejects. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [evidence notes](wing-warm-fork-v130.md).


### v0.131 airborne appendage pose

The two red appendages now blend smoothly from the existing swept pose to a tall tapered raised pose using the current native jump height. The visible rising silhouettes in C238.75, C239.75–240 and C242.25 guide this independent animation; their exact original identity, rig and input remain unknown. Head, body, topology, materials, ground pose, jump physics and controls are unchanged. 67 early native views, five changed with 18,365 appendage-only pixels; 68 late views, seven changed with 25,223 appendage-only pixels. Neutral appendage-off diagnostic scenes and actual gameplay states are exact. At the selected native apex, the visible appendage mask changes from 141×75 to 59×91 pixels, establishing the intended horizontal-to-raised silhouette, not exact source scale. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,920 bytes unchanged, zero rejects. Earlier idle 200/600 and 186 advances exact. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [evidence notes](wing-air-pose-v131.md).


### v0.132 airborne red light

An approximate saturated red light is applied to the already-authored raised appendages in the late outdoor passage, based on the red panels visible in C240 and C242.25. It blends with native jump height and preserves the exact existing RGB555 texture, geometry, UVs, ground pose, controls and jump physics. Source lighting intensity and its original spatial timing are unknown. All 67 early route views remain exact. Seven of the 68 late views change, with 7,661 altered pixels exclusively in the appendage mask; every visible appendage mask remains identical. The appendage-off diagnostic recompiles byte-identically. Selected source red-pixel RGB distances C240 147→126 and C242.25 375→128, local color comparisons only. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,920 bytes unchanged, zero rejects. Earlier idle 200/600 and 186 advances exact. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [evidence notes](wing-air-red-v132.md).


### v0.133 broader raised silhouettes

The raised red appendages now have a broader flared lower section and shorter angular tapered points, based on the visible silhouette in C242.25. Only six vertex targets of the existing raised-pose blend change; root attachments, red lighting, texture, UVs, topology, ground pose, controls and jump physics are preserved. Exact original scale, rig and identity remain unknown. 67 early native views, five changed with 11,658 appendage-only pixels; 68 late views, seven changed with 15,061 appendage-only pixels. The neutral appendage-off diagnostic recompiles byte-identically. At the selected native apex the visible mask changes from 59×91 to 81×67 pixels, approaching the broader C242.25 visible-crop aspect (159×111) without an exact scale or viewpoint claim. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,920 bytes unchanged, zero rejects. Earlier idle 200/600 and 186 advances exact. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [evidence notes](wing-air-broad-v133.md).


### v0.134 local rear hair and shoe lighting

The rear hair and shoes now share a localized warm red cast during the late raised pose, guided by C242.25. Existing skin, clothing, headband, geometry, textures, UVs and physics remain unchanged. The effect uses the current native jump height and an estimated late path region; original light timing is unknown. All 67 early route views are exact. Seven of the 68 late views change, with 4,403 changes solely within hair/shoe support; neutral head/shoe-off scenes are exact. Three diagnostic mask pixels coincide with background color, not a geometry change. Selected source red-pixel RGB distances head 416→80.75 and shoes 287→90, local color comparisons only. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,920 bytes unchanged, zero rejects. Earlier idle 200/600 and 186 advances exact. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [evidence notes](wing-rider-red-v134.md).


### v0.135 bent orange stalk

The small bent orange stalk with a broad green crown visible to the right of the stump in C242/C242.25 is represented by an independent low-poly model with an angular bend, small side nub and six textured tilted crown facets. Its approximate placement outside the accepted lane is estimated from the footage. The source identity, hidden geometry and interaction are unknown; no new collision or pickup rule is assigned. All 67 early route views and all 332 common full-suite root frames remain exact. Six of 68 late views change, with 13,254 pixels in the new model support. All 433,826 prior rider-support pixels remain visible; removing the decorative model restores byte-identical prior source and EXE. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,920 bytes unchanged, zero rejects. Earlier idle 200/600 and 186 advances exact. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [evidence notes](wing-sapling-v135.md).


### v0.136 faceted gold crystals

The six existing golden shapes in the late outdoor passage are refined as vertically tapered faceted crystals with bright shoulders, amber interiors and a pointed lower end, guided by C237–243. Their native modeled radius increases while the existing pickup centers, rotation, bob, interaction radii, rewards and controller behavior remain unchanged. Exact source dimensions and hidden geometry remain unknown. 68 native late-route views, 55 changed with 7,467 changes exclusively in crystal support. Seven of the 67 early approach views change with 896 crystal-only pixels. All 433,826 prior rider-support pixels remain visible; the neutral gem-off diagnostic recompiles byte-identically. At the selected native view the largest visible crystal mask changes from 13×10 to 21×27 pixels, a broader vertically tapered profile, not an exact source scale claim. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,920 bytes unchanged, zero rejects. Earlier idle 200/600 and 186 advances exact. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [evidence notes](wing-crystal-v136.md).


### v0.137 riddle panorama flanking cliffs

The riddle panorama in area 6/1/5 now has two independently authored thick flanking rocky islands with irregular strata, green rims and tapered lower profiles, based on C542/C548. A new 32 × 64 indexed cliff material occupies the unused half of the cone atlas; all existing cone RGB555 words are preserved exactly. The source island coordinates and topology remain estimates. Conservative back-facing strip culling restores the previous measured cutscene pace. All 409 matched actual panorama views change, with 4,850,348 changes restricted to the two cliff supports; neutral cliff-off scenes and all 455 actual states are exact. 455 updates over 1,020 VBlanks, peak 53,052 bytes, zero rejects and existing tutorial entry exact. Selected right cliff C542 local RGB distance 606→109, not global fidelity. The separate foreground-off diagnostic was not phase-aligned with production because removing foreground cost accelerated updates; no exact foreground visibility-mask claim is made from it. All 135 wing early/late route views and states, 5,632 earlier stress updates and 39 human/44 witch poses remain exact per format; 240 controller checks per format. Static _end 0x801f0bb0→0x801f1ba0.

See [evidence notes](riddle-landscape-v137.md).


### v0.138 skeletal riddle speaker head

The skeletal riddle speaker now has a narrower angular jaw, more separated dark eye sockets, visible cream brow, protruding muzzle and small dark nasal opening based on the close C542–546 footage. Only the independent native skull geometry/colors change; the hat, coat, limbs, dialogue, animation timing and controls remain unchanged. The source rig and exact original proportions are unknown. All 409 matched actual panorama views change, with 70,283 changes restricted to skull support; neutral skull-off diagnostics recompile byte-identically and all 455 actual states are exact. 455 updates over 1,020 VBlanks, peak 53,052 bytes, zero rejects and existing tutorial entry exact. Selected native pale brow pixels 20→72 and dark nasal pixels 0→7, directional visual cues, not a global fidelity score. All 135 wing early/late route views and states, 5,632 earlier stress updates and 39 human/44 witch poses remain exact per format; 240 controller checks per format.

See [evidence notes](riddle-skull-v138.md).


### v0.139 red robe and ragged hem

The skeletal riddle speaker now has a broader, independently modeled red robe with distinct vertical shaded panels and irregular dark hanging cloth strips, guided by C542–546. Only the coat mesh and colors change; skull, hat, collar, limbs, dialogue, animation timing and controls remain unchanged. Exact original material and proportions remain unknown. All 409 matched actual panorama views change, with 287,501 changes restricted to coat support; neutral coat-off diagnostics recompile byte-identically and all 455 actual states are exact. 455 updates over 1,020 VBlanks, peak 53,052 bytes, zero rejects and existing tutorial entry exact. Selected native robe mask width 39→45 pixels, dark hem pixel cue 195→432, directional visual cues, not exact source scale. All 135 wing early/late route views and states, 5,632 earlier stress updates and 39 human/44 witch poses remain exact per format; 240 controller checks per format.

See [evidence notes](riddle-coat-v139.md).


### v0.140 yellow-green collar and bone-like pendant

The skeletal riddle speaker now has a broader horizontal yellow-green collar, pale angular shoulder ornaments and a larger bone-like chest pendant with two separated dark sockets, guided by C542–546. Only collar/pendant geometry and colors change; skull, robe, hat, limbs, dialogue, animation timing and controls remain unchanged. Exact source identity, dimensions and attachment are unknown. All 409 matched actual panorama views change, with 77,775 changes restricted to collar/pendant support; neutral diagnostics recompile byte-identically and all 455 actual states are exact. 455 updates over 1,020 VBlanks, peak 53,052 bytes, zero rejects and existing tutorial entry exact. Selected native dark pendant pixels 1→32 and yellow-green band pixel cue 73→98, directional cues only. All 135 wing early/late route views and states, 5,632 earlier stress updates and 39 human/44 witch poses remain exact per format; 240 controller checks per format.

See [evidence notes](riddle-collar-v140.md).


### v0.141 dark upright form and pale tip

A dark two-segment angled upright form with a pale irregular illuminated tip is independently modeled beside the riddle speaker’s right-hand gesture, guided by C542/C548. The attachment, hidden geometry, identity and function remain uncertain; no new interaction is inferred. Previous actor geometry, dialogue, animation timing and controls remain unchanged. 403 of 409 matched actual panorama views change, with 129,038 changes within the added model support; omitting the new model restores byte-identical prior source and EXE. All 455 actual states are exact. 455 updates over 1,020 VBlanks, peak 53,052 bytes, zero rejects and existing tutorial entry exact. Selected native view has 98 pale tip and 602 dark shaft changed pixels, directional cues only. All 135 wing early/late route views and states, 5,632 earlier stress updates and 39 human/44 witch poses remain exact per format; 240 controller checks per format.

See [evidence notes](riddle-staff-v141.md).


### v0.142 wider normal Alice eyes

The normal Alice face now uses independently redrawn wider angular eye openings, cream sclera, broader green irises and pupils, with matching blink artwork based on C730 and user-supplied PS1 stills. Only 841 face and 423 blink RGB555 words change; the opaque texture, geometry, material of the Bat, clothing, controls and animation timing remain otherwise unchanged. The shared normal face is used in several recreated areas, so scope is verified across all native routes. For each format 1,308 actual route views are matched, 441 changed with 130,120 changes confined exclusively to visible face support, verified against a common opaque neutral face diagnostic. All 5,632 stress update records, 135 wing records, 39 human poses, 44 witch poses and 455 riddle states are exact; the 409 riddle views and all 68 late wing views remain byte-identical. Across 332 matching full-suite views, 83 change with 14,758 face-only pixels and 249 remain exact. The selected native front view has broader connected green iris components; no exact source scale or global fidelity claim. Full 240 controls per format, no packet rejects.

See [evidence notes](human-eyes-v142.md).


### v0.143 pale angular hands

The independently modeled normal Alice hands now use ivory angular palms, shorter wrapped fingers on the Bat-grip side, and longer separated finger lobes and an opposing thumb on the free side, guided by C730 and user-supplied PS1 stills. Only the hand draw call changes; wrist/grip coordinates, animation, other assets, collision and controls remain unchanged. Exact original glove material and hidden geometry remain unknown. For each format 1,308 paired route views were compared; 634 changed, with 57,058 changed pixels. The common omitted-hand diagnostic is source-identical and the phase-labelled routes remain tightly localized. All actual gameplay/pose records match after removing only render-work counters, and all 5,632 stress updates have zero rejects. Peak escort packet usage changes 101,212→101,232 bytes (capacity 114,688); other sampled peaks decrease. All 135 wing and 44 witch views and all 409 riddle views are byte-identical; actual riddle pace is unchanged at 455 updates over 1,020 VBlanks. The omitted diagnostic alone changes one guest update there; its full-suite flying pose captures are not assumed phase-matched. The actual versions retain 332 matching full-suite views, 198 with 9,565 changed pixels (maximum 146 per view), 134 exact. 240 controller checks per format completed for both actual and omitted builds. Selected native front view shows 39 and 47 pale visible hand pixels; source direction, not scale or total fidelity.

See [evidence notes](human-hand-v143.md).


### v0.144 compact angular ponytails

Normal Alice now has more compact, taller, angular red-orange ponytail lobes, based on C730 and user-supplied PS1 stills. The independently authored cross-section and centerline change, while the tied roots, existing hair texture, sway, head, face, gloves, other assets, movement and controls remain unchanged. Exact original geometry and proportions remain unknown. For each format 1,308 paired route views were compared; 681 changed with 1,391,564 changed pixels. All gameplay, pose and packet records remain byte-identical, including 5,632 stress updates with zero rejects. All 135 wing and 44 witch views and all 409 riddle views are unchanged. The eight absolute-frame human orbit views have independently verified head-local omission-diagnostic support. Across 332 matching actual full-suite views, 200 change with 255,922 pixels (maximum 3,914 in one view), 132 remain exact. Full 240 controls per format. The compact silhouette is a source-guided directional refinement, not a recovered model or exact source scale.

See [evidence notes](human-tail-v144.md).


### v0.145 separated red forehead locks

Normal Alice now has more individually tapered red-orange forehead locks and visible cream wedges with brows between the tips, based on C730 and user-supplied PS1 stills. Only 1,367 open-face and 1,370 blink RGB555 words change in rows 0–32; the independently authored opaque face palette, eye artwork below, other geometry, Bat materials, animation and controls remain unchanged. Exact original artwork remains unknown. For each format 1,308 paired route views were compared; 711 changed with 147,545 changed pixels on the shared face texture support studied using a common opaque neutral face. All gameplay, pose and packet records remain byte-identical, including 5,632 stress updates with zero rejects. All 44 witch and 409 riddle views are unchanged. Small face differences appear in 43 late wing views (120 pixels total) and 60 earlier wing views (218 pixels total); their state and timing remain exact. Across 332 matching controller-suite views, 213 changed with 20,811 pixels and 119 remain exact. All 240 control checks per format pass. Generator reproduces exact RGB555 words on replay; no recovered original art or global fidelity claim.

See [evidence notes](human-fringe-v145.md).


### v0.146 taller green eye opening

Normal Alice now has more vertically elongated green eye openings and irises, with narrower pupils and retained highlights, based on the profile in C730 and user-supplied PS1 stills. Only 852 open-face and 426 blink RGB555 words change in rows 20–46; the v0.145 forehead locks, Bat materials, geometry, animation and controls remain unchanged. The native right frontal iris component is taller and coherent, while the left retains some pixel-level separation; this remains a directional refinement rather than recovered art. For each format 1,308 paired route views were compared; 451 changed with 129,343 changed pixels, checked with the exact common opaque neutral face diagnostic. All gameplay, pose and packet records remain byte-identical, including 5,632 stress updates with zero rejects. All 44 witch and 409 riddle views are unchanged. Across 332 matching controller-suite views, 85 changed with 15,032 pixels and 247 remain exact. All 240 control checks per format pass. Generator reproduces exact RGB555 words on replay; no recovered original art or global fidelity claim.

See [evidence notes](human-eye-vertical-v146.md).


### v0.147 tapered pale forearm cuffs

Normal Alice now has a tapered ivory lower-forearm cuff continuous with the independently modeled pale hand, guided by C730 and user-supplied PS1 stills. The same six-sided primitive budget is redistributed from a capped bare forearm to two bands with overlapping adjacent arm and hand endpoints; wrist/grip, animation, other geometry, texture, collision and controls remain unchanged. Exact original glove material and hidden geometry remain unknown. For each format 1,308 paired route views were compared; 582 changed with 23,080 changed pixels. All gameplay and pose records match after removing only render-work counters, and all 5,632 stress updates have zero rejects. Peak escort packet use changes 101,232→101,272 bytes (capacity 114,688); other sampled peaks change slightly or remain exact. All 135 wing and 44 witch views and all 409 riddle views are unchanged; actual riddle pace remains 455 updates over 1,020 VBlanks. The eight absolute-frame human orbit views have independently verified forearm-local omission-diagnostic support. Across 332 matching actual controller-suite views, 184 changed with 4,994 pixels (maximum 111 per view), 148 remain exact. 240 controller checks per format pass. No recovered original geometry or global fidelity claim.

See [evidence notes](human-cuff-v147.md).


### v0.148 muted olive Bat shaft

The Bat shaft now uses a more muted olive timber panel, with broader longitudinal ridges and darker grooves, guided by C730 and user-supplied PS1 stills. Only 512 RGB555 words in the dedicated 16×32 tile change; all other 3,584 clothing and boot words, the Bat collar and tip, geometry, animation, grip and controls remain unchanged. The source color varies with lighting: a selected user-11 crop red/green median ratio is 0.895 versus the native old 1.223 and new 1.011, a directional comparison across different viewpoints and lighting, not a global metric. For each format 1,308 paired route views were compared; 374 changed with 111,609 changed pixels, checked with a common opaque neutral shaft tile. All gameplay, pose and packet records remain byte-identical, including 5,632 stress updates with zero rejects. All 44 witch and 409 riddle views are unchanged. Across 332 matching controller-suite views, 162 change with 17,466 pixels and 170 remain exact. All 240 control checks per format pass. Generator reproduces exact RGB555 words on replay; no recovered original art or global fidelity claim.

See [evidence notes](bat-olive-shaft-v148.md).


### v0.149 brushed silver Bat collar relief

The Bat collar now has independently drawn broad brushed gray values, a recessed circular relief, an asymmetric engraved spiral and restrained edge highlights, guided by C730 and user-supplied PS1 stills. Only 4,067 of the 4,096 RGB555 metal words change; the face, blink and wood arrays, other material, geometry, animation, grip and controls remain unchanged. A selected user-11 crop luminance quantile 90% is approximately 157 versus native 217.7→160.3, a directional comparison across different viewpoints and lighting, not a global metric. For each format 1,308 paired route views were compared; 395 changed with 124,431 changed pixels, checked with a common opaque neutral metal diagnostic. All gameplay, pose and packet records remain byte-identical, including 5,632 stress updates with zero rejects. All 44 witch and 409 riddle views are unchanged. Across 332 matching controller-suite views, 163 changed with 21,983 pixels and 169 remain exact. All 240 control checks per format pass. Generator reproduces exact RGB555 words on replay; no recovered original art or global fidelity claim.

See [evidence notes](bat-metal-relief-v149.md).


### v0.150 muted emerald island grass material

The daylight island terrain now has a more muted emerald/blue-green turf with independently drawn organic leafy marks, guided by C715 and C728. Only the 4,096 RGB555 words of the 64×64 grass tile change; all other 20,480 atlas words and other textures, geometry, collision and controls remain unchanged. The existing derived island-side material uses this tile as well. A selected source turf crop has blue/green median ratio 0.216–0.300 versus native old 0.000 and new 0.222; green median falls 80→64, still brighter than the source samples 33–37 (different viewpoint/lighting). These are directional cues, not a global metric. For each format 1,308 paired route views were compared; 448 changed with 5,957,086 changed pixels on shared terrain/derived surface diagnostic support (including 409 riddle cutaway views of the same grass). All gameplay, pose and packet records remain byte-identical, including 5,632 stress updates with zero rejects. Across 332 matching controller-suite views, 103 change with 2,419,821 pixels and 229 remain exact. A separate bright cyan/blue mask retains all sampled pixels exactly: 998,146 in isolated captures and 998,118 in the main capture suite, where ten witch diagnostic poses differ in baseline phase (not a semantic whole-water segmentation). All 240 control checks per format pass. Generator reproduces exact RGB555 words on replay; no recovered original art or global fidelity claim.

See [evidence notes](day-grass-material-v150.md).


### v0.151 folded foliage on the later grassy bank

Three independently authored broad folded green leaf clumps now decorate the later grassy bank near the local opponent, guided by C715 and C728. Their precise positions and sizes are visual estimates, not recovered level data. The conservative footprints remain within the existing bank; collision, controls, earlier vegetation and other assets are unchanged. An earlier version covered boot pixels; the final clumps are positioned farther from the tested player path and no longer obscure the previously visible actor in the dedicated orbit diagnostic. For each format all 1,308 prior route views are byte-identical; gameplay state records remain exact, with small render-work counter differences in early human poses. The new native diagnostic replays the cleared-opponent route at a fixed guest phase, then exercises 256 stationary orbit updates over two zooms, comparing 32 views with 47,291 changed pixels. All 148,193 actor-support pixels and 409,551 bright cyan/blue mask pixels remain exact, as verified using separate actor-off rendering diagnostics. Peak packet usage 57,220→59,180 and 53,492→54,948 bytes with zero rejects. Across 332 matching controller-suite views, only 11 later views change with 4,563 pixels, 321 remain exact. All 240 control checks per format pass. No recovered geometry or global fidelity claim.

See [evidence notes](day-late-leaves-v151.md).


### v0.152 flared opponent mallet with integrated cross

A flared, closed faceted mallet replaces the provisional round opponent head, guided by C716.8 and C717.2. The pale cap includes a dark cross as part of the mesh, with a warmer reverse and a shortened shaft buried inside the head. Original exact dimensions and unseen surfaces remain unknown. The local combat, health, collision, player model and animation pivots are unchanged.

The published v0.151 source was recovered and verified against its Git blob hashes after a cloud rollback; its EXE rebuilt byte-identically. This is a new v0.152 implementation, not a claim that the earlier unpublished experimental binary was recovered. Each format passed all 240 controller checks. A fixed-phase 256-update orbit around the actual opponent compares 32 views: 30 changed (34,995 pixels), with identical guest state records apart from packet-byte counts, and zero packet rejects. Separate actor-off diagnostics show 141,529 retained visible Alice pixels unchanged; 74 boot-edge pixels are naturally occluded by the foreground mallet in two inspected views. Prior late-leaf route: 32 views and 256 normalized state records exact per format. The 320 current controller-suite captures have 11 local opponent changes (3,287 pixels), with 309 unchanged. These are fresh post-recovery tests; historical verification logs remain available but lost private captures are not counted as new evidence. Clean rebuilt EXE/CUE byte-identical; all 835 disc sectors agree outside generated timestamp fields and dependent EDC/ECC. Native linked highest address 0x801f3740, geometric gap 51,376 bytes, not measured runtime free RAM. Tested in PCSX-ReARMed HLE only, not physical hardware.

See [evidence notes](day-foe-mallet-v152.md).


### v0.153 feline forest floor collision boundary

The feline forest previously permitted walking and jumping off the rendered ground into unsupported space. The native movement guard now uses a conservative 112-unit paw square against the three actual rendered floor regions; this is a boundary of the reconstructed geometry, not an inferred original invisible wall. Existing trees, camera, textures, movement speeds and jump physics are unchanged. The pond route remains connected.

An actual controller replay from the documented forest selector reproduces the old defect: the cat walked to x=-1969 at ground height with no collisions (west forest edge x=-1536), then jumped to x=-2277 through unsupported space. The corrected guest stops at x=-1419, 117 units inside the edge; 51 blocked walking updates and 27 blocked airborne updates, unchanged jump apex -132, retreat +330 and reset. The host exhaustively checks the actual extracted production predicate against independent rectangle interval coverage for all 71,669,971 integer clamp coordinates: 40,490,623 accepted with complete paw-square support, 31,179,348 blocked. The z=5950 pond route remains continuous. Both EXE and BIN/CUE native controller tests passed 240 checks; the before/after probe images and state records match across formats. All 320 fresh controller-suite images byte-identical to v0.152, and both prior foe and leaf routes retain 64 images and 512 state records per format exactly. Clean EXE/CUE byte-identical and 835 disc sectors match outside timestamp/EDC/ECC fields. Native linked highest address 0x801f3790, geometric gap 51,296 bytes (not runtime free memory). PCSX-ReARMed HLE only, physical hardware untested.

See [evidence notes](cat-boundary-v153.md).


### v0.154 solid sandy-area trunk bases

The sandy clearing now treats the 12 visible angular trunk bases as solid. Rendering and movement share the original independently reconstructed trunk sites and flared eight-sided shape; conservative expanded convex halfplanes cover the visible base with a 35-unit avatar-square margin. This is reconstruction collision, not recovered original boundaries. The height-map, jump physics, geometry, textures and draw-call order remain unchanged.

An actual native controller replay reproduced the old bug: Alice walked into the trunk centered at x=-500,z=2190 (sample x=-510,z=2190), with no collision, then jumped through to z=2460. The corrected guest stops at z=1870, with 32 walking and 27 airborne collision updates; jump apex -121, retreat by 300 units and reset are retained. The test-only native RAM diagnostic returns 96 actual guest base vertices across all 12 trees, identical between EXE and CUE; independent polygon coverage verifies the expanded bases and broad guards using those coordinates. The original source shape and site order match. Both native formats pass all 240 controls; the dedicated probe's state records and screenshots agree across formats. All 320 fresh controller-suite images are identical to v0.153, prior foe/leaf and cat-boundary probes retain 67 views and their native state tags per format. A further 81 Area7 views remain exact; 597 tagged records preserve all gameplay/timing fields, with 49 sampled polygon-work counter differences only. Four route performance benchmarks retain their update counts and maximum polygon counts. Clean EXE/CUE byte-identical; all 835 BIN sectors agree outside generated timestamp/EDC/ECC fields. Native highest linked address 0x801f3b40, geometric gap 50,352 bytes, not measured runtime free RAM. Tested in PCSX-ReARMed HLE only, not physical hardware.

See [evidence notes](sand-trunk-collision-v154.md).


### v0.155 grounded blocked gait and footsteps

Grounded blocked input in the sandy area no longer advances Alice's walking animation or creates footprints while the root is stationary. Directional facing, actual movement, jump behavior, collision geometry and all assets remain unchanged. The step and footprint counters are advanced only by actual displacement when grounded; airborne animation is retained.

Two actual native probes hold Alice against a solid late trunk (x=430,z=3460) and a raised rock (x=0,z=3890). Each original probe records 35 stationary collisions with 35 active gait samples and 5 phantom stamps; the corrected guest keeps the 35 collision updates, records 35 idle gait samples and 0 stamps, then retreats 210 units and generates 3 legitimate footprints. Both EXE and CUE produce matching target views and guest state. All 240 control checks pass per format. The 320 fresh controller-suite images have 8 sand-local gait/footprint changes (6,277 pixels) and 312 unchanged; 67 prior foe/leaf/cat-boundary views unchanged, earlier trunk collision positions and states exact (2 intended gait phase changes). Area7 81 paired views, 17 changed (11,802 actor/footprint-region pixels); 597 tagged records exact except 85 polygon/packet-byte work counters, benchmark counts identical and zero rejects. The visual comparisons were inspected, not a semantic whole-frame segmentation. Clean EXE/CUE identical; all 836 disc sectors match beyond generated timestamp/EDC/ECC fields. Native highest linked address 0x801f3d20, geometric gap 49,872 bytes, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, physical PS1 untested.

See [evidence notes](sand-gait-v155.md).


### v0.156 tapered meadow opponent shell

Re-examination of user-supplied PS1 recording C at approximately 716.55 and 717.45 seconds shows a tall tapered mask-like pale shell, two elongated dark sockets, a small triangular dark nose, orange side facets, a cooler pale rear surface, a slanted pale cap with a thin blue band, and a small dark open loop near the cap. The exact original topology, attachment details and unrecorded surfaces remain unknown. The low-resolution footage is a reference for an independent reconstruction rather than a texture source.

The native version replaces the orange ellipsoid and protruding round eyes with a closed ring-based faceted shell, integrates the socket and nose regions into the front surface, narrows the lower neck, reshapes the cap and adds the observed open loop. Front/side/rear material colors are independently approximated. The existing mallet, blue feet, red side loop, attack pivots, health, timings and collision logic are retained. The name and nature of the opponent are not verified.

Both native formats pass all 240 existing controller checks under PCSX-ReARMed HLE. A matched two-zoom orbit yields 32 native frames per format: 26 differ (15,557 local changed pixels), the common shell-omitted guest is used to inspect each region, and 256 normalized native state records match exactly with zero GPU rejects. Peak workload is 66,816 / 59,056 packet bytes. All 45 separate late-leaf, cat boundary and blocked sand gait/footprint captures per format and their tagged state records remain exact. The 320 fresh controller-suite images have 10 opponent-local changes (2,905 pixels) and 310 byte-identical images; no global fidelity percentage is implied. Clean rebuilt EXE/CUE are byte-identical; 837 disc sectors match outside generated timestamp/EDC/ECC fields. The native highest allocated address is 0x801f4af0, leaving a 46,336-byte geometric gap, not measured runtime free RAM. Real PS1 hardware remains untested.

See [evidence notes](day-foe-mask-v156.md).


### v0.157 grounded feline locomotion

When the feline root is stationary against a solid boundary, directional input previously advanced the running animation and step counter. Movement now advances the feline gait only with actual grounded displacement; airborne motion, the initial jump input and intended facing are retained. The non-feline paths sharing the update routine preserve their prior behavior. No collision dimensions, models, textures or gameplay route are changed.

A real native controller probe walks to x=-1419,z=-173 in the cat forest, then holds left for another 35 collision updates. The previous guest records 35 active gait samples and 35 extra steps while stationary; the corrected guest records 35 idle samples and no extra steps. Heading 3072 and actual collision count remain exact. A direction-held jump still reaches apex -132 with 27 collision updates and 22 sampled airborne gait states, and a retreat moves 330 units with 30 actual steps, heading 1024 and no collision; release returns to idle. Both EXE and CUE produce matching probe images and state. Of six paired target views, five contain 8,350 local gait-phase pixel differences; the final retreat view is identical. The comparisons were visually inspected.

Both native formats pass all 240 controls. All 74 earlier foe/leaf/sand captures and tagged state records per format remain exact. The 320 fresh controller-suite images have two feline gait-related visual changes (2,437 pixels) and 318 byte-identical images. Clean EXE/CUE identical; 838 disc sectors match outside generated timestamp/EDC/ECC fields. Native highest allocated address 0x801f4d70 leaves a 45,696-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](cat-gait-v157.md).


### v0.158 elongated feline brush silhouette

User-supplied later PS1 recording C at 375–381, 447.60 and 460–463 seconds shows a large red/black brush with a long gradual taper, a slim overhead outline and a curved rounded side silhouette. The brush really is oversized relative to the small feline head; it should not be replaced by an ordinary cat tail. The previous native cross-section was overly broad when seen from above and produced a stiff triangular side silhouette.

The new independent seven-ring rest mesh reduces the transverse maximum radius from 85 to 57 local units, redistributes the thickness and bends the cross-section planes halfway toward the inferred centerline normal. Precomputed fixed-point vertices replace per-frame rest-ring calculations. The final root ring, rig, gait, swing/flip controls, materials, UVs, head, body, paws, collision and camera logic remain intact. No reference pixels were copied to native art. Exact original topology and hidden surfaces remain unknown.

One local source crop (C447.60, 640×480, x295..364/y329..448) gives a red/dark brush bounding aspect of 48/117 = 0.410 using the documented threshold in the test. Actual native marker measurements of two rear-view pond poses change 69/89 → 46/89 (0.775 → 0.517) and 70/88 → 48/85 (0.795 → 0.565). The cameras and poses are not identical; this is a directional silhouette measurement, not an original-game accuracy score.

All 56 rest-ring vertices and the cap are deterministically generated; the established root is exact, corresponding longitudinal vertex order is retained, and a conservative articulated bound of 333.88 units remains below 345. There are 106 paired native orbit, normal/zoom action and pond poses per EXE/CUE. All 246,976 changed pixels fall inside the union of separately rendered old/new GPU tail-only marker masks. Neither brush marker touches any viewport edge in those sampled normal views. The 106 tagged simulation records match exactly except 51 polygon-work samples; both game formats have identical images. All 240 control checks pass per format, 64 previous day foliage/foe images and 512 records per format are exact. The previous blocked-cat gait, boundary, jump and retreat state records remain exact. Five measured update rates are retained (200/600/300/300/120 per 600 VBlanks), no overflow. The 320 fresh full controller-suite images contain 32 inspected cat-tail-local changes (75,680 pixels) and 288 byte-identical images; the old fixed reference-comparison camera is separate from the sampled normal views.

Clean EXE/CUE byte-identical; 838 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f4e80 leaves a 45,424-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](cat-brush-v158.md).


### v0.159 elongated green feline eyes

Re-examination of user-supplied later PS1 recording C at 460.75 and 462.00 seconds shows a prominent tall green iris enclosed by a dark oval socket, pale surrounding cheeks, narrow bright highlight and a tapered red crown. Selected local green-color regions in those two 640×480 images measure 10×22 and 13×21 pixels. Their camera and pose are not the same as the native comparison cameras.

The independently authored 64×64 RGB555 face material changes the eye and nearby pale cheek regions: taller, more oval sockets; more vertical dark pupils and green highlights; higher pale lateral boundary where the source shows it. Exactly 1,253 of 4,096 words change, confined to rows 10–45; every pixel remains opaque. The face generator regenerates the entire checked-in atlas header from the previous one, and all other arrays, forehead outside those changes, head geometry, UVs, rig, tail, gameplay and collision code remain unchanged. No captured pixels were copied to native art.

Matched native three-quarter green-eye regions increase height/width from 5/11 to 7/9 and 5/10 to 7/9; frontal individual eye regions from 6/10 to 8/8 and 7/10 to 8/8. Two side-view green counts increase 7→10 and 7→9 at the same bounds. These are local directional measurements, not a reconstruction fidelity score, and the original face topology is unknown.

Both native formats pass all 240 controls. Of 106 paired native orbit/action/pond images per format, 56 differ; all 2,981 changed pixels fall within the actual separately rendered opaque face-only GPU marker. All 106 state/poly records and EXE/CUE views match. Cat→day→cat re-entry produces byte-identical before/after captures within each build; 116 face-only differences at the matched re-entry pose, and the normal forest replay remains exact. All 64 previous day foliage/foe views and 512 records per format and five measured performance benchmarks remain exact. The 320 fresh controller-suite images contain 11 inspected face-local changes (492 pixels) and 309 byte-identical images.

Clean EXE/CUE byte-identical; 838 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f4e80 leaves a 45,424-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](cat-eye-v159.md).


### v0.160 witch-house side collision

A real native controller route completes the witch's repeat dialogue, then rounds the side of the house. The former doorway-only guard allowed the feline root to walk far enough inside the tapered side wall that the head disappeared into the facade.

Both rendering and collision now share the existing facade ring dimensions. A conservative envelope expands the lowest three tapered facade trapezoids by the established 112-unit feline root clearance, including a 115-unit horizontal offset on the sloped sides. The old central doorway guard and tree-root collision remain in place. The independent enumeration of 652,143 local integer root centers finds 417,474 within the unsafe low-facade clearance; 125,336 were accepted by the former local doorway guard, zero by the corrected guard. These are geometry checks for this reconstruction, not recovered original collision data. The render geometry, materials, other controls and camera are unchanged. The guard covers the feline root, not every possible pose of the extended brush.

Both native formats complete the same real controller approach at x462,z6955. After 40 left-input updates, the old guest reaches x275 with 23 collision updates, while the corrected guest stops at x407 with 35. The cat's head remains visible outside the side wall. The held jump retains apex -132 and 30 blocked updates, and normal retreat moves 132 units in both revisions. The initial paired captures are byte-identical.

All 240 controller checks per format pass. All 186 prior model/witch/day captures, 10 sand collision captures and their tagged states are exact, and the earlier feline gait state is exact. All 320 fresh full controller-suite images are byte-identical. Clean EXE and CUE byte-identical; 838 disc sectors match outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f4f00 leaves a 45,296-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](witch-side-v160.md).


### v0.161 grounded locomotion in four further regions

After the feline and sandy-area corrections, four further native regions still advanced Alice's running animation and step counter while holding direction against a solid limit. Grounded locomotion now follows actual accepted root displacement in 6/1/5, 6/1/9, 6/1/13 and 6/1/15. Intended facing, directional airborne poses and initial jump input are retained. The existing collision geometry, jump equations, position updates, character model, materials and camera are unchanged. This corrects a demonstrable defect of the reconstruction; the exact original gameplay code remains unknown.

Real controller probes enter each area through its native selector, approach a blocked point and hold direction for another 35 collision updates. All four before/after pairs retain the same root positions and collision counts. The previous guest records 35 active gait samples and 35 extra steps while stationary; the corrected guest records 35 idle samples and zero extra steps. Facing, 12 actual retreat steps and release-to-idle remain exact.

Separate directional-jump probes at each point preserve 28 tagged simulation records per area, for 112 records total per format. Apex values remain -132 / -121 / -121 / -100; respectively 21 / 21 / 19 / 19 airborne samples retain active directional motion. The escort jump still lands on the raised ledge (x0,y-50,z1040). All 20 gait/retreat views and 24 jump views match between EXE and CUE; 12 held frames differ by 54,146 actor-local pixels and seven post-landing frames differ by 28,849 pixels. The sampled airborne images remain exact. Differences were visually inspected.

Both native formats pass all 240 controls with all PASS lines identical to v0.160. All 206 prior model, witch, day and collision views plus their tagged native states are exact; the five measured update rates remain unchanged. The 320 fresh full controller-suite images contain 24 inspected actor-local gait/phase changes (46,138 pixels) and 296 byte-identical images. Clean EXE/CUE identical; 838 disc sectors match outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f5220 leaves a 44,496-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](region-gait-v161.md).

### v0.162 — Alice’s pale shoe sole silhouette

User-supplied PS1 still 10 shows a substantial pale sole beneath the blue boot toe; still 11 and recording C around 730 seconds support this shape. These views are not camera-matched to the reconstruction. The native articulated boot's two intermediate ring heights change from 5 and 0 to 2 and -1, with the upper, ankle and lowest ground-contact rings unchanged. This broadens the pale side sole without changing its material, UVs, rig, gameplay, collision or camera. No pixels were copied from the sources. The original boot topology is unknown.

Two exploratory toe-top marking designs were rejected because they changed real bird-route timing and later root positions; neither is included in this build. The pale side-sole correction preserves that route exactly.

Both native formats pass all 240 controls, all bird timings and positions, and measured update rates; daylight maximum polygons decrease by one (1467 to 1466). Among 72 paired fixed/orbit views, 70 differ by 9,655 pixels confined to the actual boot-only omission footprint, with 520 normalized guest records exact. Pale sole counts improve in all eight fixed-angle captures (67→105, 87→151, 93→140, 106→179, 94→136, 90→148, 75→145, 61→105). These are local changes, not a reconstruction fidelity score.

All 122 previous feline/witch frames and native states are exact; the four regional directional-jump and blocked-gait probes and two sandy-area collision probes retain matching tagged states and 54 shoe-local views. Of 320 full controller-suite images, 194 differ by 16,223 inspected shoe-local pixels; 126 are byte-identical. EXE/CUE views match.

Clean EXE/CUE byte-identical; 838 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f5220 leaves a 44,496-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](human-sole-v162.md).

### v0.163 — Alice’s blue forehead band

User-supplied original PS1 still 10 and recording C around 730 seconds show a vivid blue forehead band with a narrow pale-cyan highlight. The independently authored native band uses eight rows (512 words) of previously unaddressed RGB555 face atlas space; all previously addressed texels and other atlas arrays are unchanged. Its upper ring is raised by two local units, with the same closed pair of facets per segment. The original mesh and material data remain unknown. No source pixels were copied.

An initial textured trial passed control checks but incorrectly retained a dark blue band during the character's red damage flash. That trial was rejected. The final guest retains the existing flat red response during damage, with the same new ring geometry. All seven affected captures have only local red changes compared with the first trial; the remaining trial and final images match.

Both native formats pass all 240 controls, all bird timings and positions, and measured update rates; daylight maximum polygons increase by two (1466 to 1468). Among 72 paired fixed/orbit views, 70 differ by 9,054 pixels confined to the actual band and neighboring upper-strip omission footprint, with 520 normalized guest records exact. Blue counts increase in all eight fixed-angle captures (171→227, 34→47, 70→103, 138→174, 161→206, 139→184, 86→117, 37→53). These local directional measurements are not a reconstruction fidelity score.

The four regional directional-jump and blocked-gait probes and two sandy-area collision probes retain matching tagged states and 54 band-local views. Of 320 full controller-suite images, 209 differ by 19,720 inspected local pixels; 111 are byte-identical. All seven actual damage-phase comparisons preserve red at every changed pixel. EXE/CUE views match.

Clean EXE/CUE byte-identical; 839 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f5430 leaves a 43,968-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](human-band-v163.md).

### v0.164 — Carved gold and green stone reliefs

User-supplied original PS1 recording C at 1522 and 1540 seconds shows a carved arch around a tapered, illuminated central ornament in the gold and green stone corridors. Three existing decorative placements now use independently authored beveled radial stone segments, central plaque, dark backing and plinth instead of overlapping rectangular boxes. A new 32x32 RGB555 stone texture occupies local moon-region atlas space. The third placement is a repeated approximation, not independently established original geometry or identity. No footage pixels were copied.

Four exploratory variants were rejected: flat material, excess depth reaching the old root limit, shallow faces disappearing behind wall triangles at oblique angles, and a drawn backing obscuring the front. The final shallow geometry follows the three actual wall planes with a geometric clearance of at least 40 units from the relevant root limits. Locally layered ordering-table depths help keep backing, bevel and front distinct; near the actor, no layer is moved ahead of its geometric ordering bucket. This is not a full-body collision guarantee or a general depth-buffer replacement. Gameplay and collision source are unchanged.

Both native formats pass all 240 controls, all bird timings and positions, and measured update rates. In 73 matched native camera views, 37 differ by 87,665 relief-local pixels inside the paired actual omitted-relief support; the diagnostic omission runs faster, so its matching local poses rather than raw frame numbers are compared. Before and after retain actual frame numbers and 1,024 orbit records except packet bytes, with zero dropped packets. Four measured update rates remain 120/150/150/120; maximum polygon counts decrease by 41 at each site. Three load/reload timings and nine screenshots are exact.

Among 320 full controller-suite images, 17 differ by 12,931 inspected local pixels and 303 are byte-identical. All EXE/CUE views match. Some extreme close wall angles still show native ordering limitations; no claim of perfect original geometry or rendering is made.

Clean EXE/CUE byte-identical; 841 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f6b60 leaves a 38,032-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](moon-relief-v164.md).

### v0.165 — Concentrated light pools in the stone corridors

User-supplied original PS1 recording C at 1504 seconds shows warm walls and a dark foreground floor, 1512 shows a local green light pool, and 1540/1544 show a very dark brown passage and yellow-green illuminated relief. The bright gold chamber at 1524 is retained. The independent light-field generator revises 330 of 1,804 floor nodes and 147 of 1,804 wall nodes, with a warmer near-floor shadow and a tapered dimmer side corridor. The actor-light formula keeps red hair and blue boots readable in darkness without replacing the existing red damage flash. Wall geometry, materials, reliefs, collision and gameplay logic are unchanged.

Six selected non-camera-matched local source RGB quartile distances decrease (near-floor 725→220, bend 298→171, side floor 519→333, wall 355→283, gold passage 454→122, green relief 151→149). Three retained entrance wall and gold chamber samples are unchanged. These are local direction-of-change measurements, not a reconstruction fidelity percentage. No source pixels were copied.

Both native formats pass all 240 controls, all bird timings and positions, and measured update rates. In 73 matched native camera views, 68 differ by 2,142,227 pixels inside fixed-update neutral lighting support; opaque HUD pixels remain exact. All 73 camera/route states and 1,024 orbit states match, with zero dropped packets. Four actual benchmarks, three load/reload tags, and eight non-corridor load snapshots remain exact.

Among 320 full controller-suite images, 27 differ by 452,842 inspected lunar-lighting pixels and 293 are byte-identical. Sampled red damage-flash pixels and EXE/CUE views match.

Clean EXE/CUE byte-identical; 841 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f6b60 leaves a 38,032-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](moon-shadow-pools-v165.md).

### v0.166 — Stone corridor camera clearance

The user-supplied original PS1 footage motivates retaining a readable player in confined stone corridors. This is a camera robustness improvement for the present reconstruction, not recovered original camera code. The corridor collision planes, geometry, controls and gameplay are unchanged. The requested camera orbit is constrained against the actual reconstructed wall planes, with clearance and raised, wider framing only when obstructed. Unblocked camera eyes are unchanged. A narrow-lens trial was rejected because it cropped Alice's head.

Both native formats pass all 240 controls, all bird timings and positions, and measured update rates. In 1,024 fixed-update orbit records per format, actual wall sight-line intersections fall from 550 to zero; clearance-envelope violations at radius 31 fall from 649 to zero (two rays graze corners at 31.89 units). 649 eye positions are adjusted, 375 remain exact. All 73 matched route poses and requested orbit states match, 42 paired views change, and no packets are dropped. Nine load/reload views and four actual 600-VBlank benchmark lines remain exact. The complete 320 ordinary controller-suite images remain byte-identical across versions and EXE/CUE. These measurements do not establish full-body visibility or arbitrary camera clearance in every configuration.

Clean EXE/CUE byte-identical; 842 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f7134 leaves a 36,540-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](moon-camera-wall-v166.md).

### v0.167 — Lossless feline atlas and reproducible native disc

Two existing feline ground atlases now use lossless indexed RGB555 data and short upload strips instead of raw static RGB555 arrays. Their 98,304 original colour words remain individually exact (65,536 + 32,768); the combined raw asset storage falls from 196,608 to 98,548 bytes. A new diagnostic-only guest reads back both GPU atlases after each of two actual feline reloads per disc format and compares every individual word against the corresponding source. Zero mismatches; identical FNV32 d812dcc5. No new staging buffer is allocated by the strip upload. This is native memory engineering, not a graphics redesign or a change to the original source material.

Both native formats pass all 240 controls, all six bird timing and position records, 14 menu/restore images, 98 feline/pond captures plus 146 lunar camera/benchmark captures, 2,048 camera/packet records and four actual benchmark lines. All 320 complete controller-suite screenshots remain byte-identical across baseline and both native formats. The feline transition takes three additional VBlanks (3 to 6, about 50 ms), while the gameplay states remain exact.

The verified static geometric gap from highest allocated ELF address to disc stack changes from 36,540 to 134,396 bytes (+97,856 bytes, approximately 95.6 KiB). This is not a measurement of runtime free RAM or a guarantee of stack usage.

The disc build now stages private input copies, applies the fixed volume and file timestamps used for reproducibility, and calls mkpsxiso on those copies without changing original input files or their timestamps. A separately built executable, BIN and CUE are byte-identical across different source modification times and timezones, with zero changed metadata sectors. Earlier preserved builds remain unchanged. The additional native RAM headroom supports subsequent models and textures. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](cat-ground-indexed-v167.md).

### v0.168 — Closed folded red-gold appendages

The user-supplied original PS1 recording C at 180, 185 and 195 seconds shows broad curved red-gold appendages with a visible central crease and hanging tapered tips. The former native two-edge plank shape is replaced with independently modelled mirrored closed folded shells. Each has 24 vertices, 44 triangles and 66 undirected edges; every directed edge pairs with its opposite. The shoulder broadens, the distal form hangs further and the centre ridge has real volume. The existing animated root, established airborne height blend, binding, material atlas, human head/body, tether, collision and controls remain intact. Exact identity, unseen topology and original rig are unknown.

Two exploratory variants were rejected because the 329 late-moving updates took 1,168 or 1,160 VBlanks versus 1,110 before. The final variant caches each shell's 24 shared GTE-projected vertices, retaining the usual near-plane fallback and native ordering buckets. All 135 matched screenshots and packet records remain byte-identical to the uncached closed shell. Actual idle pace remains 200 updates per 600 VBlanks; the 186 advance updates retain zero drops, and the same 329 late-moving updates improve from 1,110 to 1,094 VBlanks. Packet peaks change 41,112→40,932, 45,392→45,180 and 42,920→42,760 bytes.

Per format, 67 early and 68 late matched native poses were tested. Of these, 133 change by 807,115 pixels within paired actual appendage-omission support, with normalized guest records exact. All 240 controls and six bird timing/position records remain exact in both formats. Among 320 ordinary full-controller suite images, 22 wing-only frames change by 118,141 pixels and 298 are byte-identical. All EXE/CUE views match.

Independent clean EXE/BIN/CUE byte-identical across different source modification times and timezones; 796 matching disc sectors. Native highest allocated address 0x801dfcc4 leaves a 131,884-byte geometric gap to the configured stack, not a measured runtime free RAM value. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-fold-v168.md).

### v0.169 — Crimson and gold fold material

The user-supplied original PS1 recording C at 180, 185 and 195 seconds shows dark crimson distal blades, a stronger red inner fold and irregular gold highlights rather than an even orange stripe. A new independently authored opaque 64×64 RGB555 tile changes all 4,096 local words; the other 12,288 atlas words are exactly preserved. Four selected local red/gold RGB percentile distances decrease: 94→50, 132→92, 214→190 and 139→101 on the held-out C190 view. These samples have different viewpoints and approximate phase matching, not an overall fidelity percentage.

The first brighter-red trial worsened the selected local metrics. The second contrast trial improved the early views but degraded one previously studied late-airborne palette comparison. The final version retains the existing exact 4,096-word airborne tile in a non-overlapping local GPU slot (896,320), selecting it only during the established red airborne phase. All seven sampled red airborne screenshots remain byte-identical to v0.168. No original footage pixels were copied. The same geometry, lighting math, root, tether, controls and collision source are retained.

Per format, 135 native paired views and their actual guest states, packet and benchmark records match. Of these, 126 change by 741,931 material-local pixels. Both actual omitted-appendage diagnostic backgrounds are exact. Idle pace stays at 200 updates per 600 VBlanks, the late 329 updates retain 1,094 VBlanks, and zero GPU packets are rejected. Both formats pass all 240 controls and six bird records. Among 320 ordinary full-suite screenshots, 21 wing-only frames change by 108,666 pixels and 299 are byte-identical; EXE and CUE agree.

Verification reliability: five critical assertion-based Python checks now explicitly reject optimized execution instead of silently skipping assertions. Eleven negative regression tests pass. The dialogue checker defaults to the existing preserved v0.69 RGB555 golden, reflecting the intentional font refinement; the historical v0.17 golden remains selectable. All 17 pages and five malformed input cases pass. This does not alter native gameplay or the preserved earlier builds.

Independent clean EXE/BIN/CUE byte-identical across different source modification times and timezones; 798 matching disc sectors. Native highest allocated address 0x801e0e64 leaves a 127,372-byte geometric gap to the configured stack, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-material-v169.md).

### v0.170 — Animated amber leading crest

The user-supplied original PS1 recording C174–201 shows a repeated warm stacked shape on the leading form: two amber lobes, a dark narrow seam, and a rounded top that alternates from reddish brown to gold with a shorter, broader pose. Exact identity and original rig remain unknown. The previously narrow, dark static crest is replaced by a closed native 56-vertex, 108-triangle mesh (162 undirected edges), with an anchored lower stem and locally varying warm colour and squash. The tether anchors, body, rider, collision and controls remain intact.

Dense sampling (120 source frames C180–185 at 24 fps) reveals the local recurrence at 10–11/21 frames rather than the aliased several-second pattern from sparse samples. An independent 96-frame sequence C195–199 confirms it. The native cycle approximates 0.44 s at the measured idle update rate, with strong observed repeat correlations at nine/eighteen actual idle updates (0.985/0.940). Local warm RGB percentile distances decrease from 518 to 133 and from 528 to 119 on held-out C199–201 samples. The native warm-mask median box changes from 18×33 to 22×27 pixels, versus approximately 18×24 scaled source pixels. Camera and pose are not matched, so these are local directional measurements, not exact original geometry or an overall fidelity score.

The first broad/bright variant was overly wide. The corrected-phase uncached variant slowed the 329 late-moving updates to 1,115 VBlanks versus 1,094 previously. A local world-space GTE projection cache retains all 215 paired images and packet records byte-identically to that uncached geometry while improving the late route to 1,067 VBlanks. Idle pace remains 200 updates per 600 VBlanks, with peak packet changes 40,932→40,512, 45,180→44,740 and 42,760→42,320 bytes and no drops.

Per format, 215 actual views (80 idle cycle, 67 early and 68 late) have 212 crest-local changes totalling 76,774 pixels within paired actual omission support. Normalized guest states, all 240 controls and six bird records are exact. Among 320 ordinary full-suite images, 22 wing-only frames change by 6,264 pixels and 298 are byte-identical; EXE/CUE agree.

Independent clean EXE/BIN/CUE byte-identical across changed source timestamps and timezones; 798 matching sectors. Native highest allocated address 0x801e11f4 leaves a 126,460-byte geometric gap to the configured stack, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-crest-v170.md).

### v0.171 — Curved golden rider connection

The original PS1 recording C180–185 shows a narrow curved golden connection between the leading form and the rider, with repeated lateral movement and a darker edge. The previous straight constant-colour quad is replaced by four independent native Gouraud G4 segments with cached projections. The local width of five world units and the two existing reconstruction endpoints remain intact; occlusion and depth ordering are retained, and parts of the line remain hidden in some poses. Exact original attachment and rig are unresolved. All gameplay, collisions, leading position and rider geometry are unchanged.

Dense source samples at 24 fps show a horizontal warm-mask spectral peak around 3.8 Hz and a second component around 2.2–2.5 Hz. The separate held-out C195–199 sequence shows 3.75 Hz. Native approximated visual harmonics yield measured peaks 3.75 and 2.25 Hz over 80 actual idle views; this is a source-guided motion study, not original animation data. Selected local warm RGB percentile distances decrease from 1,000 to 122 and 986 to 126 on the held-out source. Visible warm tether pixels across all 80 native frames increase from 2,844 to 3,363. The observed bounding box is not an uninterrupted visible line length. Source and native cameras/phases differ, so no overall fidelity score is claimed.

Several exploratory strip/triangle variants were superseded for colour and measured pace. The initial inlined G4 variant caused a subtle boot polygon-count change and unrelated riddle timing drift. Isolating the new draw in a separate non-inlined native function restores the exact boot record and all previously affected riddle views; all 215 local target screenshots and packet records remain identical to the G4 test. The idle rate stays at 200 updates per 600 VBlanks. The same 329 late-moving updates take 1,069 versus 1,067 VBlanks (two additional ticks, about 33 ms total), with zero dropped packets and a peak increase of 104 bytes. The local visual refinement is retained without modifying gameplay timing records.

Per format, 215 actual views (80 idle cycle, 67 early and 68 late) have 213 tether-local changes totalling 15,295 pixels within paired actual omission support. Normalized guest states, all 240 controls and six bird records are exact. Among 320 ordinary full-suite images, 22 wing-only frames change by 1,535 pixels and 298 are byte-identical; EXE/CUE agree.

Independent clean EXE/BIN/CUE byte-identical across changed source timestamps and timezones; 799 matching sectors. Native highest allocated address 0x801e1814 leaves a 124,892-byte geometric gap to the configured stack, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-tether-v171.md).

## v0.172 — Rider lower-body proportions and local boot lighting

Source C204, C238 and C248 shows tall, broad angular red-brown boots, dark slender legs and a wider stance in several visible poses. The reconstructed pelvis and legs are narrowed and the stance offset increases from 20 to 30 world units. Each layered closed boot now contains 26 vertices, 48 triangles and 72 paired undirected edges. The sole plane, conservative down-pose bound and existing stride phase are preserved; this is a visual approximation, not a reconstruction of original rig or a full-body collision guarantee. Local dark forest and warm gold boot shading follow the observed lighting contrast, retaining the existing red-airborne and flash paths. Seven sampled red-airborne views exactly match the geometry-only stance variant.

Selected native red boot spans grow from 29×15 to 40×19 and 29×14 to 40×18 pixels. Local RGB percentile distances to selected source crops decrease from 542 to 148 (C204) and 348 to 249 (C248). Camera and pose differ, so these are local colour/shape indicators, not global accuracy measurements.

An initial eight-sided variant was rejected for slower late gameplay. The final native version preserves idle 200 updates per 600 VBlanks and improves the same 329 late-moving updates from 1,069 to 1,040 VBlanks, with zero dropped packets. Per format, 215 matched actual poses have 213 lower-body changes (223,602 pixels) confined to paired omission support. Normalized guest states, all 240 controls and six bird records are exact. Among 320 ordinary full-suite screenshots, 22 wing-only views change by 18,210 pixels, 298 remain byte-identical; EXE and CUE agree.

An independent clean build with different source timestamps and timezone yields byte-identical EXE/BIN/CUE, 800 matching sectors. Highest allocated native address 0x801e1e84 leaves a geometric gap of 123,244 bytes to the configured stack, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-lower-v172.md).

## v0.173 — Rider fitted vest, articulated arms and red gloves

Source C204 and C248 shows a fitted dark green cropped vest, a light exposed waist and two slender asymmetric arms with red gloves. The revised vest uses a closed 32-vertex, 60-triangle shell with 90 paired undirected edges. Each arm and glove is a continuous 26-vertex, 48-triangle loft with 72 paired undirected edges. The left hand remains at the reconstructed tether anchor (-44,-86,10). The right arm's restrained lower swing uses the existing stride phase. The red cast and flash paths remain intact, with local warm vest lighting in the gold-lit scene. The new waist join avoids the visible overlap with the dark trousers found in an exploratory variant. These are source-guided approximations, not recovered original geometry or animation.

Selected local green vest pixel count decreases from 175 to 62 and local source RGB distances improve from 1,032 to 255 (C204) and 774 to 390 (C248). Red glove pixels become visible in three native sampled views (0→52, 0→9 and 0→14). Different viewpoints and animation phase mean these are local colour/shape indicators rather than global fidelity measurements.

An initial separate-cylinder arm study slowed the 329 late-moving updates from 1,040 to 1,115 VBlanks. The final closed loft and cached projections reduce this to 967 VBlanks with zero dropped packets; idle 200 updates per 600 VBlanks remains exact. Per format, 215 matched actual poses have 213 upper-body changes (147,210 pixels) within paired omission support. Normalized guest states, all 240 controls and six bird records are exact. Among 320 ordinary full-suite screenshots, 22 wing-only views change by 10,964 pixels, 298 remain byte-identical; EXE and CUE agree.

An independent clean build with different source timestamps and timezone yields byte-identical EXE/BIN/CUE, 801 matching sectors. Highest allocated native address 0x801e27c4 leaves a geometric gap of 120,876 bytes to the configured stack, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-upper-v173.md).

## v0.174 — Forest side-tree collision and smooth steering

The PS1 tutorial C176–203 explicitly describes steering around trees and other obstacles. In the previous reconstruction, a normal sustained left/right controller route could enter the actual low trunk and buttress geometry as the automatic forward run continued. This release treats the 28 existing side trees as solid local planar obstacles using their shared rendered low stem rings and root tips. The local support envelope has a 32-unit lateral margin and 28-unit longitudinal margin, with a 128-unit forward lookahead tapered at 5:4. This is a conservative reconstructed root-path approximation, not the original game's hitbox or full articulated-mesh collision. No tree position, rendered geometry, interior knockdown hazard, health, jump or recovery rule has changed.

Three actual routes were tested in each format: held left, held right and left with jump/escape inputs. Each ran all 562 automatic movement updates to the existing endpoint. In v0.173, the independent polygon check counted 234, 125 and 232 root positions inside rendered side trunks in the three routes (591 per format; 1,182 total); the corrected build has zero. The same sampled swept segments enter obstacles 247, 137 and 245 times per prior format; the corrected build has zero. Final minimum sampled planar clearance is 32.47 units. The final candidate also reduces the largest sideways step from the narrow non-anticipating trial's 59 units to 18, close to the ordinary 13-unit lateral steering increment. An overly broad margin and a too gentle anticipation trial were rejected because they forced a contact with an existing interior hazard. The final routes keep health 5/5, identical forward progress and input/hazard records, and all three jumps and landings in the jump route. Native edge screenshots and state records agree across EXE/CUE.

All 215 ordinary wing poses, target route and packet/benchmark records are byte-identical per format, idle 200 updates/600 VBlanks and late 329 updates/967 VBlanks exact. All 240 controls and six bird records per format pass unchanged, and all 320 ordinary native screenshots are byte-identical across the two builds. No GPU packets are dropped.

An independent clean build with different source timestamps and timezones yields byte-identical EXE/BIN/CUE, 804 matching sectors. Highest allocated native address 0x801e3ef4 leaves a geometric gap of 114,940 bytes to the configured stack, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-side-v174.md).

## v0.175 — Rider rear head, hair and pale bindings

The original PS1 tutorial source C178 and C185, with C195 held out, shows deep crimson rear hair, a nearly black red band, a brighter crown, a broad pale olive-gold curved lower crescent, small angular hair wisps and pale bindings at the red appendage roots. The previous native rear head used a brown texture and straight blue band. The revised 74-vertex, 144-triangle head retains closed undirected connectivity, six pointed tetrahedral locks and a revised pale binding position. An independently generated 64×64 tile uses 4,096 opaque RGB555 words and 21 colours, uploaded to the local wing-only VRAM slot (960,384); the generator takes no source image input. The dark red material, curved pale underside and palette are independently authored approximations. The pre-existing saturated red-airborne and flash paths are preserved, including all seven sampled red-airborne native views.

Local fixed-crop RGB percentile distances to C178/C185/C195 decrease for the rear hair from 382/383/383 to 10/11/13, band 407/423/411 to 90/94/96, pale lower crescent 500/495/520 to 195/194/213, and crown 219/229/208 to 164/168/143. Different camera and pose mean these are local colour indicators only, not a global accuracy or original-geometry score.

The first uncached normal-face geometry slowed the 329 late-moving updates from 967 to 1,003 VBlanks. The final cached projection version reduces this to 913 VBlanks with zero dropped packets; idle 200 updates per 600 VBlanks is unchanged. Per format, 215 matched actual poses have 205 head/binding-local changes (295,477 pixels) within paired omission support; both actual omitted backgrounds, normalized guest states and seven red-airborne screenshots are byte-identical. All 1,686 lateral-route updates per format, 240 controls and six bird records per format remain exact. Among 320 ordinary full-suite screenshots, 20 wing-only views change by 21,912 pixels; 300 remain byte-identical. EXE and CUE agree.

An independent clean build with different source timestamps and timezone yields byte-identical EXE/BIN/CUE, 808 matching sectors. Highest allocated native address 0x801e5f64 leaves a geometric gap of 106,636 bytes to the configured stack, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-head-v175.md).

## v0.176 — Leading form proportions and longer golden ribbon

The PS1 tutorial views C178/C185 and independent held-out C195 show the animated warm leading crest well above the rider's head, with a bright narrow line visible between them. The previous native scene placed the crest too close to the rider. The native head/crest vertical separation increases from 38 to 66 pixels, approaching the selected source separation 68–70 pixels at normalized camera scale. Relative horizontal offset changes from -7 to +4 pixels, compared with the source ~+5.5–6. The warm crest bounding box reduces from 22×24 to 18×21 pixels, approaching the selected source ~16–17×15–17. The source C204 side view independently shows the orb and crest separated vertically; the native separation increases from 12 to 30 pixels, compared to the selected source ~37.7 on a different camera. This is a local composition and proportion study rather than a recovered world position.

The elevated leading head/crest has a local 90-unit lift and 34-unit lateral adjustment, with the crest scale reduced to four-fifths. A dark 26-vertex, 48-triangle tapered neck connects the existing lower body and raised head. The narrow golden ribbon meets the raised lower lobe, retaining the rider hand attachment, existing two harmonic phases and four-strip geometry. The upper visible warm mask (y<105) of the real native ribbon-only omission test grows from a median 3 to 35 screen pixels in vertical span and from 522 to 5,805 warm pixels over 80 views. The selected source upper ribbon span is ~38 pixels; this is not a measurement of its uninterrupted total length. The orb and its light field, rider model, camera, collision and controls are unchanged.

Per format, 215 matched actual poses have 213 leading-form/ribbon-local changes (182,471 pixels). Both actual omission backgrounds are identical including the seven sampled red-airborne rider backgrounds. All 1,686 lateral-route updates and 240 controls plus six bird records per format remain exact. Among 320 ordinary native screenshots, 22 wing-only views change by 15,636 pixels; 298 remain byte-identical. EXE/CUE agree. Idle pace stays at 200 updates/600 VBlanks; the 329 late-moving updates take 931 versus 913 VBlanks (18 ticks, ~0.30 seconds total), with zero dropped packets.

An independent clean build with different source timestamps and timezone yields byte-identical EXE/BIN/CUE, 809 matching sectors. Highest allocated native address 0x801e63e4 leaves a geometric gap of 105,484 bytes to the configured stack, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-leading-v176.md).

## v0.177 — Tutorial appendage articulation and observed cycle

Dense silent visual samples from source C180–185 at 24 fps (120 frames) and independent C195–199 (96 frames) show the red appendages alternating raised sweeps and narrow downward folds. The dominant first repeat is 15 source frames, about 0.625 s. The previous native idle cycle repeated every 27 updates at 20 fps (about 1.35 s). The new native trial uses a 328-step local phase and side offsets, measured at 12–13 updates (0.60–0.65 s; two-cycle lag 25 updates). The mid-section bends with a delayed phase and side-specific amplitude, while the existing closed folded-shell connectivity, texture and pale root bindings remain intact. The animation blends back to the already studied movement rig over the first 16 run updates, preserving the later gameplay and red-airborne poses. Exact original animation or rig data is not recovered.

Selected red masks in source frames (normalized to 320×240, HUD and lower text region excluded) show median left/right vertical centroids 101/91 and 100/91 in the held-out sequence. Native centroids change from 123/124 to 101/93. Selected red area changes from 4,951/4,604 to 2,844/2,387 pixels versus source 2,618/2,567 (holdout 2,659/2,538). The source and native views differ, these local mask statistics include occlusion, and more extreme folds remain approximate. Three earlier variants were rejected for overly elongated or narrow silhouettes.

Per format, 215 actual matched views have 119 appendage-local changes (1,387,710 pixels) confined to actual neutral shell-only omission support. All 68 late views remain byte-identical, including red airborne poses. Both formats retain 1,686 lateral-route updates, 240 controls and six bird records per format exactly. Among 320 ordinary native screenshots, seven wing-only views change by 74,564 pixels; 313 remain byte-identical. EXE/CUE agree. Idle pace remains 200 updates/600 VBlanks and the 329 late-moving updates remain 931 VBlanks, with zero dropped packets.

An independent clean build with different source timestamps and timezone yields byte-identical EXE/BIN/CUE, 809 matching sectors. Highest allocated native address 0x801e6974 leaves a geometric gap of 104,060 bytes to the configured stack, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-motion-v177.md).

## v0.178 — Woodland trail material and localized light

The surviving PS1 footage C207.5–208.5 and C212 shows a warm ochre/brown rutted woodland strip surrounded by green floor. Two independently authored 128×64 opaque RGB555 indexed pages introduce a local warm trail with matching green entry and edge pixels, and a transition seam at most two five-bit channel levels. Native ground geometry and collision are unchanged; the reconstructed path location is approximate, not original map data. Local color distance indicators improve 181→161, 306→44 and 237→72 in three samples; these are not global fidelity scores.

Per format, 215 actual matched views contain 23 trail-only changes (200,155 pixels), confined to native omission support. All 80 tutorial and 68 late views remain exact. The 1,686 lateral-route updates, 240 controls and six bird records per format remain exact. Among 320 ordinary native screenshots six wing-only views change by 60,188 pixels; 314 are byte-identical. Idle pace remains 200 updates / 600 VBlanks; the 329 late-moving updates take 940 instead of 931 VBlanks (+0.15 s), with zero dropped packets.

Independent clean EXE/BIN/CUE are byte-identical (819 sectors); geometric linked gap 84,844 bytes, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-trail-v178.md).

## v0.179 — Woodland dust plume and local color

The surviving PS1 footage C208 shows warm billowing dust, followed by a green cast around C211 and a mixed plume around C212. The earlier native reconstruction used small cyan stipples. A newly authored 64×64 indexed texture (1,952 visible RGB555 STP words) is rendered using six staggered expanding native translucent quads, with a warm-to-green localized tint confined to the early woodland route. Actual native paired omission frames verify the affected pixels. C208 warm class count changes from 0 to 2,966 (88×75 bounds versus approximate source bounds 81×60); C211 green class 828→4,064 (86×81 versus source 98×75); local green color distance improves 865→90. Source crop includes background ground and camera differs, so this is not an exact alpha, positioning, original particle implementation or overall fidelity measurement.

Per format, 215 matched actual views have 17 smoke-only changes (59,621 pixels); all 80 tutorial and 68 late views remain exact. Both formats preserve all 1,686 lateral-route updates, 240 controls and six bird records per format. Among 320 ordinary native screenshots, four wing-only views change by 14,382 pixels; 316 remain exact. Idle pace remains 200 updates / 600 VBlanks; the 329 late-moving updates remain 940 VBlanks; zero dropped packets.

An independent clean build with different source timestamps and timezone yields byte-identical EXE/BIN/CUE (822 sectors). Highest allocated native address 0x801ece34 leaves geometric gap 78,268 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](wing-smoke-v179.md).

## v0.180 — Day tree irregular bark and directional color

The supplied PS1 C590/C592/C596 views and distinct 2013 Borman still show crooked brown grain with olive illumination toward the trunk edge, not the previous uniform straight yellow-green grooves. Independently authored 64×64 opaque RGB555 bark (36 palette words), alternating UV direction, and a cached directional color table improve the local material, without copying screenshot pixels. New local VRAM slot 960,192 is loaded only once when gameplay terrain first renders; the prior distant renderer remains exact beyond z4000. The brown local color percentile distance improves 397→65; olive/mixed local samples change 49→117 and 147→155, so their palette and the root shape still require refinement. These differently framed source/native samples are not global fidelity metrics.

An earlier candidate introduced a bird-route timing shift; caching the local light and retaining the distant renderer restored all controller and bird records. A second candidate changed the unrelated introductory riddle animation phase; the deferred upload restores all three intro views identically. Per format, 23 matched actual daylight camera views have 18 tree-local changes (333,642 pixels) confined to actual neutral omission support, with both omitted backgrounds exact. All 240 controls and six bird records per format remain exact. Among 320 ordinary native screenshots, 16 daytime views change by 212,119 pixels; 304 remain identical; both formats agree. Near-trunk camera orbit, zoom and retreat states exact, zero drops.

Independent clean EXE/BIN/CUE byte-identical (825 sectors). Highest allocated 0x801ee5d8 leaves geometric gap 72,216 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-trunk-v180.md).

## v0.181 — Day tree buttress geometry and shared collision support

The documented PS1 C590/C596 and 2013 Borman views show a curved, tapering root extending from the day tree. The reconstruction adds one longer independently estimated buttress and shares its exact lower-ring coordinates with the walkable surface and movement guard, retaining the existing solid trunk boundary. The first, overly steep candidate blocked the already playable gem route; it was rejected. The corrected shape preserves the route and uses overlapping integer sectors because rounding of the first implementation left 45 narrow ray-boundary errors (up to 182 units).

An exhaustive 722,704-point integer lattice outside the solid trunk now matches the complete 72-triangle support calculation at every point; 160,551 centre positions have above-ground support. In 380 real controller samples per format (approach, climb, retreat, jump and lateral movement), the earlier root permitted 64 foot-centre penetrations greater than one unit; the new version has zero, with 151 above-ground contacts. Climb and jump landing reach y=-84; observed maximum grounded step 11, retreat returns to y0, health 5/5, zero dropped packets. This is measured centre support of reconstructed geometry, not evidence that the original prototype implemented the same root collision.

Both formats preserve all 240 controls and six bird records. Near-tree orbit x/z and 110 corrected angles remain exact, with the player and camera supported eight units higher; departure restores y0. Among 320 ordinary native screenshots, 16 daytime views change by 108,922 pixels; 304 remain byte-identical, and EXE/CUE agree. Independent clean EXE/BIN/CUE byte-identical (825 sectors). Highest allocated 0x801eea78, geometric linked gap 71,032 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-root-v181.md).

## v0.182 — Day meadow emerald illumination

The supplied C590/C592/C596 views and archived still show bright emerald grass with a softer shadow beside the large tree; the previous native meadow was dark green/teal. Independently calibrated green vertex modulation for the six early longitudinal rows retains the original texture, geometry, red/blue modulation and shading calculation. The blend tapers to the exact former values at z=1450. A first cached-light trial increased the native update rate and shifted unrelated animation frames, so it was rejected. The final implementation retains the previous shading evaluation and measured 120 updates/600 VBlanks.

Actual matched native neutral-colour probes reproduce every baseline camera image exactly. In both formats, 23 camera views show 19 green-only changes (435,852 pixels); the 380 real root-route records, 240 controls, all six bird records, and camera traces remain exact. Across 320 ordinary native screenshots, 54 day-only views change by 1,771,712 pixels, exclusively in the green channel; other 266 views are byte identical. Five selected local RGB percentile comparisons (different source/native viewpoints, not overall fidelity metrics) improve 192→32, 279→58, 162→62, 343→117 and 374→138.

An independent clean build yields byte-identical EXE/BIN/CUE (826 sectors); highest native allocation 0x801eef58 leaves geometric gap 69,784 bytes to the configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-meadow-v182.md).

## v0.183 — Day creature cap, body and articulated appendages

The C590.0–591.2 footage shows a squat, purple-capped creature with a pale underside, followed by a taller blue body with dark facial marks and paddle-like appendages. The new independently estimated low-poly local model uses layered cap rings, a pale-to-blue body, face detail and four tapered dark appendages; the visual alert interpolates with local distance. The creature's original identity, AI and rig are not recovered. Attack conditions, hit and quake logic, collision, player movement and the earlier distant rendering are unchanged. A first candidate that rendered the detailed model offscreen caused a later bird-approach timing regression; it was rejected. The final candidate retains the legacy distant path beyond z1800.

In each format, 42 actual direct poses have 35 creature-only changes (11,214 pixels) and 19 actual orbit poses have 18 changes (13,284 pixels). Both neutral omission backgrounds are exact, and all guest records and zero dropped packets remain exact. Both formats pass all 240 controls and six bird records. Among 320 ordinary native screenshots, nine day-only views change by 2,342 pixels; 311 remain exact, EXE/CUE agree.

An independent clean build yields byte-identical EXE/BIN/CUE (828 sectors). Highest allocated native address 0x801f02e8 leaves a 64,776-byte geometric gap to the configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-creature-v183.md).

## v0.184 — Day creature luminous response

The C591.0–592.8 sequence shows a pale contact flash followed by a bright green central form with four dark paddles and green tips, also visible in the separately attributed 2013 Borman still. Dense source sampling shows the form rising out of the top of the image, then returning toward the foreground. An independent native visual response uses the existing 28-update accepted-hit timer: initial pale flash, a faceted luminous green body, four dark paddles, rotation and estimated rise/foreground drift. A render-only departure direction is set at the accepted hit and reset with the scene. The source does not establish exact effect identity, original trajectory, pickup state or original game mechanism; no new collider, pickup, AI, reward or trigger is added.

Earlier visual trials were too low and dark. In the final native revision, selected Borman-source bright-green RGB percentile distances at three different native poses improve from 338/370/290 to 106/106/81 relative to the first trial (different viewpoints, not overall fidelity metrics). Actual native visible green regions are 500, 1,835 and 3,530 pixels in selected rising and falling poses. The original source has a much closer final camera and greater apparent area; it remains approximate.

Per format, 75 matched actual control views show 56 response-only changes (109,539 pixels), confined to native omission support, with both omitted backgrounds exact and all guest records exact. All 240 controls and six bird records per format pass. Among 320 ordinary native screenshots, only the two attack views change (291 pixels), 318 are byte-identical, and EXE/CUE agree. Independent clean EXE/BIN/CUE identical (830 sectors). Highest allocated 0x801f12ac leaves geometric gap 60,740 bytes to the configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-response-v184.md).

## v0.185 — Day woodland broad ground rosettes

The supplied C590–595 footage shows low broad green radial plants near the large tree. Two existing estimated anchors now use independently authored six-leaf rosettes with broad folded faceted leaves and localized foliage colours. Each of the 84 static mesh vertices follows the reconstructed root surface, raised by 4–17 units; all are outside the trunk radius. The mesh generator is deterministic and the original distant rendering and third clump are retained. The source does not establish exact plant geometry or original coordinates; no collision, AI, gameplay, or camera change is introduced.

Per format, 51 matched native root views show 19,802 changed pixels exclusively within the rosette omission support, omitted backgrounds exact, 380 root controller states exact, zero packet drops, 54 camera checks exact and 240 controls plus bird records exact. Among 320 ordinary native screenshots, 11 day-area views alone change (2,557 pixels), 309 are byte-identical. Independent clean EXE/BIN/CUE identical (831 sectors). Highest allocated 0x801f19dc leaves geometric gap 58,900 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-rosettes-v185.md).

## v0.186 — Red shore cap geometry and landing footprint

The supplied C600–610 PS1 footage shows a low broad red cap with a smooth bright centre, dark crimson/violet edges, a thin pale cyan underside support and purple coloration at contact. The independent native cap now uses a closed 12-sided beveled shell with a flat Gouraud-shaded top, shadowed side facets and thin stem faces attached beneath the cap. Corrected winding removes hidden backfaces; the stem no longer bleeds through the top in the ordering table. The previous elliptical cap (radii 139/125) was narrower than the established circular landing radius 145. The new top is exactly at the existing y=-68 plane and conservatively contains all 66,009 integer landing positions. It does not change the collider, jump, invitation, rebound, ride trigger or distant rendering.

Selected local red-component RGB percentile distances to source C607 (different camera viewpoints) improve from 783 to 175/198/142/174 across four native poses. To C600 they improve from 734 to 102/123/85/101. These are local palette checks, not whole-scene fidelity percentages. The original source geometry and exact dimensions are not recovered.

Per format, 57 matched actual native views show 50 changed views (192,494 pixels), exclusively within cap omission support; both omitted backgrounds exact. All 224 actual shore/orbit/jump/landing/rebound states exact, zero packet drops, 240 general controls plus bird records pass. Daylight benchmark remains 120 updates per 600 VBlanks; maximum polygons 1,468 to 1,436, overflow zero. Among 320 ordinary native screenshots, 40 day-area views alone change (33,726 pixels), 280 are byte-identical; EXE/CUE identical. Independent clean EXE/BIN/CUE identical (832 sectors). Highest allocated 0x801f225c leaves geometric gap 56,724 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-cap-v186.md).

## v0.187 — Animated scenic cyan waterfall at the red shore cap

The supplied C600–610 PS1 footage shows a bright cyan waterfall-like curtain beside the red shore cap, dark bordering cliffs and a glowing white plume where it meets the water. An independently estimated local scenic placement adds a textured sloped curtain, dark narrow bordering stone panels, downward-scrolling periodic flow and additive foam at the waterline. The renderer is limited to the documented early shore vicinity, excludes camera positions too close to the estimated plane and introduces no collider, new land, gameplay trigger, or change to the flight route. The source does not establish exact geometry, original coordinates, flow rate or unseen reverse side.

Earlier scenic trials were rejected: the distant curtain appeared floating above the waterline, and a mistaken cliff atlas V offset visibly sampled unrelated text. The final curtain meets the water; corrected cliff texture coordinates sample only the intended stone tile. Two independently generated 64x32 RGB555 textures occupy unused day VRAM y224–255 under the dialogue region. The flow tile has two identical 16-row periods; foam has transparent edges and STP additive texels. Regeneration is byte-identical. Local color percentile distances from the first attached palette to the final improve 278 to 125 for C607, 310 to 143 for C600 (different viewpoints and compression, not a whole-scene accuracy score).

Per format, 57 actual matched native views show 34 scenic-only changes (378,662 pixels); actual omission backgrounds are exact and 224 controller route states are exact. In 34 pre-invitation shore/orbit views, all 87,875 visible player pixels identified by actual local actor omissions are preserved exactly. 64 stationary captures show 16 distinct flow phases repeating exactly every 32 game updates in a fixed waterfall crop; original animation timing is not claimed. All 240 controls and six bird records per format pass, daytime pace is 120 updates per 600 VBlanks, maximum polygons 1,436 to 1,470, overflow and packet drops zero. Among 320 ordinary native screenshots, 38 day-only views change (140,569 pixels), 282 remain byte-identical; EXE/CUE identical. Independent clean EXE/BIN/CUE identical (838 sectors). Highest allocated 0x801f4e90 leaves geometric gap 45,408 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-waterfall-v187.md).

## v0.188 — Distant rock palette and normal Alice face VRAM restoration

The supplied C607 PS1 footage shows dark reddish-brown grass-capped columns and sharp irregular sunlit ochre spires. The independent periodic panorama now refines the near silhouette shoulders and warm facets, without remapping the landscape or inventing traversable terrain. A constrained palette preserves all 25,340 nonlocal RGB555 words exactly, changes 6,271 local words, and uses 223 distinct palette words. The original two RLE packet sequences (including individual repeat/literal lengths) and compressed lengths 5,913/6,109 words are identical. Deterministic generation was verified. Local source C607 RGB percentile distances at separately selected native/source crops improve 390 to 88, 433 to 123 (spires), 141 to 132 (column). Different views and compression, not entire-game fidelity.

A discovered pre-existing defect was visible during return to the A forest: the normal Alice face was incorrectly displaying unrelated colored pixels. The day panorama overlaps the earlier open-face tile at VRAM 704,0 and the water-fade tile overlaps the blink at 704,64; the cat bark also reuses the blink slot. A dirty-bit flag now restores only overwritten tiles at the authorized return to A, not during the active cat or day scene. Separate actual GPU StoreImage readback diagnostics on the native build show 4,096 corrupt blink words after the cat and 4,096 corrupt open plus 4,096 corrupt blink words after the day load, all zero mismatches after restoration. Five real normal-forest return screenshots now have 133 corrected face-only pixels each; four equal the known intact open face and the fifth restores the correct blink. No unrelated changes are hidden or accepted.

Each format: 108 original horizon test views with 37 horizon-only changes (145,598 pixels inside y<120), 128 camera increments, full wrap and two page crossings preserved. Controls, six bird records and 240 checks per format exact. Among 320 ordinary native screenshots, 100 horizon-only changes (331,737 pixels), five corrected return faces and 215 identical; EXE/CUE identical. Independent clean EXE/BIN/CUE identical (838 sectors). Highest allocated 0x801f4f94 leaves geometric gap 45,148 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-horizon-face-v188.md).

## v0.189 — Calibration floor and SDK debug font VRAM restoration

A real controller route exposed two pre-existing shared-VRAM defects: cold A calibration displays its original green/ochre floor and white development label, but after entering 6/1/5 and returning via A, the calibration floor displayed colorful unrelated horizon pixels and the label was absent. The unavailable-area menu label could also disappear after visiting a health-HUD scene. The day horizon overwrites the separate 64x32 calibration tile at x640,y0; the day-combat health atlas at x960,y0–191 overwrites the PSn00bSDK debug font glyph tile and CLUT. The existing original calibration tile buffer is restored lazily only on toggling into calibration after a day upload. The existing SDK font TIM glyph/CLUT is restored only before actual non-health debug text is drawn, without calling FntLoad (which would close its open streams), changing stream IDs or introducing assets. A later day entry restores its health atlas normally.

Separate actual native GPU StoreImage diagnostics for both formats confirm 2,048 corrupt calibration words -> zero mismatches; each of two font repairs has 1,024 mismatched glyph words and two mismatched CLUT words -> zero. Cold initial texture readbacks are exact. Direct real cold -> day -> unavailable area -> day reentry -> A calibration route keeps all controller records exact, zero packet drops and health 5. The old corrupted return changes 49,520 screen pixels; the repaired screen's bottom y150+ and top label y0–31 are byte-identical to cold calibration, excluding 376 central actor-animation pixels at a different frame. Exactly 1,048 missing-area label pixels are restored; cold and reentered-day screenshots are byte-identical to baseline.

All 240 general controls and six bird records per format pass, all 320 ordinary native screenshots per format are byte-identical to v0.188, and EXE/CUE agree. Independent clean EXE/BIN/CUE identical (838 sectors). Highest allocated 0x801f507c leaves geometric gap 44,916 bytes to configured stack, not runtime free memory. This fixes development-mode presentation and menu notice, not an additional original level or new recovered asset. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](calibration-v189.md).

## v0.190 — Handwritten transparent ride invitation

The supplied C602–605 footage shows the existing ride invitation above a dark translucent band, with narrow irregular cream-to-cyan storybook lettering and visible scene details behind it. The previous native caption used a fully opaque black rectangle and generic serif font. The independent authored glyph strokes now reuse the hand-drawn storybook font, with line widths adjusted to the observed source. Native actual complete glyph extents are x25..291/y160..177 and x25..87/y183..198 (267 and 63 pixels wide); selected source extents normalized from the video playable region are approximately 268 and 63. The band starts at y152, ends at y225, and uses native ABR0 half-background blending. Actual empty 73x20 pixel strip matches computed 5-bit half-blend within two 8-bit levels in every channel. Source alpha and original font bitmap are not recovered. Only day-page 4 drawing and its independent texture change, not the existing text, commands, reveal timer, input lock, jump or invitation mechanics.

Per format, 124 matched controller-driven views, 85 caption-only changes (2,037,783 pixels) strictly inside y150–224; actual render omissions equal and 233 controller records byte-identical, zero packet drops. All 240 general controls and six bird records per format pass. Among 320 ordinary native screenshots, only the two invitation captures change (47,946 pixels), 318 identical, and EXE/CUE agree. Independent clean EXE/BIN/CUE identical (839 sectors). Highest allocated 0x801f55ac leaves geometric gap 43,588 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](ride-caption-v190.md).

## v0.191 — Low cap invitation and eased flight camera

Supplied C602–606 shows a lower camera with broad sky and the cap lower in frame during the invitation and following jumps. Its timing, camera coordinates, original rig and controls have not been recovered. Observed cap color-mask centroids in C605, C606.25 and C606.5 are y219.1/211.8/197.5 at 320×240; the matched native stationary dismissal changes y172.7 to y207.1. Different viewpoints and unresolved cap geometry mean this is a local framing comparison only, not a global accuracy score. The lower camera uses a fixed eye altitude during the existing invitation and free launch, with the original horizontal orbit preserved; a visual-only 100-VBlank weight eases into the existing riding camera and decreases with haze. During riding the low target follows Alice's altitude to retain more of the flying model. The backdrop extends locally from 120 to 145 pixels in the fully low shot. No movement, collision, caption, jump dynamics, ride-state parameters or map geometry change.

PlayStation Museum's [PS1 technical account](https://www.playstationmuseum.com/malice.html) reports that levels used different gravity settings before Xbox standardization, but provides no values. Airborne frames while the caption is visible do not establish an original input sequence or auto-bounce rule. Existing page hold/dismiss, player-driven launch and ride are retained as reconstruction choices.

Each format: 367 exact actual control records for the invite/launch/ride and 495 including the 128-yaw cap orbit, with zero dropped packets. Central horizontal camera ray minimum distance from trunk center 408 units (trunk radius 280). 258 matched views for the route, 116 changed; 386 for the orbit, 244 changed. Existing early pre-invitation camera and flight after tick 100 exact. 240 general checks and 6 bird records per format; only three of 320 ordinary native views changed, 317 exact. 120 updates per 600 VBlanks retained; peak polygons 1470→1343, zero rejected GPU packets. EXE/CUE native images agree. Independent clean EXE/BIN/CUE identical (839 sectors). Highest allocated 0x801f58fc leaves geometric gap 42,740 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](invite-camera-v191.md).

## v0.192 — Free-hover flyer model and articulated appendages

Supplied C602.75–604.50 shows a broad horizontal ochre head with a dark underside and thinner red neck, a full red torso, and narrow rear appendages with repeated zigzag bends. The previous free-hover model reused the mounted flyer's tall diamond head, tapering torso and long nearly straight blades. The independent revised free-hover head and body each use four closed 6-sided rings and two end caps (26 vertices, 48 triangles, 72 consistently wound edges each). The red-brown neck is connected using two narrow shaded strips; the rear appendages use four articulated narrow ribbon sections per side with modest phase variation. The head's native existing texture is modulated with dark ochre and muted olive top highlights. The precise source rig, species, motion timing, and identity/behavior of other visible small distant flyers are unresolved; no additional actors or gameplay are inferred. Mounted-flight mesh, animation, grip, texture and route remain exactly as before. Free-to-mounted shape transition remains a reconstruction choice.

Source-local warm head masks have bounding regions 24×16, 26×15, 30×21 in C602.75, C603.00 and C603.75 at 640×360. Three selected native side-view head bounds with actual omission support change from 13×19, 12×22, 14×21 to 19×16, 21×16, 22×17. Native color quartile distance to the held-out C603.75 head improves 758→215, 873→313, 1172→337 across these viewpoints. All nine source/native color comparisons improve, but they are local measurements with different viewpoints and compression, not a global accuracy score.

Per format, 495 exact controller records through full cap orbit, invitation, launch and flight. 386 matched native views, 219 changed (224,450 pixels), all changes confined to the actual omitted free-hover model support; omissions and mounted flight exactly equal. 240 controller checks, six bird records and nine mounted flyer records per format preserved; 318 of 320 ordinary native views exact, only day-red-cap and day-ride-invite change (1,805 pixels). 120 updates per 600 VBlanks retained; peak polygons 1343→1375, zero rejected GPU packets. EXE/CUE native images agree. Independent clean EXE/BIN/CUE identical (842 sectors). Highest allocated 0x801f6f5c leaves geometric gap 37,012 bytes to configured stack, not runtime free memory. Tested with PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](idle-flyer-v192.md).

## v0.193 — Lossless forest and title atlas memory savings

The independently authored existing 65,536-word forest and 24,576-word title world atlases were stored as raw 16-bit RGB555. Both now use exact 8-bit dictionary indices with 183 and 142 native 16-bit palette words, respectively. All 90,112 words reconstruct exactly, including zero/bit 15 values. Raw 180,224 bytes become 90,762: 89,462 asset bytes saved without adding any staging buffer. Three upload call sites use the existing bounded 14,336-word DMA-safe scratch surface, splitting the large page along complete rows. VRAM coordinates, format, UVs and rendered texture words unchanged.

Independent diagnostic EXE and BIN/CUE builds compare each actual GPU StoreImage readback word to the expected source, three forest uploads and four title uploads per guest: 196,608 + 98,304 words, zero mismatches; FNV32 ae1a934f/75a8e429 exact. The seven observed contexts include cold boot, forest return, and title re-entry from other areas. Normal builds retain the same 14 menu/restore images, with only 1–3 VBlank load-time increases (roughly 17–50 ms at 60 Hz), not per-frame regression. All 240 controls, six bird records, nine mounted flyer records and 320 ordinary native views per format are exact (the boot line changes 33→36 emulated frames). Another 495 cap/flight records and 386 matched views per format remain exact. The 720 native images per format match across baseline and both actual formats. Independent clean EXE/BIN/CUE identical (798 sectors vs 842).

Highest allocated 0x801e125c leaves geometric gap 126,356 bytes to configured stack, previously 37,012 bytes (+89,344 bytes / 87.25 KiB). This is a linked static geometric gap, not measured runtime free RAM. The extra room supports continued texture/model improvements without changing existing graphics. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](forest-atlas-v193.md).

## v0.194 — Mounted flyer head geometry and ochre material

Supplied C613 and C614 show a vertical rounded ochre sack-like head instead of the previous bright pointed diamond. The revised mounted-only head uses four closed six-sided rings and two end caps (26 vertices, 48 triangles, 72 consistently wound edges), retaining the original neck, crest, beak, antenna and hand-grip anchors. The existing texture is modulated with muted ochre and dark underside color. A first broader trial was rejected because head width/height drifted away from the documented silhouette; the final elongated narrower rings improve the local proportions. The free-hover geometry from v0.192 remains unchanged. The source rig, scale, transition and lighting are not recovered exactly.

Source-local warm head bounds C613 and C614 are 25×43 and 25×36 at 640×360. Four native selected mounted views with actual omission support change bounds 16×21→16×23, 17×23→17×28, 18×23→17×28, 17×23→17×28. Held-out C614 color percentile L1 distance improves 926→246, 935→238, 964→242, 961→246; all eight color comparisons and four local width/height ratios move closer. Different camera viewpoints and source compression preclude a global fidelity score.

Per format, 495 exact controller records through full cap orbit, invitation, launch and flight. 386 matched native views, 129 changes (46,600 pixels) exclusively on mounted-head omission support; omitted backgrounds, free hover and other gameplay exact. 240 controller checks and six bird records per format preserved, 74 mounted update samples and eight wing phase bins with exact grip/wings/texture hash; maximum flyer polygons 52→70, below the existing threshold of 90. 320 ordinary native views: only eleven mounted-flight views changed (3,613 pixels), 309 identical. EXE/CUE actual images identical. Independent clean EXE/BIN/CUE identical (799 sectors). Geometric linked gap 124,820 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](mounted-head-v194.md).

## v0.195 — Mounted flyer folded wing membrane and shading

Supplied C613–616 shows dark red-brown narrow angular wing-like panels, rather than uniformly bright red straight-looking blades. The original source rig and exact identity of overlapping small flying forms are not recovered. The independent mounted renderer retains all leading-edge joints, phase, tip and span, but gives the three membrane segments a broader asymmetric chord, a raised/lowered phase-dependent midrib, and two differently shaded panels using the existing native texture. The rear fold is darker and the tip is dark red; the free-hover model does not change. A more complex concave edge trial was rejected because it added one VBlank at mounted update 37 and shifted subsequent controller state. The accepted version restores exact timing and observations.

Source-local RGB percentile comparisons with actual mounted blade omission support: C613 distances 340→116,348→126,332→124,340→120; C613.375 392→135,401→149,375→143,383→139; held-out C616.375 326→111,333→123,317→119,325→115 across four native views. All twelve local comparisons improve, but camera positions and compression differ, and this is not a global accuracy score.

Per format, 495 exact controller records through full cap orbit, invitation, launch and flight. 386 matched native views, 129 changes (85,840 pixels) exclusively on mounted-blade omission support; omitted backgrounds, free hover and other gameplay exact. 240 controller checks and six bird records per format preserved, 74 mounted update samples and eight wing phase bins with exact tip/span/grip/wings/texture hash; maximum flyer polygons 70→82, below existing threshold 90. 320 ordinary native views: only eleven mounted-flight views changed (7,602 pixels), 309 identical. EXE/CUE actual images identical. Independent clean EXE/BIN/CUE identical (799 sectors). Geometric linked gap 124,164 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](mounted-wing-v195.md).

## v0.196 — Floating island grass light and distant LOD correction

Supplied C621 and C625 show a vivid green center, darker grass rim, and visibly darker adjacent island. The four existing independent native island meshes keep their support and side material, while each top receives a fixed, packed RGB Gouraud color field. The 36 precomputed values populate all eight rim vertices and center per island in both LODs. This also fixes a pre-existing source bug: the old distant branch read the uninitialized local rim light array. No movement, level topology, textures, island positions/radii, key/collectible triggers, camera or collision geometry change. First dynamic tint trials added one VBlank at ride update 37 and shifted later controller states; rejected. The static light table restores exact timing.

Selected source-local green-mask RGB percentile distances improve C625 central island 123→51, west comparison 123→37, darker adjacent key-side 54→52, C621 flight comparison 186→101. Four local comparisons at differing camera viewpoints/compression, not a global metric. The source does not establish exact original illumination.

Per format, 495 exact actual controller records through full cap orbit, invitation, launch and flight. 386 matched native views, 289 changes (391,320 pixels) strictly on actual cap-top render omission support, including 161 preflight/distant views. In 320 ordinary native views, 59 cap-only changes (126,338 pixels), 261 exact. All 240 controls, six bird records and nine mounted flyer records preserved. Actual island orbit 128 yaw increments verifies all 32 support edges (0xffffffff) and exact side atlas hash 09acc1ce; 108 matched route/orbit images, 33 cap-only changes (217,533 pixels). Omitted backgrounds agree exactly, no GPU packet drops. EXE/CUE actual images identical. Independent clean EXE/BIN/CUE identical (799 sectors). Geometric linked gap 124,164 bytes to configured stack, unchanged, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](island-light-v196.md).

## v0.197 — Floating island contact shadows and key grounding

Supplied C625 shows a dark elliptical contact shadow beneath the key on the adjacent suspended island. The native renderer now draws a fixed subtractive Gouraud ellipse directly on the existing key-side cap after landing, while the key remains uncollected. A small inferred player contact shadow fades with jump height and shrinks near support boundaries; it is a visual approximation rather than confirmed original actor shadow. No level geometry, key locations, controls, movement, collision or collection logic changed. The shadow uses eight PS1 G3 triangles per ellipse and ABR2 subtraction with no new textures. An early ordering trial darkened visible Alice pixels; rejected. The accepted OT ordering and key shadow preserve actor and key pixels in the recorded orbit.

Per format, 495 controller records and 386 invite/flight views are identical to v0.196. 240 controller checks passed exactly, with 320 ordinary native views: six changed, 109 darkened pixels, 314 exact. The 128-yaw island orbit and route produced 108 images, 11 changed containing 637 darkened pixels, zero brightened pixels and zero changed pixels overlapping actual independent actor and key render-omission masks. All 32 support edges remain exact. Exhaustive geometric check: 296,908 eligible centers and 2,375,264 player rim vertices inside conservative existing support (minimum margin 0.78668); eight key rim vertices inside support. Both formats' actual images agree exactly. Independent clean build has byte-identical complete EXE/BIN/CUE (800 sectors), geometric linked gap 122,372 bytes (not runtime free memory). PCSX-ReARMed HLE only, not physical PS1. The source does not establish exact shadow material or geometry.

See [evidence notes](island-shadow-v197.md).

## v0.198 — Compact angular human ponytail silhouette

User-provided PS1 stills 10 and 11 show bulky angular red-orange hair lobes with a relatively compact lower taper; C730 supplies a moving profile. The native normal-form model had oversized long red lobes in orbit. The existing closed local ponytail rings were refined: lower lobe centers move inward slightly, the terminal ring ends six units higher, with narrower lower width and depth. Root, gold binding, high crown, texture, joint motion and body/face remain unchanged. This is a conservative silhouette interpretation of the supplied views, not a measured recovered mesh.

Per format, all 240 native controller checks, six bird records and 74 mounted flyer update samples preserve the existing controls and timing. 320 ordinary native views: 200 local actor-region changes totaling 136,481 pixels, 120 exact. In eight absolute-frame orbit views and 31 actual stride/jump views, all 44,679 changed pixels are confined to the common true tail-render omission support, controller records exact. Visible tail contribution decreases 16,878 to 13,526 pixels in orbit and 57,812 to 47,389 in the stride/jump suite; all eight orbit angles are more compact. These are native render measurements, not historical fidelity percentages. The intended source silhouette is smaller and more angular, with scale and camera differences unresolved. Both formats' actual 359 images agree byte-for-byte. Independent clean build has byte-identical complete EXE/BIN/CUE (800 sectors), geometric linked gap 122,372 bytes unchanged (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](hair-silhouette-v198.md).

## v0.199 — Broader layered red-orange fringe material

The supplied high-quality PS1 still 10 and moving C730 view show broad red-orange fringe locks hanging over the forehead rather than the old narrow sawtooth texture. The independent face and blink atlases now use three broader, slightly uneven locks, deeper red seams, warm ridges and a retained blue band. Exactly 618 normal-face and 617 blink RGB555 words change in rows 8–22, columns 8–55; lower eye/face rows, blue forehead band, Bat atlas, geometry, animation and controls are untouched.

After a dark trial and a brighter trial regressed high-quality source local colors, a balanced warm material improves all four selected daylight orbit comparisons to still 10 (RGB percentile L1 distances 276→246, 205→126, 188→138, 204→163) and C730 holdout (271→195, 290→249, 259→229, 253→188). Dim user still 11 is a different lighting context and remains mixed; exact original palette unresolved. These are local comparisons at different angles and compression, not a global metric.

Per format, 240 actual controls and all bird/flyer records preserve the previous result. 320 ordinary native views: 84 changed, 12,495 pixels; 149 idle-route captures: 43 changes, 3,494 pixels; 172 movement-route captures: 64 changes, 7,389 pixels. Across all 641 captures, all 23,378 changed pixels are within actual diagnostic marker coverage of the changed fringe texels plus eleven trial-only texels; 8 exact absolute-frame orbit records and 31 exact stride/jump records. The actual damage capture remains red across every one of its 171 changed pixels. EXE/CUE match all actual images exactly; independently clean EXE/BIN/CUE identical, 800 sectors, linked gap122,372 bytes unchanged (not runtime RAM). PCSX-ReARMed HLE only, not physical PS1.

See [evidence notes](fringe-v199.md).

## v0.200 — Carved stone borders on the lunar ruin platforms

The supplied PS1 C1550 and C1560 footage shows dark teal spiral relief along the exposed upper ledge, ochre carved panels below, and mossy platforms. The previous native platform material looked like bright timber planks. The 64x64 side tile is now independently authored carved stone: a teal elliptical spiral band over dark warm relief ovals; existing decorative rails and braces retain their actual geometry, with darker stone-like tint. All 4,096 right-side RGB555 words change; the 4,096 ground tile words, coordinates, support shapes, controls and collision logic are exact. No claim is made that the precise original geometry is recovered.

Raw source-local C1550 palette distances (RGB percentile L1; pixels max>10) improve on the three selected native views: upper spiral 377→114, 404→114, 393→114; lower warm side 371→31, 371→31, 371→53. C1560 held-out upper relief 379→144. These comparisons use different camera angles/compression and are not a global metric. The source remains dark; the new teal band and brown panel remain legible on the original native route.

Per format, all 240 controls, all flyer/bird records and 384 actual camera orbit packet/position records are exact. Actual brink blocking, both gap jumps and all three platform orbits preserve position, health and support state. 320 ordinary native views: seven local changes, 49,806 pixels, 313 exact. 227 actual route/orbit views: 31 local changes, 306,588 pixels, all 24 orbit captures change. All changed pixels remain within actual independent decorative side/rail marker coverage. EXE/CUE match all 547 actual captures byte-for-byte, with zero dropped packets. Independently clean binary identical EXE/BIN/CUE, 800 sectors, geometrical linked gap 122,372 bytes unchanged (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](ruin-stone-v200.md).

## v0.201 — Dark organic moss on the lunar ruin platforms

The supplied PS1 C1560 and held-out C1570 footage shows a dark, irregular green mossy platform interior with localized broad growth rather than the previous bright green high-contrast tile. An independently authored 64x64 seamless ground tile uses uneven clusters of 90 small tapered growth shapes, subtle moss variation and localized shadows. A first dark repeating wave pattern was rejected as overly regular. All 4,096 left-ground RGB555 words change; the 4,096 carved side words, all other game source, geometry, illumination logic, support shapes and controls are unchanged.

Raw source-local C1560 green-mask palette distances across three native ground views improve 615→65, 631→65, 615→65; held-out C1570 improves 602→70, 618→70, 602→70. The former wave trial distances were 81/89/81 and 86/94/86. These local percentile comparisons use different camera and lighting conditions; not a global metric. The intentionally darkened growth preserves visible stone borders and player readability; precise original texture and lighting are unknown.

Per format, all 240 controls, all flyer/bird records and 384 actual camera orbit packet/position records are exact. Both gap jumps, three platform orbits and brink blocking preserve root, health and support state. 320 ordinary native views: five local changes, 12,551 pixels, 315 exact. 227 actual route/orbit views: 29 changes, 112,238 pixels; all 24 orbit captures change. All changed pixels remain within actual independent ground marker coverage. EXE/CUE match all 547 actual captures byte-for-byte, with zero dropped packets. Independently clean binary identical EXE/BIN/CUE, 800 sectors, geometrical linked gap 122,372 bytes unchanged (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](ruin-moss-v201.md).

## v0.202 — Tapered carved stone columns in the lunar ruins

The supplied PS1 C1560 footage shows dark carved vertical masonry with spiral/fluted relief, not the plain rectangular green boxes previously used as decorative columns. Rebuilt the native visual model as seven tapered square rings inside the previous base/shaft/cap envelope, using the existing independently authored stone atlas for the carved spiral and flute panels and a compact dark top. Initial two-sided trial had unwanted cap overdraw; the first culling trial omitted visible cap/base faces, so both were rejected. The accepted native screen winding preserves visible surfaces and reduces unnecessary submission. All other source, texture atlases, platform coordinates, physical support and collision logic are identical.

Three selected raw source-local green-mask palette distances to C1560 improve 679→557, 581→483, 492→451, and a brighter carved-stone C1580 comparison improves 575→483, 619→503, 626→503. These are local palette measurements at differing camera/light contexts, not original mesh measurements or overall accuracy. Source exact pillar placement remains unknown.

Per format, all 240 controls, all flyer and bird records, 384 actual camera orbit normalized packet/position records and 24 near-column probe records are exact. Camera packet peaks 57,396→57,576, 56,140→56,252, 60,244→60,396 bytes (112 KiB capacity); zero dropped packets. Both gap jumps, three landing platforms and blocked approach/retreat preserve prior state. 320 ordinary native views: six changes/22,232 pixels; 227 actual route/orbit views: 30 changes/135,511 pixels; 222 near-column route views: 26 changes/145,326 pixels. Common true pillar omission yields local render support; visible contributions decrease 22,232→20,296, 136,306→124,627 and 145,393→131,652 pixels. All 769 actual EXE/CUE captures match. Independent clean EXE/BIN/CUE identical 801 sectors; geometric linked gap 121,700 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

The near-column probe also exposes the existing close-range visual contact between Alice's boot/hair and the decorative pillar base at the edge. The current milestone changes pillar shape and material, not the floor or movement; a separate contact-clearance correction is being evaluated, without inventing original collision data.

See [evidence notes](ruin-pillars-v202.md).

## v0.203 — Corrected visible pillar contact at the lunar platform edges

The actual controller route revealed an existing visual contact issue at all three lunar ruin platforms: Alice's shoe and hair geometry could enter the decorative stone column even though the established root support correctly blocked an approach beyond the platform edge. Independently instrumented native diagnostic builds using the actual transformed actor vertices confirmed 61 of 72 approach/orbit/blocked/retreat poses had positive interior vertex calls (19,556 repeated calls, including 9,297 foot and 7,171 hair; maximum horizontal penetration 45 world units). Counts are repeated calls at sampled poses, not unique vertices. The exact original pillar placement and collision rules remain unknown.

Moved the three decorative pillar centers outward by 56, 56 and 78 world units respectively, with attached dark carved stone corbels below the rendered platform and lower supports holding the pillars. The original controller logic, physical support boundaries, two gap jumps, brink blocking and movement route are unchanged; no new walkable floor is added. An initial 66-unit shift at the third pillar still produced 22 foot calls at depth 7 in one pose. The final placement clears all 72 diagnostic poses per format: zero interior vertex calls. Seventy original pose samples emitted the actual actor envelope; two at one stationary camera angle did not. Rechecking those at nearby camera angles with identical root, health and collision state completes 72 measured envelopes: the nearest pillar plane remains at least five world units away from actual transformed vertices, and vertices remain at least 21 units above the corbel. This proves separation for the tested poses, not every possible pose or recovered original collision data. The diagnostic patches and direct input test are included but not in the retail executable.

Per format, all 240 controls, all flyer/bird traces, 384 normalized actual camera orbit packet/root records and 72 direct approach/orbit/blocked/retreat pose records preserve the previous retail result. Both gap jumps and all three platforms remain playable with the same roots and collision counts. 320 ordinary native views: six changed, 41,682 pixels; 227 route/orbit images: 30 changed, 208,441 pixels; 72 close contact views changed 748,228 pixels, entirely within the common real pillar/support render omission footprint. EXE/CUE all 619 actual images byte-identical. Peaks 58,392/56,536/61,288 bytes, below 112 KiB packet capacity, zero drops. Independent clean EXE/BIN/CUE identical 801 sectors; linked geometric gap 120,916 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](pillar-contact-v203.md).

## v0.204 — Faceted magenta-gold suspended shell in the lunar chamber

C1623 and C1625 from the supplied PS1 gameplay show a broad mottled magenta shape, golden lower band and two pale suspension strands beside Alice. The former native approximation comprised two stacked pointed gems. The new independently drawn shell has four eight-sided chamfered rings and two caps, faceted transitions, mottled pink/gold texture and a visibly broader yellow band. The 64x64 RGB555 atlas preserves all 1,024 original relief words in its upper-left quadrant; 2,048 new independently authored words occupy the right half and 1,024 unused lower-left words remain zero. The first rounded and thinner yellow candidates were rejected. A source-local C1625 warm-mask connected region has approximately 0.606 pink fraction; three native close views are 0.580/0.622/0.591 versus 0.927/0.807/0.850 in the older near-distance views. This is a local color balance measure, not a whole-model or scene fidelity score.

The rendered shell is offset 74/78 world units from the existing provisional proximity anchor so that it is visible beside Alice in the observed approach. Its original position, function and collision rules are not recovered. Direct controller tests at the original anchor (1260,2010) and at the displayed center (1330,2090) preserve HP, jumps and gold pickups. A visible overlap can still occur if Alice deliberately stands under or jumps into the display itself; the prior version had the same problem at its old center. This milestone does not claim solid contact clearance, and no new blocking, damage, collection or interaction rule is invented. The established protagonist movement and physical floor/collision rules are unchanged.

Per format, 240 native standard controls, 512 near/retreat orbit packet/root records, and 63 direct center/anchor pose records agree with v0.203 after normalizing packet sizes only. Maximum packet peaks 46,228/53,668 (near) and 45,020/51,068 bytes (retreat), zero drops. 372 native views per format: 320 standard (315 unchanged), 34 orbit, nine direct and nine area-load views. All 48 changed views and 102,855 changed pixels are confined to the actual shell omission footprint. All 372 EXE/CUE views identical. Three genuine load/re-entry transitions retain identical timing and images; native VRAM readbacks confirm all 4,096 atlas words and both neighboring 4,096-word regions exactly, on all three loads in both formats (hash 37818786, zero atlas/neighbor mismatches). Independent clean EXE/BIN/CUE identical; 804 matching sectors and linked geometric gap 113,780 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](moon-pink-v204.md).

## v0.205 — Faceted luminous orange core and branching warm veins

C1630 and C1631 of the supplied PS1 footage show an angular, almost square orange core with branching yellow veins, separate from the pale sweeping streak. The old native core was a small simple pointed golden gem, with a few bright triangles. It is now a rotating closed four-ring chamfered cuboid, four eight-sided rings and two cap centers, using an independently generated branching red/orange/yellow material. Two earlier candidates with rounded corners and a too-uniform orange base were rejected. The new material occupies the unused lower-left 32x32 quadrant of the existing 64x64 atlas (1024 RGB555 words); all 3072 words of the relief, hanging shell and other atlas area are identical.

In the two supplied core crops, the warm pixels have median RGB 241/107/6 and 243/86/4, with green quartiles 59/107/176 and 51/86/138. Three closer native views, isolated with the actual core-render omission mask, have old median RGB 222/186/41, 230/194/49, 222/186/41 and new 246/113/8, 246/121/8, 246/113/0; all six local L1 color differences improve. This is a color study, not a global fidelity score or exact recovered texture. The former live animation clock, bob and fixed core center remain unchanged, and the geometric envelope fits within the previous radius; the separate sweep, body collision proxy, and provisional terminal reaction are unmodified.

Per format, all 240 controls, 588 direct route/sweep/orbit/contact/ending state records and all related health/collectible state stay identical after normalizing packet sizes only. A complete 144-frame sweep at the safe root preserves HP 4; 128 orbit records preserve HP 4; a directed 20-step approach then produces the established 4-to-0 terminal contact at (1630,2320) and subsequent black screen, not an invented death mechanic. Tests run twice, normal and close view. Maximum packet sizes 37,112 and 49,884 bytes respectively; zero drops. 400 native images per format, 70 changed (114,091 pixels) exclusively inside the actual core omission footprint; 316/320 ordinary screenshots unchanged. All 400 EXE/CUE views identical. Actual VRAM readbacks of all 4,096 atlas words plus both 4,096-word neighbors on three genuine loads per format: no mismatches, hash 9eac505f. Independent clean EXE/BIN/CUE identical; 805 matching sectors, geometric gap 113,044 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](moon-core-v205.md).

## v0.206 — Soft additive gold sweep with native GPU gradients

C1628 and C1631 of the supplied PS1 footage show a separate wide yellow/cream luminous streak, with a bright pale center and softer irregular warm edges. The former native approximation comprised four flat filled triangles. It is now a two-ring, 12-segment elliptical gradient with native Gouraud-interpolated additive PS1 GPU packets, retaining the existing center, clock and conservative outer x/z extent. The first darker orange halo was rejected for the brighter yellow-gold rim and broader inner region. No texture atlas, core geometry, physical world support, damage, movement or effect timing changes; the original PS1 effect implementation and exact scene cut sequence remain unknown.

The isolated warm-pixel RGB quartiles of the two supplied streak crops are compared with four actual emulator close views using the common sweep-render omission footprint, excluding unrelated pixels. All eight local summed L1 quartile distances improve (C1628: 289→145, 232→181, 289→150, 232→144; held-out C1631: 276→140, 231→170, 276→149, 231→133). The former flat effect had two visible warm colors in these views; the new gradient has 307, 486, 313 and 340 distinct warm RGB values, including additive scene compositing and PS1 dithering. This is a local color/gradient study, not a global scene fidelity or original texture recovery claim.

Per format, all 240 controls and 588 direct route/sweep/orbit/contact/ending state records are identical after normalizing packet sizes only. A complete 144-frame safe sweep retains HP 4; 128 orbit records preserve HP 4; the 20-step approach then produces the same 4-to-0 terminal contact at (1630,2320) and black screen. Each test is repeated normal and close view. Maximum packet sizes 38,328 and 51,100 bytes respectively; zero drops. 400 native images per format, 57 changed (102,544 pixels) exclusively inside the actual sweep-render omission footprint, including 314/320 ordinary screenshots unchanged. All 400 EXE/CUE views identical. Independent clean EXE/BIN/CUE identical; 805 matching sectors and linked geometric gap 112,244 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](moon-sweep-v206.md).

## v0.207 — Local warm light pool on the last lunar chamber floor

C1628 of the supplied PS1 footage shows a concentrated, mottled yellow/orange/green pool on the chamber floor below the separate luminous streak, with other regions in deep shadow. This reconstruction now modulates only the existing floor material with a broad local elliptical warm light field near the existing sweep center, radii 300 by 230 world units and squared falloff; the light's motion is an evidence-guided approximation, not recovered original lighting behavior. All texture words, wall and actor lighting, rendered floor geometry, world support and contact logic stay unchanged. A narrow, faint candidate was rejected; a broader candidate was then optimized by caching the 6x6 shared vertices once per frame. All 80 actual targeted images are byte-identical to the broader uncached candidate.

The local pixel changes are confined to the actual floor-render support. In five native close views, the mean red/green values of changed floor-supported pixels (excluding the very bright effects) rise from approximately 13/11 to 36/34, 18/15 to 38/35, 13/11 to 35/34, 6/6 to 23/24, and 16/13 to 37/36. The retained colored stone pattern becomes legible around the glow without making the whole chamber uniformly bright. This is measured native lighting, not a global fidelity score or exact recovered light data. Source placement and object behavior remain provisional.

Per format, all 240 controls and 588 direct route/sweep/orbit/contact/ending state records are identical after normalizing packet sizes only. A complete 144-frame safe sweep retains HP 4; 128 orbit records preserve HP 4; the 20-step approach then produces the same 4-to-0 terminal contact at (1630,2320) and black screen. Each test is repeated normal and close view. Measured emulator VBlank pace stays intact: 144 safe updates 576 VBlanks, 128 normal orbit updates 555→554, close orbit 564→564, 28 approach updates 112→112. The unoptimized candidate used 557/566 orbit VBlanks. Maximum packet sizes 38,328 and 51,100 bytes respectively; zero drops. 400 native images per format, 87 changed (503,642 pixels) entirely inside the actual floor-render omission footprint, with 310/320 ordinary screenshots unchanged. All 400 EXE/CUE views identical. Independent clean EXE/BIN/CUE identical; 806 matching sectors and linked geometric gap 111,380 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](moon-floor-v207.md).

## v0.208 — Broader angular free ivory glove and flattened fingertips

Supplied user still 10 shows Alice's free ivory glove with a wider, flared angular palm, a small thumb and short staggered fingertips. The former native glove was conspicuously narrow and ended in pointed triangles. The new free glove has a broader lower palm (half-width 9→13 local units), three independently shaped flat-edged four-faced wedges and a slightly broader thumb. The total nominal primitive count is unchanged; two more expensive intermediate meshes were rejected. The carried Bat grip, wrist/arm joints, animation, textures, movement and terrain/collision logic remain exactly as before. The original source mesh and precise glove proportions are not recovered.

In absolute-frame native front and quarter views, the independently isolated pale free-glove support broadens from 13x12→17x13, 10x10→14x12, and 11x11→12x11 pixels respectively, with 93→123, 67→101, and 71→74 pale pixels. The shape and size are closer to the visible flared source silhouette in those views; they are not an overall fidelity score. The side view remains comparatively narrow. All 8 actual equal-phase orbit and 31 stride/jump views have exact state in both formats; 33 changed images and 698 pixels all fall within the actual free-glove omission support. The standard 240 controller checks and other bird/flyer records are identical apart from render-work counters: 320 full views, 183 changed, 5,550 pixels total and at most 85 per image. The targeted omission independently isolates the contribution rather than assuming all dynamic full-suite phases match a stripped build.

Across normal and close lunar contact tests each format, safe sweep timing remains 576 VBlanks, orbit 554→555 normal and 564→564 close, approach 112→112; the original provisional health and terminal contact state remains identical. Three regional stress paths cover 2,816 escort, 256 sand and 512 fire packet/state records per format, no drops; peaks 101,688, 61,148 and 67,696 respectively, timing assertions retained. The existing actual transformed-vertex pillar instrumentation repeats all 72 approach/orbit/blocked/retreat poses and nearby-angle rechecks per format: no contact vertices, all 72 measured envelope samples clear by at least five world units; this is not a guarantee of all possible positions or restored original collision data. All 872 retail comparison views in the tested modes match byte-for-byte between EXE/CUE. Independent clean EXE/BIN/CUE identical; 806 matching sectors and linked geometric gap 110,308 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](free-glove-v208.md).

## v0.209 — Raised cyan ankle cuff with deep-blue toe and original sole footprint

Supplied user stills 10 and 11 show a clearly raised cyan ankle cuff, with the deep-blue toe and pale sole visible separately. The former native shoe was too low at the cyan ankle band. Only its upper ring is lifted by seven local units, widened slightly, and shifted toward the ankle: top y −14→−21, width scale 76→83, length scale 56→58 and z center 11→5. The four lower rings, bottom y, outsole and toe footprint remain identical. An intermediate all-cyan front band covered too much of the blue toe; the final front facets use the existing blue/cyan atlas boundary so the lower shoe remains blue while the cyan rim is taller. No new triangles or texture words, joint, movement, animation or world-support changes. The exact original dimensions remain unknown.

In actual absolute-phase rendered views using the common shoe omission mask, vertical extent of cyan pixels rises in five sampled orientations by 2, 3, 2, 2 and 3 pixels respectively (34→36; 27→30; 16→18; 28→30; 33→36). Overall cyan pixel count is not forced higher: the front view deliberately retains more blue toe (297→236), matching the visible two-tone arrangement. The comparisons are native visual measurements, not an exact recovered mesh or a global fidelity score. The eight absolute-phase orbit views and 31 stride/jump views keep exact state; all 39 changed images and 9,532 altered pixels are within actual shoe omission support. The standard 240 controller checks and other bird/flyer records are identical apart from render-work counters: 320 full views, 195 changed; 20,929 pixels total and at most 447 per image.

Across normal and close lunar contact tests each format, safe sweep timing remains 576 VBlanks, orbit 555→554 normal and 564→564 close, approach 112→112; the provisional contact/damage and ending sequence is identical. Three regional stress paths cover 2,816 escort, 256 sand and 512 fire packet/state records per format, no drops; peaks 101,528, 61,004 and 67,504 respectively, with benchmark timing retained. The actual transformed-vertex pillar instrumentation repeats all 72 approach/orbit/blocked/retreat poses and nearby-angle rechecks per format: no contact vertices, all 72 measured envelope samples clear by at least five world units; this is not a guarantee of all possible positions or restored original collision data. All 872 retail comparison views in the tested modes match byte-for-byte between EXE/CUE. Independent clean EXE/BIN/CUE identical; 806 matching sectors and linked geometric gap 109,860 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](boot-cuff-v209.md).

## v0.210 — Glossy asymmetric heart icon with left glint and crimson shadow

Supplied PS1 C1628/C1630/C1631 and separately C730 show the health heart with unequal lobes, bright small left specular reflection, subdued warm reflection on the right, dark red lower point and subtle purple reflected rim. The former native icon was symmetrical and rather uniformly bright red. Independently re-shaded the project's own native heart using a darker diffuse field, two small highlights and a restrained violet reflected rim; the authored silhouette is gently deformed to lower the right lobe and shift the point. No video pixels are copied. The exact original sprite is not recovered. Only the heart's 30x32 portion in each of six RGB555 health states changes (3,078 words total); all 6,528 other words, the digits, count, position and draw code remain identical. All six states stay distinct.

The seven warm-pixel RGB quartiles/percentiles of four source crops were compared with the native pixel palette: summed L1 distances improve C1628 483.8→148.3, C1630 470.0→142.5, C1631 474.1→140.6, held-out C730 471.2→155.7. This is a local color-balance measure, not a global fidelity score. The source shape is explanatory, not exact recovered data.

Per format, all 240 controls, bird/flyer records and 588 direct route/sweep/orbit/contact/ending records including packet and emulator VBlank timing are identical. 400 native images per format, 309 changed (165,828 pixels) exclusively inside the 30x32 heart rectangle. All 400 EXE/CUE views identical. Actual VRAM readbacks of all 12,288 health atlas words (six states) on three real lunar loads per format: no word/hash mismatches, hash c292826e. Independent clean EXE/BIN/CUE identical; 807 matching sectors and linked geometric gap 109,076 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](hud-heart-v210.md).

## v0.211 — Independently hand-shaped icy blue health numerals and slash

Supplied PS1 C714/C717/C720/C835/C1628/C1631 show distinctive slender, calligraphic health numerals, with cool white highlights at the top and dark blue lower strokes, a steep slash and curled denominator. The old native font used heavier block-like white numerals. This independently drawn set uses manual curved and angular strokes for 0–5, a tapered slash and curled 5, with a white-to-icy-blue gradient and dark navy silhouette. A darker first candidate was rejected for the slightly brighter final gradient. The existing glossy heart and all 5,760 heart-region RGB555 words remain identical; only 2,768 words in the glyph region change. HUD rectangle, six unique health states, count and behavior are unchanged. No source screenshot pixels are copied and no original font data has been recovered.

Four dark-background source glyph crops were compared with the corresponding native glyph-region color percentiles: summed L1 distances improve C717 (3/5) 608.9→190.9, C835 (5/5) 586.9→158.6, C1628 (1/5) 636.5→187.4 and C1631 (0/5) 562.1→238.5. This is a local color-balance measure, not a global fidelity score or exact glyph reconstruction. Each of the six actual rendered live health values was checked independently against the six native numerator templates, allowing the observed one-pixel raster alignment. All six choose the correct state, with a score margin of 26.93 or greater in both formats.

Per format, all 240 controls, bird/flyer records and 588 direct route/sweep/orbit/contact/ending records including packet and emulator VBlank timing are identical. 400 native images per format, 309 changed (152,583 pixels) exclusively inside the glyph HUD rectangle; the heart and all other screen pixels remain unchanged in the tested images. All 400 EXE/CUE views identical. Actual VRAM readbacks of all 12,288 health atlas words (six states) on three real lunar loads per format: no word/hash mismatches, hash b9d2cec2. Independent clean EXE/BIN/CUE identical; 808 matching sectors and linked geometric gap 106,292 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](hud-glyph-v211.md).

## v0.212 — Dark teal carved final-chamber wall material

Supplied PS1 C1628/C1630/C1631 show dark, teal-green irregular carved panels and bands in the last lunar chamber. The earlier native walls used generic warm masonry. An independently authored 64x64 RGB555 atlas with irregular rounded relief, staggered broad stone panels and worn edges, plus a local cool wall-only tint, is applied to the existing wall planes. The original approximation of wall locations, bead geometry, floor, props, physics, collision and sweep contact are unchanged. The earlier repetitive square-spiral material was rejected; a subsequent indexed-encoding experiment recovered exactly the same 4096 words, but changed cold-boot phase by one VBlank and affected unrelated snapshots, so the raw atlas is retained rather than accepting that visual regression. No original texture or light data have been recovered.

Four native local views were compared with two user-supplied wall crops at C1630/C1631: percentile RGB distance improved in all eight combinations (64→38, 61→41, 86→44, 85→45, 94→50, 93→57, 64→36, 61→41). These are local color-balance measures, not a global fidelity score or exact reconstructed original art. The underlying architectural layout remains approximate.

Per format, all 240 controls and 588 direct route/sweep/orbit/contact/ending records are unchanged, as are the state traces for 34 additional orbit views. Tests include 144 safe sweep updates with HP4, 128 orbit records, the exact 4-to-0 terminal contact at (1630,2320) and black screen; zero packet drops. Normal orbit requires one additional emulated VBlank (554→555 over 128 updates); close (564), sweep (576), approach (112) and each cold/re-entry area load (3) are unchanged. 434 native views per format, 122 changed (2,442,438 pixels); EXE and CUE images identical, 310 of the ordinary 320 images unchanged. All 2,442,438 changed pixels are within the actual visible magenta wall-marker footprint; the common omission also confirms the independent wall draw. All 4,096 new texture words and 24,576 neighboring words read back without mismatches on three real area loads per format (hash bfda99f5). Independent clean EXE/BIN/CUE identical; 813 matching sectors and linked geometric gap 96,308 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](moon-wall-v212.md).

## v0.213 — Smooth carved green lobes on the two twisted final-chamber pillars

Supplied PS1 C1626 and C1627 show broad spiraling green lobes with a dark narrow groove and a horizontal seam on the carved column. The previous native two twisted pillars already had spiral geometry but used repetitive bright brick textures. This reconstruction retains every ring, vertex, side quad, decorative edge, pillar position and collision proxy. A new independently authored 64x64 RGB555 atlas has curved, subtly irregular green relief, darker narrow edges, and a lower seam. The UVs now extend the material along the existing three height bands instead of repeating bricks on every face. The existing edge strip is tinted dark green. A more cyan candidate was rejected; the final green-biased palette is closer to the supplied frames.

Local color distance for four native views and two supplied pillar crops improved in all eight combinations (370→29, 348→33, 362→29, 340→33, 378→29, 356→33, 386→29, 364→33). This is a local color-balance audit, not a global fidelity score or exact recovered original texture. No source pixels are bundled. The exact height and original shape remain an approximation.

Per format, 240 controls, all bird/flyer records, 588 route/sweep/orbit/contact/ending records and 512 additional pink-object orbit packet records are identical, including observed VBlank pace. 434 native views per format, 119 changed (2,553,641 pixels), all within the actual visible pillar diagnostic marker; 310 of 320 ordinary images unchanged. All EXE/CUE images identical. VRAM readbacks of 4,096 new pillar words and 28,672 neighboring words on three real area loads per format were exact, hash 563ebb1e; retail load pace unchanged at 3 VBlanks. Independent clean EXE/BIN/CUE identical; 817 matching sectors and linked geometric gap 87,988 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1. Pillar collision boundaries remain under active study; this release does not claim that existing collision proxies are perfect.

See [evidence notes](moon-pillar-v213.md).

## v0.214 — Final chamber pillar clearance, short local stride, and directed-jump contact audit

The two twisted columns in the supplied PS1 C1626/C1627 chamber remain independently reconstructed. Native testing found a real defect in this reconstruction: the previous circular collision proxies (radii 80/65) could block the root but still allow Alice's feet, body and hair to pass inside the visible octagonal shafts. The revised conservative radii are 160/145. The second pillar and its proxy move together 30 local world units toward the back wall (z2490→2520), retaining its shape, material and established route to the final gold object. A local grounded stride cap near only that second pillar (±10 at radius <165, ±15 at <180, otherwise the existing ±20) eliminates the remaining measured moving-foot intrusion; it does not change movement speed, step count, airborne animation, pickups, or damage. These artist-guided estimates are not recovered original collision data. Earlier candidates r120/108 and r140/125 reduced the defect but still had foot contacts; a widened candidate without the gait cap had four moving poses with residual foot intrusion.

Independent diagnostics count actual transformed Alice vertex calls inside the cross-section of the existing twisted triangulated octagonal shaft at each vertex's height. With the same four kinds of input-only approach/jump/orbit tests (route coordinates adapted to the shifted second pillar), the old version sampled 307 of 308 captures directly and found interior calls in 287 poses (203,954 repeated vertex calls; 76,736 feet and 77,337 hair). One unsampled camera angle was retested four ticks away, with interior calls still present. The final version sampled 306 of 308 captures directly and found zero interior calls, including the directed jumps; two off-camera samples were checked at nearby stationary angles three and six ticks away with 3,732 transformed calls each and zero interior calls. Total direct final sample calls: 1,141,992. The wide conservative cylinder around the decorative edge recorded 5,082 nearby candidates; this is not evidence that these points were inside the shaft, and the diagnostic does not establish every triangle/edge intersection or global perfect collision. The four blocked positions were (1290,2240)→(1210,2240), (1370,2160)→(1370,2080), (1480,2490)→(1400,2520), and (1550,2420)→(1550,2370). All four jumps reach y=-155, land at y=-55 at the blocked position with HP4, and allow real retreat. Diagnostic root/heading/HP/wall records match their respective retail versions. No position injection.

Per format, all 240 controls, all bird/flyer records, 588 hazard states and 512 additional pink-object orbit packet records match after normalizing rendering packet sizes. The ordinary route includes all eight gold shapes, unchanged safe root (1630,2390) and the existing 4-to-0 terminal contact at (1630,2320) and black screen. One normal orbit costs one additional emulated VBlank (555→556 for 128 updates); close orbit564, sweep576 and approach112 remain unchanged. No packet drops. 434 primary views plus 308 actual contact views = 742 native views per format; all EXE/CUE identical. Of 434 primary views, 98 changed (1,532,605 pixels); 312 of 320 ordinary views remain identical, and all eight changed ordinary views are lunar-chamber views. Independent clean EXE/BIN/CUE identical; 817 matching sectors and linked geometric gap 87,700 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](finalpillar-v214.md).

## v0.215 — Deep red resting caps and source-matched fuchsia landing pulse

Supplied PS1 C725 shows a broad intense red-fuchsia cap after landing with a darker violet edge, while C730 shows a glossy rich red cap with a narrow purple edge. The earlier native pulse was predominantly blue-violet and the red material had a broad purple halo. The independently authored 64x64 RGB555 resting and pulse textures now have warmer broad red/fuchsia centers, asymmetric violet recesses and subtle mottled color. The first candidate was closer but too bright; the final slightly darker palette improves all seven matching local color comparisons. No source pixels are bundled. The mesh, UV mapping, support coordinates, pulse timer, collision, original controls, and other textures remain unchanged. The exact original texture, shading and transition timing are unresolved.

The matching local hue/RGB percentile distances from the supplied cap crops improve: C730 red approach 194→23, red portions in the three landing views 220→34, 215→32 and 199→41; C725 fuchsia pulse across all three landings 585→46. This is a local color-balance audit, not a global fidelity score or exact recovered original art. All 8,192 words in the two existing independent textures change; every other source asset and scene file is byte-identical.

Per format, 240 native controls and all bird/flyer records are identical. In addition, eight actual normal/close camera orbits (four real approach/landing anchors, 128 updates per orbit) produce 1,024 exactly matching state/packet records with identical measured VBlank pace and zero drops. All three red cap landings and third unique key are reached after the orbits. 416 native views per format (320 ordinary + 96 extra orbit views); 100 changed (630,324 pixels), entirely within the actual rendered cap texture marker. 314 of 320 ordinary views remain identical; all EXE/CUE views identical. Actual VRAM readbacks on three day scene loads per format: 8,192 new texture words and 20,480 neighboring cliff/skull/bird words exact, hash ab90f910, no mismatches. Retail stage-load pace unchanged (11 VBlanks plus 2 to the next completed frame). Independent clean EXE/BIN/CUE identical; 817 matching sectors and linked geometric gap 87,700 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1. Cap underside geometry remains a separate refinement task.

See [evidence notes](cliff-caps-v215.md).

## v0.216 — Shallow dark cap undersides and small tapered pale stems

Supplied PS1 C725/C730 show broad red/fuchsia caps with shallow dark purple/red undersides and a small pale cyan tapered support. The earlier native reconstruction had a conspicuous broad bright-cyan cone underneath each platform. The newly authored model preserves the exact upper cap rings, top texture coordinates, upper surface, collision footprint and landing elevations. The downward belly now ends only 38 local units below the cap instead of 125, is shaded in dark purple, and has a narrow three-faced cyan tapered stem below it (width 15/12 local units). The lower edge alternates restrained purple and red-violet shading. This is a reconstruction from the visible silhouette; exact hidden support geometry has not been recovered.

The first candidate used six stem triangles and increased the ordinary later bird approach from 240 to 243 emulated VBlanks. The three-sided final stem restores that original 240 VBlank/45 update approach, with unchanged full 240 checks and all bird/flyer records. Eight actual normal/close camera orbits at the four route anchors preserve all 1,024 normalized state records, three landings and third unique key. Render packet counts change; zero packet drops and peak 72,296 bytes. Orbit pacing changes by 0–6 VBlanks over 128 updates (maximum 769 versus 763, <0.8%); this is not claimed to be an exact performance match. All 416 native views per format are EXE/CUE identical; 98 changed (51,792 pixels) entirely within the actual old/new underside render marker union. 315 of 320 ordinary views are identical. Independent clean EXE/BIN/CUE identical; 817 matching sectors and linked geometric gap 87,284 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1. All textures, upper support planes, collision and gameplay code are unchanged.

See [evidence notes](cliff-stems-v216.md).

## v0.217 — Irregular ochre-moss and cool green soil patches beside the cap route

Supplied PS1 C725 shows a long irregular yellow-green bare patch on one side of the red/pink cap route, a smaller cool green patch on the other, and a dark leafy edge. The earlier native low cliff shoreline was uniformly green. Independently authored 64x32 warm and cool tiles now place the approximate patches on three existing shoreline floor cells, using the existing project's independently drawn grass as the surrounding base, irregular lobes, mottled color and dark serrated edges. A first candidate was too bright/cyan; the final warmer olive and cooler green palette better matches the reference. The exact original patch boundaries and map coordinates are unknown. No source pixels are bundled. All floor vertices, support, cap geometry, collisions and gameplay code remain unchanged; only the local texture selection and two 32-row texture uploads change.

Local RGB percentile comparisons with the warm and cool parts of C725 improve across three native approach/landing views: warm 717→33 in all three views; cool 492→57, 492→60 and 492→60. This is a matching local color-balance audit, not a global fidelity score or exact recovered texture. The patch material is independent RGB555 artwork.

Per format, all 240 controls and bird/flyer records are identical. Eight actual normal/close camera orbits (four real approach/landing anchors, 128 updates per orbit) preserve 1,024 exactly matching state/packet records, all three cap landings and third unique key. Six orbit VBlank counts are identical and two improve by one VBlank (668→667, 745→744); no drops. 416 native views per format (320 ordinary + 96 extra orbit views); 94 changed (253,014 pixels), entirely within the actual rendered local floor-cell marker. 315 of 320 ordinary views remain identical; EXE/CUE views identical. Actual VRAM readbacks on three day scene loads per format: 4,096 new texture words and 12,288 neighboring cap/cliff words exact, hash 10b8d49b, zero mismatches; retail load pace unchanged (11 VBlanks plus 2 to the next completed frame). Independent clean EXE/BIN/CUE identical; 822 matching sectors and linked geometric gap 78,816 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1. The source's more extensive leafy fringe is a separate visual refinement task.

See [evidence notes](cliff-ground-v217.md).

## v0.218 — Serrated leaf fringe and cool light on the lower high wall

Supplied PS1 C725 shows a dense serrated dark jade leafy rim bordering irregular soil patches and a cool blue high wall near water. C735 shows the upper meadow darker behind the cap route (the same lighting should not be applied throughout). Independently authored low decorative groups retain the existing distant shoreline rim and add narrow shaded pointed leaves near the existing soil edge. A localized Gouraud color field on the lower side of the high wall, fading from blue-green to neutral towards its edges and top, preserves the existing blue bark-like material. No source pixels are included; exact map positions and original lighting parameters are unknown. All floor, wall, cap and collision geometry, UV coordinates, jump/support code and other assets are unchanged.

Four local blue-wall color percentile comparisons improve (218→152, 136, 120, 144), not a whole-game fidelity score. The source C725 blue quartiles are 68/95/114 compared with the dark upper area C735 29/33/39. Earlier foliage-only variants produced a bird approach timing regression; the final combined candidate preserves all 240 controls and bird/flyer records exactly per format, including the 240-VBlank approach. Eight actual normal/close camera orbits preserve 1,024 normalized state/packet records, all three cap landings and third unique key. Render-only counters vary locally; orbit duration increases by 0–3 VBlanks (maximum under 0.4%), zero dropped packets. 416 native views per format: 103 changed, 932,197 pixels entirely inside the actual rendered foliage/wall marker, 313 of 320 ordinary views unchanged. EXE/CUE views identical. Clean rebuild EXE/BIN/CUE identical; 822 sectors and linked geometric gap 77,552 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1. Decorative leaves do not introduce new collision obstacles.

See [evidence notes](cliff-fringe-v218.md).

## v0.219 — The purple-capped daylight creature: lower crown and irregular blue accents

Supplied PS1 C590.5 and C591 depict a small purple-capped creature whose upright blue body and dark paddle-like appendages were studied in v0.183. Close views show a low purple crown with broken cool blue accents, rather than a uniformly bright faceted purple dome. An independently drawn 32x32 RGB555 cap material and a modestly lower crown improve the previously reconstructed early model. C732 after the cliff sequence supplies a held-out visual comparison with a very similar purple/blue form; exact identity, late scene placement, AI and shared rig are not established. No late spawn or new contact behavior is introduced. Existing body, limbs, green response, attack and collision logic, and the distant renderer are unchanged. No source pixels are bundled.

All nine local color comparisons improve, including held-out C732; for example C590.5 263→133 and 263→143, C591 376→118, C732 359→143. Blue accent share of actual cap pixels goes from zero to 13.2–16.7%, nearer the measured source samples of 18.3–23.4%. These are local selected color checks, not a global fidelity score or proof of common species.

Per format, all 240 controls and bird/flyer records are exact, including the 240-VBlank bird approach. 381 native views: 320 ordinary (nine changed, 1,176 pixels), 42 direct encounter (16 changed, 606 pixels), 19 actual camera orbit (18 changed, 6,953 pixels); all 8,735 changed pixels confined to the union of actual rendered old/new cap markers. 311 ordinary views unchanged; EXE/CUE views identical. Local direct/orbit records exact with render-only packet size normalized; zero dropped packets. Real GPU readback on three area loads per format: all 1,024 cap RGB555 words and 256 neighboring horizon CLUT words exact, hash 74e045d6. Retail load pace remains 11 VBlanks plus 2 to the next completed frame. Independent clean EXE/BIN/CUE identical; 823 sectors and linked geometric gap 75,024 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-creature-cap-v219.md).

## v0.220 — The daylight creature: flared blue bell and dark bent paddles

Supplied PS1 C590.5 and C591 show the earlier purple-capped creature with a narrow upper blue body, widened rounded lower bell, and dark bent appendages ending in broad angular paddles. The earlier native body used one straight-sided tapered wall and flat pointed fans. Independently estimated four body rings now provide the narrow upper shaft, rounded shoulder, widening bell and tapered lower rim; facial markings follow the new local surface. The four reconstructed dark paddles are now narrow at the joint with a bent intermediate section and broad angular terminal pads. Their old visual direction, sway and maximum extent are retained; the original rig and exact number of hidden appendages are unknown. More saturated blue and less exaggerated alternate dark facets follow the footage. The v0.219 cap material and shape, response effect, existing root, state/timing, attack and collision remain untouched. C732 after the cliff sequence supplies a held-out visual comparison only; no late enemy or new AI inferred.

All nine local color comparisons improve, including held-out C732; e.g. C590.5 182→89, C591 178→97, C732 285→114. Visible blue body maximum row spans increase in three real close view poses from 31→43, 42→56 and 36→48 native pixels. These selected local color/shape observations are not a global fidelity score or common-species claim. Earlier geometry-only and narrower bell candidates were retained privately; final candidate improves the silhouette and palette.

Per format, 240 controls and all bird/flyer records are exact, including the 240-VBlank bird approach and daylight benchmark 120 updates / 600 VBlanks. 400 native views (320 ordinary, 42 direct encounter, 19 ordinary orbit and 19 additional close orbit), 57 changed, 22,692 pixels confined to the union of actual rendered old/new body and paddle markers; 311 ordinary views unchanged. Direct and orbit state records exact with render-only packet size normalized, zero dropped packets; EXE/CUE views identical. No new texture upload or VRAM change. Independent clean EXE/BIN/CUE identical; 824 sectors. Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-creature-body-v220.md).

## v0.221 — Alice: red-orange hair in the early daylight route

Supplied PS1 C590.5 and C591 show Alice's red-orange rear hair in the bright first daylight scene. C730 supplies a held-out front/three-quarter color reference; its later area is not assumed to be the same light rig. The older independently drawn native hair atlas appeared too brown. Two independently recolored 64x64 RGB555 material levels preserve its existing strand pattern and original texture: warmer and half-strength. They use the existing hair VRAM location, with the original material restored beyond the estimated early region or before the first flying-creature invitation. The levels are a source-guided scene-light approximation, not restored original lighting. The actual original atlas remains bit-identical; damaged/other forms, face, clothing, gold ties, exact mesh, animation and collisions are unchanged. No source pixels included.

A first per-triangle tint candidate disturbed the existing bird timing, and a material candidate that restored the old texture during the mount changed the earlier flyer camera captures. Neither was delivered. The final candidate restores before the mount invitation; all 240 controls, all 74 flyer and six bird records per format are exact, including the 240-VBlank bird approach and daylight benchmark 120 updates / 600 VBlanks. Nine selected local color comparisons improve, e.g. C590.5 280→239, C591 287→228, held-out C730 134→66, 136→91 and 146→74. These are local color indicators, not a global fidelity score or exact light rig.

363 native views per format: 320 ordinary (51 changed, 84,959 pixels), 38 real close orbit/stride/jump (38 changed, 76,572 pixels) and five actual boundary/return poses (four changed, 4,285 pixels). All 165,816 changed pixels are within actual rendered hair texture marker support. 269 ordinary views unchanged, including all non-day views; the original-material boundary capture is identical. EXE/CUE views and all local state/packet records exact, zero drops. Actual native controller path crosses the warm, half, original, half and warm levels; all five GPU uploads each format preserve 4,096 material words and 12,288 neighboring face, blink and clothing words exactly. Level hashes original 4f78c373, half 2359fb48, warm 35a1002f. Independent clean EXE/BIN/CUE identical; 832 disc sectors and linked geometric gap 56,988 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](day-hair-v221.md).

## v0.222 — The late fire room: broader burnt-wood ring floor

Supplied PS1 C1230 and C1255 show broad irregular concentric burnt-wood grain filling much of the later chamber floor, rather than a small isolated circular pad. The earlier native material is retained, stretched over a wider irregular sixteen-edge outline within the existing local corridor bounds, with midpoint subdivision to reduce large affine texture distortion. The original ground, walls, support, contact triggers, first ring and all existing textures remain unchanged. No new texture upload or copied source pixels. The broader shape and matching local dimensions are independently estimated; the original floor map is not recovered.

Selected actual native ring visibility increases from 15,780→20,023, 13,525→19,595, 27,324→29,267 and 15,595→19,788 pixels (7–45% larger in those matched views). Source color percentile comparisons are mixed: selected C1255 distances improve, while selected C1230 distances worsen slightly or moderately. This is primarily a source-guided floor coverage and rendering-order refinement, not a global palette or fidelity score. The earlier broader candidate revealed a real rendering defect: orange floor pixels could cover visible purple growths and Alice's shoes. The final candidate submits only the later floor ring between existing terrain and foreground geometry, keeping the foreground surfaces visible. The old/new actual masks account for all changed pixels. No movement or physical collision change is claimed.

Per format, 240 native controller checks and all bird/flyer records are exact. 394 views: 320 ordinary (11 changed, 75,670 pixels) plus 74 actual fire route and orbit views (27 changed, 477,549 pixels); all 553,219 changed pixels confined to the union of actual rendered old/new late ring marker support, all non-fire ordinary views unchanged. EXE/CUE views identical. 768 actual normal/close orbit states exact with render-only packet bytes normalized; zero drops, peak 75,452 bytes. All three 100 updates / 600 VBlank benchmarks retained, late render-only maximum polygons 1,472→1,504. Physical state, 0/5 movement, gold contacts and return/portal sequence preserved. Independent clean EXE/BIN/CUE identical; 833 disc sectors, linked geometric gap 56,044 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1.

See [evidence notes](fire-late-ring-v222.md).

## v0.223 — Late fire room: visible violet wedge support and actor clearance

Supplied PS1 C1225 shows a broad angular violet platform. The previous native reconstruction allowed two grounded flank routes to pass through its drawn sides and failed to support jumps over the outer parts of the visible top. The native support now follows its estimated trapezoid instead of an inset rectangle, with rear upper edge moved from z3325 to the tested departure at z3310. A separate conservative below-top root clearance guard prevents the actor entering the sloping wedge; no invisible support is added outside the top. This is a local collision repair rather than recovered original geometry.

Actual controller tests at x−320 and −90 block grounded walk at z3000 (12 additional wall contacts each), preserve the stationary ground jump, and land a deliberate approach jump on the visible top, y−80/z3150. The farther controls x−430 and +50 walk to z3120 with zero new wall contacts, jump without false support and approach z3200/y0. Both flanks leave the platform legally. The central route is preserved with eight additional directional jump updates replacing eight stationary updates, landing at the previous central route anchor, departing at z3310 and continuing the documented 0/5 sequence. All 240 native route checks per format pass, with existing flyer and front-face phase records exact.

Separate instrumented builds reproduced all 84 actual route records per route, per format, and found zero strictly interior transformed vertices across 148 sampled poses (146 active, 500,196 repeated vertex calls; two retreat poses outside the diagnostic region). This is not exhaustive proof of all collisions. The earlier real EXE probes found 3,758 and 4,446 repeated interior calls at the two flanks. Native EXE/BIN/CUE rebuilt byte-identically, 833 disc sectors, 55,980-byte linked geometric gap (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PlayStation hardware.

See [evidence notes](fire-wedge-v223.md).

## v0.224 — Alice: source-guided green eyes and catchlights

Supplied PS1 video C729.8–730.2 and stills 10/11 show prominent emerald eyes with broad dark pupils, large bright round catchlights, angled upper lashes and pale outer corners. The previous native eyes had overlong narrow pupils and tiny highlights. Three actual native visual trials were evaluated, with the third retaining the larger pupils, deeper green iris, subtle pale sclera, angular lid and a muted warm lower lash. Eyes move slightly toward the nose. All texture imagery is independently authored rather than copied from the original footage. The existing head mesh, closed blink, forehead band, face outside the local mask, hair, damage tint, animation, movement and collisions are preserved. The historical eye material and timing are not recovered. Further expression and eyelid refinement remains planned.

Exactly 705 words of the existing 64×64 RGB555 face atlas change in rows 22–44; the other 3,391 words, full blink and bat material atlases remain exact. Both formats pass 240 controller route checks, 9 flyer records and front phase record, plus the 40-record short eight-angle controller route, stride and jump. 358 actual views per format: 320 full views (80 changed, 11,811 pixels) plus 38 short views (35 changed, 7,138 pixels). All 18,949 changed pixels lie within the union of separately rendered old/new actual eye-texel markers; all retail EXE/CUE views identical. Five real hair-material upload readbacks per format verify all 4,096 face words, 8,192 adjacent blink/clothing words and 4,096 hair words exact each time. Independent clean EXE/BIN/CUE byte identical; 833 disc sectors, linked gap 55,980 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PS1. The source similarity judgment is limited to the visible eye features, not a global metric.

See [evidence notes](alice-eyes-v224.md).

## v0.225 — Alice: partial eyelid pose in the daylight model

Supplied PS1 video C730.2 contains a clearly partially closed green eye, with a lowered dark upper lash and visible green crescent. Although the footage does not establish whether it represents a blink or a specific expression, it supports the intermediate pose. The previous native daylight actor switched directly from open to closed. A new independently authored 64×32 RGB555 strip at VRAM (896,32) supplies a softened intermediate lid, without replacing the open or closed atlases. It covers the two existing facial surface rows around the eyes, with unchanged geometry. Normal daylight Alice uses the intermediate at the start and end of the prior six-update closure, retaining fully closed frames and the 115-update cycle; this cycle is a native reconstruction choice, not a recovered original animation. Other scenes, riding, damage tint, movement, collision and existing closed/open materials are unchanged.

The strip contains 2,048 words, with 331 altered relative to corresponding open-face rows. All full open/closed and bat words exact. 240 controller checks per format, nine flyer records and front phase record exact. 112 real fixed-root poses at eight directions and fourteen consecutive updates: 21 changed images (6,387 pixels), all others exact. Display latency shifts the sampled image labels by one update; the changed samples are 110, 111 and 115, with rear view unchanged and middle closed samples exact. In the 320 ordinary views, only the previous blink capture changes (615 pixels), now showing the intermediate pose; 432 matched views per format, all 7,002 changed pixels inside separately rendered old/new actual eye marker union. Native EXE/CUE identical images, actual packet records exact; daylight benchmark unchanged at 120 updates / 600 VBlanks with no overflow. Actual readback of all 2,048 strip words on load and a later normal half-pose, both neighboring rectangles totalling 6,144 words exact during upload, 4,096 open and 4,096 closed words exact per readback, hash 3de4eae5. Independent clean EXE/BIN/CUE byte identical; 835 disc sectors, linked gap 50,776 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PlayStation hardware.

See [evidence notes](alice-lid-v225.md).

## v0.226 — Alice: narrower upright eye proportions

Supplied PS1 C729.8 and C730.0 show more upright, elongated eye silhouettes from three-quarter angles than the previous native interpretation. The existing independently authored eye drawing is narrowed horizontally by an artistic factor of 0.86 before rasterization, retaining the prominent rounded pupil, white catchlight, emerald iris and warm lower lash. The intermediate lid is correspondingly narrower. The source similarity judgment is limited to this visible feature; it is not an exact recovered eye atlas or a numerical global fidelity score. The full closed blink, surrounding face, hair, head mesh, animation timing, native controls and all collisions remain unchanged.

602 RGB555 words in the open face (rows22–44) and 460 words in the separate half-lid strip (rows23–44) change. All other words including closed blink and bat atlases are exact. 240 controller route checks, 9 flyer records and front phase record per format, 224 actual native fixed-root poses at sixteen directions (fourteen updates each) plus two PASS records, exact from v0.225. 544 actual views per format: 320 full views (81 changed, 10,551 pixels) and 224 phase views (143 changed, 32,449 pixels). All 43,000 changed pixels confined to the actual rendered old/new eye marker union, fully closed phase captures exact, and all retail EXE/CUE views identical. Actual VRAM readbacks at load and later partial pose verify all 2,048 strip words and full 4,096-word open/closed atlases exact; 6,144 adjacent words preserved, hash b2d3211d. Independent clean EXE/BIN/CUE byte identical; 835 disc sectors, linked gap 50,776 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical PlayStation hardware.

See [evidence notes](alice-eye-proportions-v226.md).

## v0.227 — Alice: sculpted brow, nasal bridge and cheek profile

Supplied PS1 C729.8–730.2, and stills 10/11, show a more pronounced rounded nose/muzzle profile around the large eyes than the previous flat native shape. Two native geometry trials were viewed; the first produced an overly pointed nose and was rejected. The chosen second trial modestly projects the upper central bridge, rounded nasal tip and adjacent cheek planes on the existing closed sixteen-sided shell. Specifically the central upper-eye ring advances 2 local units, its two neighbors 1, the central mid-eye nose ridge advances 4 relative to the old ridge, neighboring mid-eye points 3, and three lower cheek points advance 2. UV coordinate formulas, all textures, expression timing, headband, hair, body, gameplay and collision source are unchanged. This is a conservative independently estimated facial shell, not recovered mesh data.

All 240 controller route checks per format, 9 flyer records and front phase record, and 224 actual fixed-root poses at sixteen angles retained after normalizing render-only packet/polygon counts. Daylight benchmark remains 120 updates / 600 VBlanks, max polygons 1,377→1,379; 98 phase packet sizes change, range −160 to +64 bytes, zero drops. 544 views per format: 320 full views (77 changed, 10,227 pixels) and 224 phase views (154 changed, 38,513 pixels). All 48,740 altered pixels confined to the actual rendered old/new face UV marker union; EXE/CUE views identical.

The geometry affects the shared human actor, so clearance was independently rechecked. Four fire wedge routes per format retain all 84 actual route records each (render-only counts normalized to v0.223), exact retail and diagnostic records, 148 sampled poses (146 active), 500,196 repeated transformed vertex calls and zero strictly interior. Both lunar final pillars: 308 actual retail/diagnostic route records per format, identical physical roots after normalizing rendering-only counts; 306 direct active poses and 353 supplemental surrounding poses with no interior vertices. Two direct poses with no diagnostic calls were rechecked at nearby stationary angles (227 and 246) with 3,732 calls each and zero interior. This evidence is limited to tested paths, not a guarantee of all collision boundaries. Independent clean EXE/BIN/CUE byte identical; 835 disc sectors, linked gap 50,712 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical hardware.

See [evidence notes](alice-face-profile-v227.md).

## v0.228 — Alice: broad swept orange fringe and two tapered folds

Supplied PS1 still 10 shows a bright, broad orange-red central fringe with a warm highlight and darker lateral volumes. Still 11 and C729.8 show red/orange locks above the eye. The previous native face material had repetitive, almost evenly spaced vertical orange/red stripes. Three independently authored material trials were evaluated in native views: a darker first trial was rejected, a brighter second trial formed too smooth a single volume, and the final trial retains a wide warm central lock with two subtle tapered darker folds and blends gently into the original lower contour. Existing hair silhouette and head geometry remain unchanged; no pixels have been copied from source images.

Exactly 804 open-face and 802 closed-face RGB555 words change, confined to saturated hair in rows 8–21. Forehead band, eye rows, half-lid strip, other face and bat material words remain exact. All 240 native controller route checks per format, 9 flyer records and front phase record, and 224 actual fixed-root poses at sixteen directions (plus two PASS records) are exact. 544 views per format: 320 full views (199 changed, 18,033 pixels) and 224 phase views (199 changed, 58,175 pixels). All 76,208 altered pixels lie within the actual rendered old/new fringe-marker union; all EXE/CUE views identical. Actual VRAM readbacks at load and later partial pose verify all 2,048 half-lid words, 4,096 open and closed face words each and both 6,144 adjacent words preserved, unchanged half-lid hash b2d3211d. Collision, geometry and expression timing unchanged. Independent clean EXE/BIN/CUE byte identical; 835 disc sectors, linked gap 50,712 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical hardware.

See [evidence notes](alice-fringe-v228.md).

## v0.229 — Alice: connected tapered temple locks

Supplied PS1 still 11 and C729.8 show a thick red-orange temple lock descending beside the eye and cheek into the existing side hair. The native actor previously exposed detached red fragments on the face where separate narrow side triangles intersected the head. Two attempts to lengthen and move those panels outward were rejected because they still produced separated patches or detached contours. The chosen native interpretation integrates a tapered independently authored side-hair material into the existing closed head shell and removes all six intersecting side triangles. The eyes, full and intermediate blink, forehead band, face geometry, body, controls and collision source are retained. The source does not establish exact original hair geometry, and no footage pixels are copied.

622 RGB555 words change in each open and closed face atlas (rows 16–48, outer hair-side columns), and 450 words in the corresponding intermediate strip; no existing green/dark eye texels are edited. The native 240 route checks, 9 flyer records and front phase record per format, plus 224 actual fixed-root poses at sixteen directions (226 phase records), are exact after normalizing rendering-only packet/polygon counts. Phase packets fall by exactly 192 bytes in all 224 poses, no drops; daylight benchmark unchanged at 120 updates / 600 VBlanks, max polygons 1,379→1,373. 544 views per format: 320 full views (219 changed, 15,906 pixels) and 224 phase views (218 changed, 35,575 pixels), all 51,481 altered pixels within actual rendered old/new changed temple material and old side-primitive marker union; retail EXE/CUE views identical.

Collision tests repeated because the shared actor render geometry changed: four fire wedge routes per format retain all 84 actual route records each (normalized render counts against v0.227), retail/diagnostic exact; 148 sampled poses (146 active), 497,568 repeated transformed vertex calls with zero strict interior. Both lunar final pillars retain 308 actual retail and diagnostic route records, normalized state exact against v0.227; 306 direct active poses/1,136,484 calls and 353 supplemental surrounding poses (328 active)/1,218,192 calls with zero interior. Two direct poses with no vertex calls were rechecked at nearby stationary angles 227 and 246 with 3,714 calls each, zero inside. These tests are local, not exhaustive. Actual strip, neighboring and full face VRAM readbacks exact, hash 2aba7ca2. Independent clean EXE/BIN/CUE byte identical; 835 disc sectors, linked gap 51,256 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical hardware.

See [evidence notes](alice-side-locks-v229.md).

## v0.230 — Alice: temple volume and angular swept ponytail ends

Supplied PS1 still 11 and C729.8 show thick temple hair and an angular red-orange distal ponytail lobe extending backward/outward. After the integrated temple lock correction, two native shape trials were compared. The final interpretation modestly expands the existing closed head shell at the temple arc (local outward offsets 2, 5, 4 and 2 along four rings, with smaller adjacent offsets) and sweeps the distal tail centerline backward/outward, narrowing its tip. The root and gold binding, number of triangles, eye and blink art, all textures, existing animation, controls and collision source remain unchanged. The geometry is independently estimated from the surviving visuals, not recovered source mesh or exact motion.

240 native controller route checks per format, 9 flyer records and front phase record, and 224 actual fixed-root poses at sixteen directions (226 phase records) remain exact after normalizing render-only packet/polygon counts. Phase packet counts change at 168 poses, −160 to +128 bytes, zero drops; daylight benchmark unchanged. 544 matched views per format: 320 full views (201 changed, 146,273 pixels) and 224 phase views (all changed, 315,222 pixels); all 461,495 altered pixels within actual rendered old/new head and hair marker union; EXE/CUE views identical.

The geometry extends behind the actor, so clearance was independently rechecked. Four fire wedge routes per format retain all 84 actual route records each (normalized render counts against v0.229); direct/diagnostic states exact, 148 sampled poses (146 active), 497,568 repeated transformed vertex calls with zero strictly interior. Both lunar final pillars retain 308 actual retail and diagnostic route records, normalized state exact against v0.229; 306 direct active poses/1,136,484 calls and 353 supplemental surrounding poses (328 active)/1,218,192 calls with zero interior. Two direct poses with no vertex calls rechecked at nearby stationary angles 227 and 246 with 3,714 calls each, zero inside. These tests are local, not exhaustive. Independent clean EXE/BIN/CUE byte identical; 835 disc sectors, linked gap 50,904 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical hardware.

See [evidence notes](alice-hair-shell-v230.md).

## v0.231 — Alice: small pale front shoe accent, preserving the original reconstructed mesh

Supplied PS1 stills 10 and 11 show a small pale tapered detail on the front of the deep-blue shoe, below the cyan cuff. Four geometry-based stripe trials were rejected for thickness, width, fragmentation or raster artifacts. The final texture-only interpretation uses a dedicated 32×32 tile in human-scene VRAM (704,136): 968 exact duplicate reconstruction cloth words, 56 independent accent words. Original two front triangles, all contact vertices, boot silhouettes, eye and blink art, cloth atlas, animations, controls and collision source are retained. The shoe ornament is an approximation from the surviving visuals, not recovered source art.

240 native controller checks, nine flyer records, front phase record and 224 actual fixed-root poses at sixteen directions (226 phase records), all state and packet/polygon counts exactly unchanged. 544 matched views per format: 75 full and 168 phase views changed (243 total, 3,004 pixels), all within actual texture marker support. The neutral UV remap is pixel-identical to v0.230 in all 544 views. EXE/CUE views identical; no new geometry, packet count, or drops. Each format independently retained all 336 fire wedge and 308 lunar final pillar actual native route records byte identical. GPU readback of all 1,024 shoe words twice, 128 adjacent boundary words, 4,096 existing cloth and open face words, zero mismatches; hash f2a91c89. Independent clean EXE/BIN/CUE byte identical; 837 disc sectors, linked gap 48,008 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical hardware.

See [evidence notes](alice-boot-accent-v231.md).

## v0.232 — Alice: fuller angular pale sleeves

Supplied PS1 stills 10 and 11 show a broad pale puff sleeve with an angular taper. The existing closed 8-sided sleeve shell is slightly widened (radii 9/13/11 to 10/16/12) and the lower ring extends 3 units; shoulder and elbow joints remain unchanged. No new triangles, cloth/boot/eye art, animation, or collision source changes. The result is an independently authored interpretation, not a recovered mesh.

240 native controller checks per format, 9 flyer records and front phase record, and 224 actual fixed-root poses at sixteen directions (226 phase records) remain exact after normalizing render-only packet/polygon counts. Phase packet counts change at all 224 poses from −320 to +96 bytes, zero drops. 544 matched views per format: 320 full views (199 changed, 18,120 pixels) and 224 phase views (all changed, 28,126 pixels); all 46,246 altered pixels within actual rendered old/new sleeve marker union; EXE/CUE views identical.

Four fire wedge routes per format retain all 84 actual route records each (normalized render counts against v0.231); retail/diagnostic states exact, 148 sampled poses (146 active), 497,568 repeated transformed vertex calls with zero strictly interior. Both lunar final pillars retain 308 actual retail and diagnostic route records, normalized state exact against v0.231; 306 direct active poses and 353 supplemental surrounding poses with zero interior. Two direct poses with no vertex calls rechecked at nearby stationary angles 227 and 246 with 3,714 calls each, zero inside. These tests are local, not exhaustive. Independent clean EXE/BIN/CUE byte identical; 837 disc sectors, linked gap 48,008 bytes (not runtime RAM). Tested PCSX-ReARMed HLE, not physical hardware.

See [evidence notes](alice-sleeve-v232.md).

## v0.233 — Stability and repeated area-load verification

A stability-focused validation milestone requested by the project owner. Source and native game binaries are byte-identical to v0.232; no gameplay, art, timing, memory layout, or audio changes. New deterministic real-controller endurance harness enters each of the seven documented partial areas twice per seed, traversing the actual title/selector flow, playing three fixed-seed sequences of direction, action and camera input bursts, and returning/re-entering areas using the real menu. Valid Continue transitions are exited normally, not treated as crashes. Each update checks progress, trace integrity, bounded coordinates, GPU overflow/packet-drop flags, video callbacks and watchdog timeout. Initial harness incorrectly treated the genuine Continue screen as a failure; the test was corrected to exercise its normal exit, not weaken GPU or watchdog assertions.

Each format independently completed 42 area entries, 56,595 actual game updates, 184,134 emulated VBlanks, peak packet storage 70,712/114,688 bytes and maximum 2,080 polygons, zero packet drops, overflow or watchdog timeout. Normal Continue was exercised 3 times per format. All seed traces are identical across EXE/BIN-CUE. 240 controller-route checks per format were already performed on the identical v0.232 binary; clean independent rebuild remains exact, 837 sectors, linked gap 48,008 bytes (not runtime RAM). This test samples reachable flows; it cannot establish that every input sequence or physical PS1 hardware will be crash-free. Tested PCSX-ReARMed HLE only.

See [evidence notes](stability-endurance-v233.md).

## v0.234 — Lunar corridor: world-oriented directional head lighting

Source C1504–1548 documents bright warm/green pools and deep shadows, while supplied stills 10/11 show directional character illumination. The new independently authored interpretation samples the existing continuous local floor light field at ±120 world units, transforms its bounded luminance gradient into actor-local orientation, and modulates only the existing head shell face/hair/forehead band facet shading. Light follows the location and heading, not camera yaw. This is a local approximation, not the original lighting code; all model geometry, textures, eye art, gameplay, collision and lighting field source stay unchanged. Damage flash overrides remain intact. No additional GPU primitives or packets.

240 controller route checks per format with 250 records exactly unchanged; 56 targeted corridor views and 320 full views per format, 78 changed (56 targeted and 22 full), 140,765 changed pixels confined to the actual neutral-versus-dark OR neutral-versus-bright head marker. Neutral renders match v0.232 exactly, EXE/CUE views identical. 768 actual orbit packet records and three 600-VBlank benchmarks (120/150/150 updates) exactly unchanged; all drops zero. New endurance gate per format: 18,836 actual updates, 14 area entries incl re-entry, state/peak exact against v0.233 seed, 60,999 VBlanks (+2), no GPU errors/timeout. Independent clean EXE/BIN/CUE byte identical. Physical hardware not tested.

See [evidence notes](moon-head-light-v234.md).

## v0.235 — Lunar corridor: world-oriented directional clothing and forearm light

Source C1504–1548 and supplied stills 10/11 show the actor affected by warm pools and darker recessed light. Extend the existing world-oriented head-light gradient to the original reconstructed broad sleeves, overall bib, legs and forearms with cached six/eight-sided facet shade offsets. No extra GPU primitives, geometry, animation, textures, eye art, gameplay, collision, or light field source changes. The first rendering trial was rejected because an unbounded forearm color gain wrapped a pale glove channel to bright blue/cyan. The final candidate clamps forearm gain to 80–238 before the glove +18; all 159 allowed gains provably keep RGB components <=255. The actual damage flash override is retained and sampled red areas are identical to the previous build.

240 controller route checks per format with all 250 records exactly unchanged; 56 targeted corridor views and 320 full views per format, 78 changed (56 targeted and 22 full), 72,240 changed pixels confined to the actual neutral-versus-dark OR neutral-versus-bright body marker. Neutral renders match v0.234 exactly; EXE/CUE views identical. 768 actual orbit packet records and three 600-VBlank benchmarks (120/150/150 updates) exactly unchanged; all drops zero. Endurance gate per format: 18,836 actual updates, 14 area entries incl re-entry, state/peak exact against v0.233 seed, 61,010 VBlanks (+11 from v0.234), no GPU errors/timeout. Independent clean EXE/BIN/CUE byte identical, 837 sectors, linked gap 46,412 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](moon-body-light-v235.md).

## v0.236 — Alice: narrower upright emerald eyes and pale rim refinement

Supplied PS1 stills 10/11 and C729.8–730.2 show tall emerald eyes, a narrow upright silhouette, pale scleral edge and bright reflections. The first independent reconstruction trial was rejected because the edge fill appeared too dark. The final interpretation resamples the previously authored local eye artwork at 0.88 horizontal and 1.10 vertical scale, preserves the dark lash contour, blends vacated eye edge texels with adjacent skin colors, adds a modest brighter pale side rim and green iris highlights. 356 open and 187 intermediate RGB555 words change in rows 22–43 and 23–43 respectively; all closed-eye, hair, cloth, body geometry, collision and animation source unchanged. No original texture or pixel directly recovered.

240 controller route checks per format with all 250 records exactly unchanged; 224 actual fixed-root poses at 16 directions, 226 phase records exact. 544 full/phase views per format, 206 changed (78 full and 128 phase), 26,002 changed pixels exclusively within the actual rendered eye marker union. Closed phases 112–114 remain pixel-identical; EXE/CUE views identical. Actual VRAM readbacks twice: all 2,048 strip words, 6,144 neighboring words and 4,096 open and closed words exact; hash dc6c5b41. Endurance gate per format: 18,836 actual updates, 14 area entries incl re-entry, state and peak exact against v0.233 seed, 61,010 VBlanks identical to v0.235, no GPU errors/timeout. Independent clean EXE/BIN/CUE byte identical, 837 sectors, linked gap 46,412 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](alice-eye-silhouette-v236.md).

## v0.237 — Lunar corridor: larger irregular upper-wall masonry

C1504–1548 documents large rounded uneven stone blocks with sculpted shoulders and mottled material, unlike the former small regular brick grid. Four native texture interpretations were compared. The first three were rejected or revised for overdark mortar, overly vertical narrow stones, or excessive brightness. The final independently generated 64×64 upper wall tile uses three uneven courses with mixed broad blocks, asymmetrical shoulders, soft bevel and mineral variation, then remaps its luminance envelope towards the established material and quantizes to the existing 71-word palette. 3,913 wall tile RGB555 words change; the adjacent 4,096 carved trim words, palette, remaining textures, light field, geometry, controls and collision source are exact. No original video pixels extracted. Source local palette comparisons remain mixed (crop/pose correspondence is approximate); the broader visible stones are a geometry/material interpretation, not a global accuracy score.

240 native route checks per format; 320 full views (24 changed,467,558 pixels), 56 targeted corridor views (all changed,1,323,919 pixels) and 9 area-load views (1 changed,27,646 pixels). All 1,819,123 altered pixels exclusively within actual rendered wall marker support; EXE/CUE views and native records identical. 768 actual orbit packet records and 3 benchmarks exact. Actual GPU readback of all 8,192 stone/trim and 16,384 neighboring words on each of 3 actual loads, zero mismatches; hash d4022b22. Endurance gate per format: 18,836 actual updates, 14 area entries incl re-entry, 61,010 VBlanks identical to v0.236, state/peak exact and no GPU errors/timeout. Independent clean EXE/BIN/CUE byte identical; 837 sectors, linked gap46,412 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](moon-wall-stone-v237.md).

## v0.238 — Lunar corridor: broader default camera framing

C1504–1548 shows a smaller actor against the corridor walls and floor in several shots. The final interpretation adjusts the normal-field lens from 210 to 174 in the entry and 145 in zones 1–4, with a modest downward pitch on unblocked default views to reveal more ground, plus a bounded adjustment to already wall-constrained framing. Camera eye position, yaw, horizontal collision ray, original close-up mode, eclipse and final zone5 are retained. The source shot camera/actor positions are not known precisely, so this is an evidence-guided approximation, not a reconstruction of the original camera script.

All 768 sampled actual camera positions/rays per format byte identical to v0.237; independent slab intersection check found zero crossings of rendered walls or the 31-unit safety envelope. 56 targeted corridor views (26 changed, all normal framing), 320 full views (20 changed, lunar only), and 9 load snapshots (1 changed, corridor only); all 24 close-up orbit views exact and EXE/CUE identical. All 240 route checks and 250 full state records exact, orbit physical state and three 600-VBlank benchmark update counts 120/150/150 exact; wider lens raises peak orbit packet storage from 50,860 to 51,624 bytes, zero drops. Endurance gate: 18,836 actual updates/14 area entries each format, physical state and peak exact against v0.233 seed, 61,051 VBlanks (+41 from v0.237), no GPU errors or watchdog timeout. Clean EXE/BIN/CUE exact, 837 sectors, linked gap 46,204 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](moon-camera-framing-v238.md).

## v0.239 — Lunar corridor: recessed shadow and relief pools

Source C1508/1518 shows dark recessed green turns, C1544 a dim side passage and C1540 a focused green relief pool. Revised 191 floor and 187 wall light nodes in bounded regions; preserve golden room and the cooler right-side reflection. Three visual trials compared; six of seven local approximate RGB quartile distances improved (one worsened slightly), not a whole-game fidelity measure. Exact original light coordinates unknown.

All 385 native views per format: 63 changed, 847,764 changed pixels, every pixel within independent bright/dark diagnostic node marker coverage. All non-lunar full views exact. 768 orbit packets and physical route states/three benchmarks unchanged; zero drops, 250 full records exact. Endurance 18,836 actual updates/14 area entries each format, 61,049 VBlanks, physical state exact, no GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 837 sectors, linked gap 46,204 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](moon-shadow-pools-v239.md).

## v0.240 — Escort follower: prevent visible wall penetration

Native gameplay revealed the pale winged follower could follow Alice through the solid blue corridor walls. Right-side player x=240 gave follower center x=315 with wing extent 91, beyond the wall at x=260. Keep center within ±162 in z4240–5150, including entry clearance; move inward at a bounded six units per update rather than teleporting. This is collision repair for the reconstructed scene, not recovered original quest AI.

1,189 actual sampled states per format over three interior edge approaches/orbits and a real edge entry, jump, settle and retreat. Conservative mesh envelope wall crossings 496→0, max extent 406→253; player root, heading, HP and frame exact. 24 matched orbit captures, all 16 side views changed, eight centered exact, EXE/CUE identical. All 250 native route records and 320 whole-route captures exact. Endurance traces identical to v0.239, 18,836 updates/14 accesses per format, 61,049 VBlanks, no GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 837 sectors, linked gap 46,076 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-follower-wall-v240.md).

## v0.241 — Escort corridor: continuous wall-safe camera

Actual native testing revealed that camera rays crossed the reconstructed blue corridor walls and sometimes obscured Alice. Source C1400/1405 shows high, compact framing. Four independent camera trials: initial radial shortening caused unacceptable sudden 524.6-unit eye movement per update; final solution projects the requested orbit into the safe inner corridor and eases the lens, pitch and eye height based on the shortening. Retains input yaw, Alice and follower positions, geometry and normal path; original camera script unknown.

1,982 real sampled states per format (normal and closeup orbits, edge entry and retreat). Independent torso-to-eye sloped wall panel crossings 309→0; conservative horizontal wall footprint crossings 420→0; 12-unit expanded envelope crossings 440→0. Max consecutive eye movement during normal orbit 33.14→33.54 and closeup 16.28→20.00 units; 48 matched views, 29 edges changed. All 250 native route records and 320 whole-route captures exact. Endurance traces identical to v0.240, 18,836 updates/14 accesses per format, 61,049 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 43,944 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-camera-clearance-v241.md).

## v0.242 — Escort corridor: worn blue stone material

C1400/1405 show dark rounded uneven slate with localized blue/green reflections. Replaced the regular blue stone block raster with a chipped asymmetric border, mottled diffuse centers and a restrained highlight; preserved the floor tile exactly. First brighter trial rejected for palette mismatch; final darker trial improved four of five approximate source-shot/native local RGB quartile comparisons (42→62, 143→73, 229→220, 69→24, 222→133), not a whole-game fidelity measure.

1,881 wall RGB555 words changed; 2,048 floor words exact. 344 matched views per format, 39 changed and 646,851 changed pixels, all inside the two independent actual marker footprints. All 793 camera states and 250 full control/bird records exact. Actual native GPU readback of 4,096 stone words plus 18,432 neighboring atlas words per format returned zero mismatches; hash 3f33bd9c. Endurance traces IDENTICAL to v0.241, 18,836 updates/14 accesses per format, 61,049 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 43,528 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-wall-material-v242.md).

## v0.243 — Escort corridor: irregular blue slate floor

C1400/1405 show dark rounded uneven blue slate floor. Authored asymmetric rounded seams, mottled cool-blue highlights and subdued worn pockets; preserves individual cell topology, collision and complete wall tile. Five of five approximate local crop quartile distance comparisons improved (332→283, 455.8→337.3, 131→99, 356.9→307.9, 445→355); not a whole-game fidelity metric or exact source-shot camera match.

1,722 floor RGB555 words changed; 2,048 wall words exact. 344 matched views per format, 39 changed and 314,546 changed pixels, all inside the two independent actual marker footprints. All 793 camera states and 250 full control/bird records exact. Actual native GPU readback of 4,096 stone words plus 18,432 neighboring atlas words per format returned zero mismatches; hash 09ea6423. Endurance traces IDENTICAL to v0.242, 18,836 updates/14 accesses per format, 61,049 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 43,672 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-floor-material-v243.md).

## v0.244 — Escort corridor: prevent Alice body-wall penetration

Actual native edge pressure, jumping and attacks revealed that Alice's center could reach x±260, with parts of her reconstructed body extending through the solid blue side panels. Actual transformed body vertices (bat excluded) have measured horizontal radius 104.28 units. Introduce a 112-unit conservative body clearance against x±260 over z4228–5162, including both ends. Player center can still traverse the corridor and move normally outside it; preserve floor geometry/height, follower logic and controls. This is a repair to the independently reconstructed collision, not original code.

1,650 baseline and 1,663 candidate real native body frames per format, covering both edge presses, jump, entry, retreat, and attacks. Actual sloped-wall intersection frames 1,013→0; maximum depth 95→0. Duplicate submitted triangle-vertex calls 809,748→0 (not distinct incidents). Diagnostic and retail physical traces exact for both formats; 24 candidate retail/diagnostic captures byte-identical. All 250 native full route records and 320 whole-route captures unchanged. Endurance traces IDENTICAL to v0.243, 18,836 updates/14 accesses per format, 61,049 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 43,400 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-player-wall-v244.md).

## v0.245 — Escort corridor: visual Bat contact with wall

Native testing after body clearance repair showed the shoulder-carried Bat did not cross walls while idle/running, but some attack poses extended visibly through the blue corridor. The fourth trial projects actual ring/lug vertices at the existing forest 5/4 scale and limits visual pitch only when its bounds would cross the panel, preserving grip, model, input, attack timers and hit logic. This is a local visual contact repair, not recovered original animation or collision.

1,397 real sampled states per format (963 ordinary poses exact; 434 attacking/jumping states, 44 visual pose changes including 40 actual wall-crossing frames corrected to zero). Maximum penetration 45→0. All 434 native combat states exact, 8 of 24 combat screenshots changed, all 24 ordinary screenshots exact. Early slower trial rejected; cached trig and pre-expanded ring coordinates reproduce exact geometry at the original 171 updates in 1,200 VBlanks, peak 68,404 bytes, 2,233 polygons, zero drops. All 250 native full route records and 320 whole-route captures exact. Endurance traces IDENTICAL to v0.244, 18,836 updates/14 accesses per format, 61,049 VBlanks. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 42,360 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-bat-contact-v245.md).

## v0.246 — Winged follower: three visible fringed fans and source-local indigo

Repeated supplied PS1 C1336.5–1338.5 and C1349.5–1350.5 shots show three broad blue-purple fringed fans around an upright purple cup. The older fourth fan was explicitly inferred; this interpretation removes it, authors a larger scalloped triad and three narrow teal sepals. Independent source-local indigo rather than near-white. Four orbit palette quartile distances against three approximate source crops improved 908→83, 908→123, 908→115, 859→66; not a whole-game fidelity measure. Exact unseen topology unknown.

378 matched views per format: 81 changed, 77,342 changed pixels entirely within independent magenta marker footprints. All 25 follower route/benchmark records normalized only polygon counts, 963 native camera/player/follower states and 250 full control/bird records exact. Actual geometry axis extent 93, radius 94.05; max 162+93=255<260, preserving the existing corridor clearance. 600-VBlank actor benchmark 120 updates exact, max polygons 1871→1865, zero overflow. Endurance traces IDENTICAL to v0.245, 18,836 updates/14 accesses per format, 61,049 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 42,216 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-fan-model-v246.md).

## v0.247 — Escort dialogue: independently authored storybook lettering

C1341–1345 source has narrow, irregular blue-white storybook letters filling nearly the width of the screen. The previous generic serif differed noticeably. Reuse an independently authored stroke alphabet and add a capital P, retain the three transcribed lines unchanged, and adjust caption band position, width, row height and aspect ratio to the observed arrangement. Original reveal timing, controls and interaction preserved; no source pixels used.

8,192 decoded scene atlas words exact; 6,663 of 12,288 caption RGB555 words changed. 354 matched views per format, 8 changed and 109,232 changed pixels confined to the caption band; all non-dialogue scenes pixel-exact. All 25 follower route/benchmark records and 250 full control/bird records exact. Actual native GPU caption 12,288 words and 12,288 adjacent texture words read back with zero mismatches; hash 7ca84743. Endurance traces IDENTICAL to v0.246, 18,836 updates/14 accesses per format, 61,049 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 42,040 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-caption-v247.md).

## v0.248 — Blue pillar: broad curved fluted stone and worn collars

C1329/1333 show broad curved blue flutes, worn stone highlights and double collars. Rewrite the prior narrow striped raster as approximately one broad rounded flute per face, with more irregular blue-toned stone and weathered raised rings. Initial dimmer trial rejected; final trial improved three of four approximate source/native local palette quartile distances (92→47, 146→100, 41→96, 103→80); not a whole-game fidelity measure. Keep geometric silhouette, collision, light and route intact.

1,980 of 2,048 pillar RGB555 words changed. 354 matched views per format, 64 changed and 940,698 changed pixels entirely inside two actual independent marker footprints. All 25 follower route/benchmark records and 250 full control/bird records exact. Actual native GPU 2,048 pillar words and 18,432 adjacent atlas words read back with zero mismatches; hash ce11ad96. Endurance traces IDENTICAL to v0.247, 18,836 updates/14 accesses per format, 61,049 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 42,248 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-pillar-material-v248.md).

## v0.249 — Early escort forest: localized dark moss and green pool

C1314–1325 show a dark, almost-black forest floor below the bright turquoise root; C1329–1338 show a localized brighter green pool on the raised mossy ledge. Apply local shade only to the initial grass and ledge floor cells, preserving blue carved stone, later regions, all texture words and geometry. First darker trial was too quantized; final trial retains 8/16 green variation in the early scene. Four approximate local green palette quartile distances improve (134→16, 148→10, 142→12, 162→38); not a whole-game fidelity measure.

354 matched views per format, 46 changed and 749,497 changed pixels entirely inside two actual independent floor-light marker footprints. All 25 follower route/benchmark states exact except local visible polygon counts, and all 250 full control/bird records exact. Actor benchmark sustained 120 updates/600 VBlanks, max 1865 polygons exact. Endurance 18,836 updates/14 accesses per format, physical states and global peak exact; local area 13 peak polygon count 676→669; 61,059 requested VBlanks (+10, about 0.17 seconds); zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 41,976 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-early-light-v249.md).

## v0.250 — Turquoise root: organic wavy bark material

C1314 and C1325 show a broad turquoise organic root with mottled curved grain. Replace the conspicuous rectangular checker raster by continuously warped broad grain and subtle deterministic roughness. The second trial has greener turquoise and fine detail; two of three approximate local palette quartile distances improve (76→84, 138→120, 80→55), not a whole-game fidelity measure. Keep moss cap and geometry unchanged.

3,198 of 6,144 root RGB555 words changed; 2,048 moss cap words exact. 354 matched views per format, 6 changed and 52,043 changed pixels entirely inside two actual independent marker footprints. All 25 follower route/benchmark records and 250 full control/bird records exact. Actual native GPU 6,144 root words and 14,336 adjacent atlas words read back with zero mismatches; hash e5e9a148. Endurance traces IDENTICAL to v0.249, 18,836 updates/14 accesses per format, 61,059 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 840 sectors, linked gap 41,448 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-root-bark-v250.md).

## v0.251 — Turquoise root: asymmetric silhouette and body clearance

C1313.5–1314.5 source frames show a narrow taper on the left and much heavier curved mass on the right, instead of the earlier symmetric arch. Rebuilt the seven-ring shape and corrected the visible collision problem using a conservative clearance map from triangulated geometry and the measured native Alice body envelope. Normal center traversal remains intact; near the low side branches, walking and jumping now respect overhead clearance. This is independently estimated geometry, not recovered collision data.

Actual body diagnostic: 286/675 affected sampled poses in v0.250, now zero; 804 further varied grid states with zero tested penetration, EXE and CUE. 354 matched frames per format, six changed (113,990 pixels), isolated to actual root markers; 25 normalized actor and 250 full control/bird states unchanged. Actual 18,836 updates/14 accesses per format, 61,118 VBlanks (+59); no GPU errors or watchdog timeout. Only two random area-13 exit poses change as intended. Clean EXE/BIN/CUE identical, 842 sectors, linked gap 36,792 bytes, not runtime free RAM. Physical hardware not tested.

See [evidence notes](escort-root-clearance-v251.md).

## v0.252 — Turquoise root: tapered foliage cap and verified clearance

C1314 and C1314.5 show a vivid irregular green foliage fringe along the turquoise root, not a regular checkerboard. Replaced the moss and leaf portion of the atlas by independently authored tapered foliage clusters with coherent shading; the first darker trial was rejected because it moved the local palette farther from the source. Final local green-cap quartile RGB L1 distances improve 40/52/81 to 24/36/40 and 28/38/62 to 12/22/21 respectively. This is a local approximate color measure, not a game-wide fidelity score.

2,541 of 6,144 root RGB555 words changed; 2,048 bark tile words exact and geometry/collision code unchanged. 354 matched views per format, 6 changed with 14,125 pixels isolated to actual independent marker footprints. All 25 follower route/benchmark records, 250 full control/bird records and 675 retail root collision states per format exact. Actual native GPU 6,144 root words and 14,336 adjacent atlas words read back with zero mismatches; hash 8aa7bb39. Endurance traces IDENTICAL to v0.251, 18,836 updates/14 accesses per format, 61,118 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 842 sectors, linked gap 36,872 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-root-moss-v252.md).

## v0.253 — Dark indigo approach stone and walkable body clearance

C1312–1317 shows a low elongated indigo stone beside Alice on the left approach to the turquoise root. Recreated the visible form with an independently estimated eight-point base and top ring, mottled native RGB555 texture, and conservative walkable support from the actual triangulated surface and measured body envelope. Flat-color visual trial rejected; local RGB quartile L1 distances improve 20/34/62 to 6/2/5 and 19/33/62 to 7/3/5. Not recovered geometry or exact original collision; edge support intentionally conservative. Actual controller approaches and jumps along five lanes allow landing on three tested portions of the stone. No invented collectible or quest behavior.

Actual strict interior body probe: 241 of 1,310 sampled poses intersected stone in the unprotected visual trial; zero in the final, with zero root intersections, both formats. Retail/diagnostic root states identical. 354 matched views per format: six stone-only changes totaling 8,536 pixels entirely inside actual independently marked raster. Three full-route riddle captures differ by one elapsed VBlank (506→505, 760→761, 950→951); independent same-tick cinematic test confirms 409 images and 455 actual update records exact, same duration and input lock. Other views exact, normalized 25 follower route and 250 full control/bird records exact. Actual GPU 2,048 new RGB555 words and 24,576 adjacent words exact, hash b33f68de. Endurance 18,836 updates/14 accesses per format, 61,127 VBlanks (+9), local area 13 path difference, no GPU errors or watchdog timeout; other areas exact. Clean EXE/BIN/CUE identical, 845 sectors, linked gap 29,752 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-left-stone-v253.md).

## v0.254 — Lossless day texture atlas and memory headroom

Eight day-world native RGB555 rasters converted into lossless 8-bit dictionaries. All 53,248 original words are exactly reproduced: 106,496 decoded bytes represented by 54,412 bytes, a data saving of 52,084 bytes. CPU-derived material lookups use exact dictionary entries; no source texture, palette, geometry, controls or collision design change. No new retail scratch buffer. Linked upper allocation shrinks by 51,248 bytes, geometric gap 29,752 to 81,000 bytes (not runtime free RAM), enabling future faithful assets within the retail 2 MiB limit.

Actual native cold and re-entry GPU readback per format: 106,496 converted words, 204,800 postload words including surrounding and CPU-derived materials, all zero mismatches; seven actual derived material hashes exact. 240 controller route checks and 250 full control/bird records exact per format; 1,310 stone collision states exact. 317/320 full route screenshots exact; the three riddle samples differ by exactly one elapsed VBlank. Real retail riddle test: 455 updates and input lock unchanged, duration 1,020 to 1,021 VBlanks; 148 common elapsed-tick screenshots exact. An independently instrumented diagnostic feeds the actual baseline elapsed tick sequence to both builds and confirms 409 same-phase images and 455 update records exact per format. This diagnostic is not retail timing, and the 1-VBlank variance is explicitly retained in the record. Endurance 18,836 updates/14 accesses per format, 61,130 VBlanks (+3), all state and peak records exact, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical, 820 sectors. Physical hardware not tested.

See [evidence notes](day-atlas-lossless-v254.md).

## v0.255 — Curved indigo columns and conservative body clearance

C1328–1332 shows curved indigo pillars with alternating bulb and rim forms. Rebuilt three early column instances using a ten-ring/eight-vertex cross-section, an outward-curved axis and saturated blue shade gains, preserving the existing central traversal. Late columns retain their existing render. Independent world-space capsule union of the actual ring segments with the measured native Alice body envelope; not recovered collision data. Source-local approximate RGB quartile L1 distances improve 13/19/18 to 11/7/6 and 11/21/18 to 15/9/4 (five of six closer; darkest held-out quartile farther). No original geometry claimed.

Actual PS1 body vertex diagnostics: 223 of 264 fixed approach/jump/land poses intersected previous pillars; zero on the curved, cleared candidate. All 285 new sampled poses clear, three center retreats verified; retail/diagnostic root records identical. 354 matched views per format, 46 changed with 905,428 pixels entirely inside the actual old/new pillar marker footprints. All 25 normalized actor-route and 250 full control/bird records exact. Target benchmark120 updates/600 VBlanks, max1889 versus1881 polygons, zero overflow. Endurance 18,836 updates/14 accesses per format, 61,179 VBlanks (+49, ~0.82 s), all gameplay and exit states exact, local area13 peak packet storage increases by 1,024/1,280 bytes, global peak70,712/114,688 and max1654 polygons unchanged, zero errors or watchdog timeout. Clean EXE/BIN/CUE identical, 821 sectors, linked gap79,416 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](escort-curved-column-v255.md).

## v0.256 — Cliff terrace: continuous serrated leafy lip

C725–728 shows a continuous dark green leafy fringe draped along the elevated cliff terrace, unlike the former isolated triangular tufts. Independently authored 32×32 indexed RGB555 leaf tile (47 words, 242 transparent texels), lazily uploaded in a locally free slot, and sixteen irregular sloping surface quads plus thirty-two folded blade triangles. Replaces sixty tiny isolated tufts; collision heights, support and key route unchanged. This source-guided model is not recovered original geometry.

Actual native proof per format: 320 full +120 targeted orbit views, 108 local foliage changes totaling 214,098 pixels entirely isolated to actual old/new render markers. Three full-route riddle samples differ by exactly one elapsed VBlank; independent real timed riddle 409 images and 455 actual update records exact, same duration/input lock. All 250 controller/bird records exact. Five actual camera positions with normal/close view total ten full orbit sweeps (1,280 update records, normalized packet count only); all position, heading, health, cap landings and key state exact. All three cap landings and third key pickup passed. Actual GPU tile 1,024 RGB555 words and 1,536 adjacent words exact, zero mismatch, hash 1e2ee878. Endurance traces IDENTICAL to v0.255, 18,836 updates/14 accesses per format, 61,179 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical, 822 sectors, linked gap77,316 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](cliff-leafy-rim-v256.md).

## v0.257 — Terrace key clearing: olive and cool moss patches

C727.5–729.5 shows an irregular pale olive moss/earth patch beside the key and dark marker and a smaller cool turquoise star-like patch nearby. Independently authored 64×32 RGB555 palette tile, transparent outside the irregular edge, applied as four locally sorted flat decal triangles preserving the support plane and key route. Source placement and original texture remain uncertain. The first darker trial was rejected: the final local approximate source quartile RGB L1 distances improve 51/83/93→24/33/42 for warm and 35/102/114→27/36/48 for cool, not a game-wide fidelity score.

The second trial revealed actual boot-art corruption because the first VRAM slot overlapped the shoe texture, despite controller tests passing. Rejected; moved the entire decal to x736,136 and re-ran all native regressions. All unrelated model and shoe captures restored exactly. Actual GPU tile 2,048 words and 4,096 adjacent words including boot and leaf rim exact, zero mismatch, hash 2f28ee2b. Per format 320 full views (12 changes/15,444 pixels) and 120 targeted orbit views (87 changes/130,166 pixels): total 440 views, 99 changed/145,610 pixels strictly inside actual rendered patch markers. Real actor omission mask 559,306 visible actor-region pixels across changed route and targeted views, zero changed-pixel overlap. All 250 controller/bird and 1,280 orbit records exact after normalizing render-only packet size; all riddle frames in full route are exact. Endurance traces IDENTICAL to v0.256, 18,836 updates/14 accesses per format, 61,179 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical, 824 sectors, linked gap74,148 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](terrace-key-patches-v257.md).

## v0.258 — Terrace marker: tapered leaning support, deeper bowl, collision

C727.5 and C729.5 show a dark leaning support beneath a broad irregular yellow-olive bowl with a dark opening. Independently estimated static four-sided tapered stem with six-sided irregular deep bowl; native geometry and colours, not recovered assets. Exact scale, hidden surfaces, purpose and original contact behaviour remain unverified. First dense eight-sided trial caused a concrete local performance regression: bird approach at 250 real VBlanks finished at x1474 after 44 updates, rather than x1485/45. Compact static mesh restored the 240-VBlank/45-update baseline approach; the full route and key count are preserved.

Local solid collision envelope follows the stem and bowl rather than an invented quest mechanic; originally unprotected native mesh could be walked through. Three actual walking, jumping, and retreat approaches from the west, north, and south, using diagnostic emitted body vertices excluding the held Bat, show 91 of 358 sampled poses and 5,091 envelope-overlapping vertex samples without collision vs zero of 329 poses with final collision. An intermediate circular stem envelope left 11 overlapping samples in one pose; final elliptical x88/z80 stem clearance eliminates it without closing the existing z5583 route. The bowl envelope is a conservative estimated radius96, not original collision data. Retail and diagnostic actual root, health, key and collision records match.

Per format, 320 full views (9 marker-only changes/5,187 pixels) and 120 actual camera orbit views (51 changes/37,765 pixels), all 42,952 visual changes confined to the union of actual rendered colour markers. Three additional cutscene sample images differ by one elapsed VBlank: second 505→506, pan 761→760, shore 951→950. Separate direct same-tick suite proves 409 identical riddle frames, all 455 native states identical and same 1,021 VBlank duration, no visual change to riddle assets. All 250 controller/bird and 1,280 orbit records exact after normalizing render-only packet size; peak orbit packets 75,692→75,452 bytes, zero drops. Endurance traces IDENTICAL to v0.257, 18,836 updates/14 accesses per format, 61,179 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical, 824 sectors, geometric linked gap 72,724 bytes, not runtime free RAM. No physical hardware test.

See [evidence notes](terrace-marker-v258.md).

## v0.259 — Nest creatures: cobalt, olive and copper head materials

C753–755 shows dark olive sides with strong blue dorsal accents, while C762–768 shows irregular cobalt-blue side markings with rusty/orange edges on the lowered heads. Replaced the previous flat pink side and generic violet disc with an independently authored 64×64 RGB555 atlas: 32×32 mottled blue/copper top and 64×32 circumferential side, dark olive-to-brown underside. This is a material study only: all 36 head ring vertices, centre, beak, body, platform elevations, support and collision behaviour remain identical. Exact original UVs, textures, rig and unrecorded surfaces are unknown.

The first candidate was too muted; the second over-brightened the olive side; the third retains a dark olive wedge, narrow dorsal blue highlight, irregular blue-white bands and warm copper zones. Five selected approximate source/local native palette quartile RGB L1 distances improve 650→232, 658→256, 473→177, 326→186, 331→108. These are selected local colour comparisons, not a whole-game fidelity score. The source crops are derived only from supplied footage; no source pixels included in native assets. The two standing samples are different heads in overlapping footage.

Per format, 320 full views (10 changes/22,280 pixels) and 96 targeted views (94 changes/331,523 pixels): all 353,803 changed pixels confined to the actual head colour marker mask. All 250 controller/bird and 1,024 orbital states exact after normalizing render-only packet bytes; standard bird approach remains 240 VBlanks/45 updates, all keys and three landings exact. Peak orbit packet use 104,456→105,320 of 114,688 bytes; zero drops. Actual native GPU head 4,096 words and 12,288 adjacent body/nest/cliff words verified exact twice on load/re-entry, hash c9f37620 then a46afa4d; no mismatches. Every non-head atlas word is byte-identical. Endurance traces IDENTICAL to v0.258: 18,836 updates/14 accesses per format, 61,179 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical, 824 sectors, geometric linked gap72,756 bytes (not runtime RAM). Real hardware not tested. Subsequent work should refine head thickness and profile, bodies and nests while keeping navigable support and collision verified.

See [evidence notes](nest-head-material-v259.md).

## v0.260 — Nest creatures: tilted head profile and contact-safe descent

C753–755 shows differently tilted standing heads, particularly the left elongated form rising to the right; C762–768 shows substantial depth remaining after lowering. The independently estimated 12-sided head has an irregular tapered lower rim, deeper side, repositioned neck endpoint, and a distinct standing tilt that fades to zero before the original reconstructed support is enabled. The upper-ring vertices and support plane are exact when fully lowered. All v0.259 RGB555 texture words are unchanged. Exact source geometry, animations, collision map and head lowering trigger are unknown.

Real native testing found a preexisting defect: after key pickup, the head lowered through the stationary actor. The first new geometry worsened this, so it was rejected as-is. The prior route had 199/443 sampled poses and 58,584 sampled emitted body vertices inside a conservative native head volume; the geometry-only trial had 208/443 and 87,701 samples. The final collision logic pauses head descent before it enters the actor envelope, lets the player walk clear through the key route, stops side movement into a lowered head while below it, and blocks upward movement into its underside. No teleport or imposed actor movement. The collision model uses a conservative 310-unit height (observed emitted actor max height 298), separate hair and torso horizontal margins (observed radial squared 10,874), and the actual estimated head height/tilt. Held Bat excluded from the diagnostic. This is native collision reconstruction, not recovered original logic; residual creature body/leg/nest collision is separate work.

The actual revised route collects all seven observed keys, pauses each lowering while the player stands underneath, walks beyond the last head, waits for all three heads to lower, tests solid side contact at x2464 and jumps onto the three unchanged supports at y−400, −464, −528 before reaching the seventh key. In actual instrumented EXE and CUE controller runs, 584 sampled poses have zero envelope hits; an independent challenge of three deliberate jump attempts under paused heads has 692 sampled poses with zero hits, each jump safely blocked without root displacement, damage, or forced movement, and identical retail/diagnostic contact states. The intermediate 270-unit actor envelope still clipped hair (106/584 poses), so it too was rejected before the measured 310-unit margin.

Isolated geometry-only old-route proof: final geometry source byte-identical to geometry-only trial, 96 native views per format, 94 local changes/142,625 changed pixels entirely within the native head/neck/beak raster marker union, 1,024 orbit states exact after normalizing render-only packet bytes. The final interaction intentionally changes the local route; a separate real-input phase-alignment wait at reset frame16,000 shows 306/320 full snapshots byte-identical, with 14 differences confined to cliffs/nest/exit route. 237 original assertions retain their exact wording and pass; three local key assertions updated and two new clear-descent/side-contact assertions pass (242 per format). Final eight actual camera orbits (1,024 states) match across EXE/CUE, peak106,672 of114,688 bytes, zero drops. Endurance physical trace exact, 18,836 actual updates/14 accesses; 61,179→61,180 VBlanks (+1 only), zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical, 826 sectors, linked geometric gap70,384 bytes (not runtime RAM). Real hardware not tested.

See [evidence notes](nest-head-contact-v260.md).

## v0.261 — Nest creatures: continuous irregular olive woven fibres

C745, C757 and C759 show dark, angular woven nest bowls with broad olive-green and yellow-green strands, visible in layered bands around a dark opening. Replaced the previous small repeated flecks with independent 64×64 RGB555 braided pattern. The first candidate repeated a full tile on each ring and looked regularly concentric; selected second candidate maps one continuous material across the outer wall, brighter rim and darker interior. Palette expands from 13 to 26 entries, 3,955 of 4,096 expanded nest words change; every non-nest header byte stays exact. Only texture and UV change; all nest mesh vertices, key route, support, body/head shape and collision logic are unchanged. Exact original asset, unseen structures and nest collision remain unknown.

Four selected approximate source/local native palette quartile RGB L1 distances improve 130→49, 85→38, 128→67 and 148→89. These are local colour comparisons, not a game-wide score. Per format, 322 full views (13 changes/21,852 pixels) and 96 actual orbital views (91 changes/137,986 pixels): all 159,838 changed pixels confined to the actual rendered nest material markers. All 263 full route records, 1,130 targeted controller/packet checks including 1,024 orbit states, and 112 retail contact stress records are exact. Actual GPU verifies the unchanged head 4,096 words and 12,288 adjacent body/nest/cliff words in two actual loads/re-entry, zero mismatches (head hash c9f37620; adjacent ade0a357). Actual diagnostic head collision stress still has zero conservative head-volume hits in all 692 sampled player poses per format; three ceiling attempts unchanged. Endurance traces IDENTICAL to v0.260: 18,836 updates/14 accesses per format, 61,180 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical, 826 sectors, linked geometric gap70,320 bytes (not runtime RAM). Physical hardware not tested. Nest volume, body proportions and remaining body contact require further evidence-based work.

See [evidence notes](nest-weave-v261.md).

## v0.262 — Nest creatures: standing proportions, body contact and local camera framing

C747–751 shows tall, elongated red pear-like bodies high above Alice and long angular yellow legs; C745/C757 shows the close camera looking under the standing forms. The earlier recreation was markedly squat and its bodies intersected Alice during the key route. Independently estimated standing height420→740 native units, elongated body140-ish→245 units, broader shoulder/pear profile, higher hip anchor and longer tapered upper legs. All enlarged proportions smoothly blend back to the existing folded profile, preserving all three established support elevations, upper support geometry and key route. Exact original scale, rig and collision remain unknown.

The actual emitted-body vertex stress test found a substantial residual collision defect in v0.261: 386/692 sampled poses with 436,700 samples inside an estimated red creature body volume, although the head volume was clear. The corrected standing clearance and conservative red body envelope now extend the local descent-pause, side and underside guard introduced in v0.260. The same 692 actual emitted-player poses in both EXE and CUE now have zero conservative body-volume or head-volume intersections. Held Bat excluded, actual test covers all three local keys, waiting, side contact, deliberate ceiling attempts and platform jumps. This is measured in the independent native reconstruction, not recovered original collision data. Leg and nest contact remain separate work.

The first proportion trial made the normal camera crop the tall heads. Final normal framing near standing forms eases toward focal155 and a shallower pitch inspired by C747–751, while close zoom and the horizontal controller basis are unchanged. The actual eye/angle/blocked state remains byte-identical in 1,024 orbit records per format comparing body-only and final camera variants. Isolated body geometry comparison on the prior camera: 96 native views, 24 changes/362,716 pixels wholly inside actual rendered creature marker union, 1,024 physical orbit states exact. Final camera intentionally reframes local views. 311 of 322 full route captures remain pixel-identical; eight local cliff/bird views change, three riddle sample views vary by one elapsed VBlank. Separate direct riddle comparison shows all 148 shared exact-tick frames and 158 shared elapsed-tick states identical; both455 native updates with input lock unchanged, elapsed1020→1021 VBlanks. No unrelated asset changes. All 263 full route rows and112 contact stress rows match except the local bird approach now takes232 instead of239 VBlanks for the same45 updates and x1485. Final 1,024 orbit physical states exact, packet peak106,672 of114,688 bytes, no drops. All seven keys, support elevations and route remain reachable. Endurance physical trace exact, 18,836 updates/14 accesses; 61,180→61,182 VBlanks (+2), no GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 826 sectors, linked geometric gap69,344 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](nest-body-proportions-v262.md).

## v0.263 — Nest creature: warm mottled body material and irregular green patch

C751, C753 and C759 show a dark red-brown body with green irregular patch and diffuse markings. The first candidate was too olive-brown and the second too bright; the selected third independently authored 64×64 RGB555 atlas has darker burnt red, irregular notched green patch, mottled brown shading and brighter warm edge. Palette changes from 90 to 87 entries, 4,094 of 4,096 expanded words change, every non-body byte is exact; geometry and collision unchanged. All five approximate local palette distances improve: 204→104, 200→56, 221→142, 286→102, 309→80. Local comparisons are not a game-wide fidelity score.

Per format, 322 full views (10 changes, 26,756 pixels) and 96 orbital views (92 changes, 224,742 pixels), all 251,498 changed pixels confined to the actual body material. All 263 full route records, 1,130 targeted records including 1,024 orbital states and 112 retail stress records exact. Packet peak 106,672 of 114,688 bytes, zero drops. GPU readback verifies 4,096 head and 12,288 adjacent body/nest/cliff words in two actual loads, zero mismatches. Actual head/body contact diagnostic in both formats has zero envelope hits over 692 sampled player poses; three ceiling attempts unchanged. Endurance traces identical to v0.262: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 826 sectors; linked geometric gap 69,360 bytes (not runtime RAM). Physical hardware not tested. Original full texture and unseen structures remain unknown.

See [evidence notes](nest-body-material-v263.md).

## v0.264 — Nest creatures: deeper angular woven bowls

C745, C757 and C759 show a distinct raised woven rim and dark bowl opening rather than a flattened woven disc. The independently estimated decagonal bowl retains the outer horizontal radius 142 and inner rim radius 111; tapered base radius 100→88, outer rim depth 31→55 and inner rim 32→57 along with subtle ±4-unit asymmetric relief. Geometry retains 30 textured quads and ten inner triangles, all materials and creature/level geometry unchanged. The actual original mesh and collision dimensions are unknown. This pass only changes nest geometry: actor contact with the rim remains a separate unresolved issue, not claimed fixed.

Per format, 322 full views (14 changes, 26,131 pixels) and 96 orbital views (91 changes, 177,590 pixels), all 203,721 changed pixels confined to the actual rendered nest geometry markers. All 263 full route records and 1,130 targeted controller/camera records match when the expected render-only clipping packet size is omitted; all 1,024 orbital states, key progression and 112 retail contact stress records are unchanged. Packet peak 106,672 of 114,688 bytes, zero drops. Endurance traces IDENTICAL to v0.263: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 826 sectors; linked geometric gap 69,312 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](nest-shape-v264.md).

## v0.265 — Nest creatures: shared mesh contact and standing clearance

C745/C757/C759 show raised woven bowls and space between the standing bodies and Alice. Previously the fixed cliff floor left the player's root underneath the raised nest lip. The same 40 generated integer vertices now drive both draw and topmost-triangle floor support; grounded path follows this local height. The first implementation blocked the key route because the raised actor envelope met the standing body; it was rejected. The selected candidate raises the standing lower body and leg hips by 24 native units and tests next-step contact at the predicted height, with the original folded head support, mesh rims, keys and route unchanged. This is an independently estimated collision solution, not an original collision map.

501 sampled grounded controller records (93 distinct), per route and format, compare to an independent double-precision barycentric oracle within one native unit, including 413 samples that would have penetrated the nest at the old fixed root height. All three keys, head lowering, three head platforms and final seventh key preserved. The 322 full views have just eight local changes; 96 orbital views have 24 standing-only camera changes; all 768 lowered/low/high orbital states are byte exact and all 256 standing orbital states match except the corrected root elevation and expected packet-size effect. Peak 106,672 of 114,688 bytes; zero drops. Actual native diagnostic 692 actor-vertex poses per format had zero head/body envelope hits; three ceiling attempts succeeded as before. Additional normal-input walk-off and jump onto the rim in both formats produces exactly one landing, x1507, y−370, z5583, no duplicate key and every sampled airborne root clears the top surface. Endurance traces IDENTICAL to v0.264: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 827 sectors; linked geometric gap 67,788 bytes (not runtime RAM). Physical hardware not tested. Not all airborne side contacts or exact original collision dimensions are verified.

See [evidence notes](nest-support-v265.md).

## v0.266 — Nest creatures: warm leg gradients and shaded joints

C745/C757/C759 show golden-yellow shafts, orange knees and darker ochre/olive sides rather than solid flat triangular colour. Replaced only the long leg shaft flat shading with native Gouraud triangles, preserving geometry, near clipping, the old neck renderer and feet. First brighter candidate rejected for poor local palette match; second candidate retains the saturated orange knees, darker olive side and lower blue channel. Three of four approximate local crop quartile comparisons improve: 172.8→59.8, 340→137, 177→206, 338.2→166.2. The third remains worse; these are not exact camera matches or a whole-game fidelity measure.

Per format, 322 full views (13 changes, 9,261 pixels) and 96 orbital views (87 changes, 70,183 pixels), all 79,444 changed pixels inside the actual rendered leg-shaft marker footprints. All 263 full route records are identical except two additional local VBlanks (45 simulation updates unchanged); 1,024 orbital states match except expected packet size differences, all 93 distinct ground-height samples unchanged. Packet peak 107,440 of 114,688 bytes, zero drops. Previous head/body collision checks and key progression remain unchanged. Endurance traces IDENTICAL to v0.265: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 828 sectors; linked geometric gap 64,860 bytes (not runtime RAM). Physical hardware not tested. Independent native vertex audit of the preceding geometry shows existing leg-side intersection on a straight path, under correction separately; this visual milestone does not claim that contact fixed.

See [evidence notes](leg-light-v266.md).

## v0.267 — Nest creatures: standing and folded leg contact

C745/C757/C759 show Alice approaching the nests rather than passing visibly through the long tapered legs. Native actor vertex capture (held Bat excluded) of the previous collision geometry found 33 poses intersecting known standing/fully folded leg frusta under ±1-unit animated bend uncertainty: 2,408 repeated vertex submissions, 442 distinct points summed per pose, not separate collisions. Two expensive diagnostic builds were rejected for unrelated calibration timing; a compact native RAM vertex log was successful. The selected native contact solution uses measured directional sixteen-unit actor section bounds, tapered leg frusta at current/proposed bend and lower state, predicted next-ground height and intended heading; contact pauses lowering and preserves outward retreat. The prior straight route now stops at x1408, normal controller detour along visible front strip z5748 followed by each central-key approach works. Existing fully folded side contact happens earlier at x2519; jump still lands at x2288/y−400, the three head platforms and seventh key remain reachable.

Both actual native formats: baseline 692 poses, 2,358,336 submitted vertices; candidate 632 actual captured poses, 2,153,856 submitted vertices, checked offline against all actual native lower phases and estimated leg cross sections with ±1 bend uncertainty. Zero robust or possible intersections, zero head/body envelope hits. The candidate diagnostic and retail recorded identical detour states. 242 full route checks per format pass, 322 full views (278 byte-identical, 44 changed in local bird/exit or later model animation phase), 96 orbit views (95 change with different route and camera origin); all 1,024 orbit states bounded, packet peak 109,504 of 114,688 bytes, zero drops. Endurance traces IDENTICAL to v0.266: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 830 sectors; linked geometric gap 62,156 bytes (not runtime RAM). Physical hardware not tested. No exact original collision dimensions or all possible airborne/input paths claimed. The previous centered route's three ceiling attempts cannot be replayed unchanged because the route now correctly blocks at the legs; the retained head/platform route and actual emitted vertex diagnostics cover the new detour.

See [evidence notes](leg-contact-v267.md).

## v0.268 — Nest ledge: correct back-face overdraw and reveal green grass

C745/C757/C759 show a continuous dark green grassy ledge beneath the woven nests. The native grass texture was present but its top was painted over by rear vertical side faces in the PS1 ordering table. Actual diagnostic surface markers confirmed that the dark blue wall hid the floor. Submit only the three exterior-facing ledge-side faces according to the real camera position. All geometry, texture words, existing shadows, controls and collision support unchanged. Four approximate local palette comparisons at newly exposed grass positions improve: 195→39, 177→41, 184.8→90.8 and 196→51. Not exact source camera matches or a global fidelity score.

Per native format, 322 full views (14 changes, 47,613 pixels) plus 96 orbital views (92 changes, 280,731 pixels). All 328,344 changed pixels confined to the actual top/side markers. Across these views 320,635 additional visible grass pixels were previously hidden behind rear side faces; zero previously visible grass pixels lost. 275 full route and 1,162 targeted records exact excluding expected clipping-packet byte counts; 1,024 orbital states exact, packet peak reduced 109,504→109,056, zero drops. Expanded contact audit: actual jumps at all three new front key approaches each result in one additional collision, jump and landing with unchanged support and key count. Native diagnostic raw 723 poses/2,463,984 submitted vertices identical before/after in both formats; zero sampled head/body and possible/robust leg intersections over actual lower phases. Endurance traces IDENTICAL to v0.267: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 830 sectors; linked geometric gap 62,012 bytes (not runtime RAM). Physical hardware not tested. Camera ray through tall backdrop is a separate issue under investigation.

See [evidence notes](nest-ledge-v268.md).

## v0.269 — Nest ledge: wall-safe continuous camera orbit

C745–773 show the character and nest traversal, but orbiting the reconstructed ledge could place the PS1 camera behind the tall cliff and copper aperture, hiding Alice completely. Actual native 1,024 orbit rays per format confirmed crossings of three modeled wall planes z6050:217, z5830:59, z5750:126 (overlapping sets). First constraint trial eliminated crossings but snapped up to 295.2 units between adjacent orbit frames and was rejected. The selected continuous near-side envelope slides along the reconstructed cliff panels, eases around the shorter left panel, preserves the requested controller yaw and aims at Alice's torso. Actual crossings of all three planes zero, 336 eye corrections; maximum adjacent eye displacement 38.01 baseline to 51.66 units (far below rejected 295.2). Not original recovered camera code.

Actual 322 full route views per format byte identical; 96 targeted orbital views have 21 intended camera changes, normal route/control and all 1,024 root/yaw states unchanged. Zero packet drops. Endurance simulation states, 18,836 updates/14 accesses/61,182 VBlanks, peak bytes and overall peak polygons exact; four unrelated per-area polygon peak counters decrease by one, so not claimed byte-identical trace. No GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 831 sectors; linked geometric gap 59,676 bytes (not runtime RAM). Physical hardware not tested. No claim for all possible camera routes or original camera dimensions.

See [evidence notes](nest-camera-v269.md).

## v0.270 — Copper aperture: reveal the green upper ledge and remove buried wall

C770/C772 show the dark green upper ledge around the copper aperture. Native render audit revealed that the top grass was hidden by rear side faces and the central vertical wall panel buried beneath the same ledge. First exterior-side culling trial revealed 74,562 grass pixels in the 120-view orbit set but direct approach still had blue overdraw. Final candidate retains only visible exterior side panels, trims the buried central wall at floor height and keeps the two exposed narrow wall strips beyond the ledge footprint. Existing support plane, texture words, keys, aperture, interior and destination unchanged. Four approximate local palette crop comparisons improved 146→72,146→72,147→91,147→91; source camera mismatch and original topology remain unknown.

Per format, 322 full views (16 changes, 50,070 pixels) plus 120 orbital views (101 changes, 381,803 pixels). All 431,873 changed pixels confined to actual diagnostic floor and wall markers. 214,215 additional visible grass pixels previously hidden behind the wall, zero previously visible grass pixels lost. 275 full route and 1,410 targeted controller/camera records exact; actual 1,280 orbit states including 256 added at the exit ledge, normalized only expected render packet counts; peak 107,660 of 114,688 bytes zero drops. Endurance traces IDENTICAL to v0.269: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 831 sectors; linked geometric gap 59,388 bytes (not runtime RAM). Physical hardware not tested. No unobserved destination or new collision geometry claimed.

See [evidence notes](exit-ledge-v270.md).

## v0.271 — Copper aperture: irregular hammered metal and warm threshold

C770 and C772 show a dark reddish copper rim, small irregular luminous studs and a warmer orange-yellow lower threshold. Replaced the prior repeated rectangular dots with independently authored uneven hammered highlights, darker patina and narrow internal edge. First darker trial rejected for faint studs, second improved some but not all source crops, selected third adds local warmer light only to the lower three rim sectors and threshold; all geometry, collision, aperture and unknown destination unchanged. Four approximate local palette crop comparisons improve 179→158,108→83,111.8→94.8,121→104. Not exact source camera matches or global fidelity.

Per format, 322 full views (16 changes, 36,718 pixels) plus 120 orbital views (84 changes, 130,460 pixels). All 167,178 changed pixels confined to actual diagnostic copper material markers. Local palette 47→160 entries, 4,023 of 4,096 expanded RGB555 words changed; other texture data exact. Native GPU readback verifies 4,096 copper words plus 16,384 adjacent head/body/nest/cliff words in two actual loads, zero mismatches; copper hash aae49258, adjacent c661ae39. All normal route and 1,280 orbit states including packet counts exact. Endurance traces IDENTICAL to v0.270: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 831 sectors; linked geometric gap 58,780 bytes (not runtime RAM). Physical hardware not tested. No unobserved destination or recovered original assets claimed.

See [evidence notes](exit-metal-v271.md).

## v0.272 — Bat collar: embossed convex silver bosses

Supplied user-11 shows a convex circular metal boss on each visible collar facet, with a bright blue-silver central highlight and dark circular recess; the older texture had a dark recessed spiral. Independently authored raised convex relief with a cool steel surface, subdued bevel and dark ring. The first neutral trial retained too much grey/red against the blue-toned still; selected second improves two of three approximate local palette crop comparisons (283.8→186.8,217.5→270,183.5→105.5), while one remains worse. Source central boss minus surrounding ring luminance contrast approximately +67.6, old independent atlas −40.0, new +55.4. This is a local visual comparison, not exact camera/lighting or global fidelity.

Only the 4,096 RGB555 collar texture words change; Bat geometry, olive shaft/wood end, grip, contact envelope and attack logic unchanged. Per format, 322 full views (164 changes, 25,452 pixels), 8 exact idle orbital views (7 changes, 2,485 pixels), 31 walking/jump views (31 changes, 14,453 pixels) and 24 actual combat views (24 changes, 2,426 pixels). All 44,816 changed pixels confined to the actual neutral-marker metal support, 226 changed views out of 385. Native records exact across full, orbital, walk and combat paths. Actual GPU verifies 4,096 collar and 16,384 neighbouring wood/face/blink/copper words twice, zero mismatches; collar hash 5891a83b, adjacent 722694bc. Endurance traces IDENTICAL to v0.271: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 831 sectors; linked geometric gap 58,780 bytes (not runtime RAM). Physical hardware not tested. No reconstructed original texture or exact source proportions claimed.

See [evidence notes](bat-boss-v272.md).

## v0.273 — Day cliffs: dark blue irregular rock strata

Supplied PS1 footage C731–772, especially C757/C770/C772, shows broad blue cliff strata, near-black seams and subdued indigo faces. Independently authored a periodic, uneven sedimentary pattern instead of repeating narrow wavy streaks. Selected third revision after comparing local color and geometry: three of four approximate source/native color quantile distances improve (20→25, 33→17, 41→27, 133→76); one is slightly worse. These are local crops, not an exact source texture, matched camera or global fidelity score.

Only the blue cliff atlas changes: 3,694 of 4,096 RGB555 words, indexed palette 17→15 entries. Geometry, collision, movement, camera and all other textures remain unmodified. Actual EXE and BIN/CUE each: 322 full route views, 65 changed (701,511 pixels), 120 orbital views, 119 changed (3,186,120 pixels); 3,887,631 changed pixels supported by independent native GPU marker renders. All native route and camera records exact. Actual GPU readback of 4,096 cliff and 16,384 adjacent words on two loads, zero mismatches; initial hashes c87f48d4 and 9299e5f4. Endurance traces IDENTICAL to v0.272: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 831 sectors; linked geometric gap 58,780 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](blue-cliff-v273.md).

## v0.274 — Giant skull: angled sockets, lower nose and weathered teal stone

Supplied PS1 footage C696–706 shows broad angular eye cavities, slanted upper edges and a triangular low nasal opening, rather than uniform round holes. The independently authored deformation keeps all 28 outer vertices and original face connectivity, moves 79 of 109 vertices, preserves the winding of all 156 front triangles (minimum doubled area 320), and retains the original collision envelope and both socket effects. Weathered teal stone and darker upper/lighter lower cavity rims reproduce the observed appearance without source pixels. The selected moderate second trial improves three of four approximate local palette distances (270→227, 143→118, 110→123, 315→135). Combined upper socket edge slope discrepancy in the unmatched C696 crops falls 0.282→0.214, with right-side improvement and left-side tradeoff; exact source angle and geometry remain unknown.

Only the skull vertices, local cavity shading and 4,096 RGB555 stone words change (palette 18→24). Actual EXE and BIN/CUE each: 322 full route views, 5 changed (81,724 pixels), and 72 actual skull camera views all changed (1,905,571 pixels). All 1,987,295 changed pixels confined to the independent native skull marker support. 768 actual orbital records exact except render packet byte count; six complete orbits retain identical timing and camera/actor/key states, zero packet overflows. Peak orbital packets 60,392→59,996 across the six orbits. Full 242 route checks per format exact, including bone key pickup, blocked socket key and grass key. Actual GPU verifies 4,096 skull and 16,384 adjacent words on two loads, zero mismatches; hashes a46cc8f4 and 70d20f68. Endurance traces IDENTICAL to v0.273: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 831 sectors; linked geometric gap 58,572 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](skull-v274.md).

## v0.275 — Bone key caption: independent storybook lettering and translucent band

Supplied C696–698 displays a progressively revealed handwritten message, “This key looks like one of many....?”, in a dark translucent lower band. The old reconstruction used generic bold serif lettering and an opaque band and ended in an exclamation. Replaced it with independent authored strokes, a 291-pixel display width and half-background native PS1 transparency. The existing approximate reveal rate and page duration stay unchanged, not an original recovered script. At the full reveal the source glyph mask is approximately 288×16 pixels at 320×240, old 246×13 and new 290×17. This is a local approximation, not an exact source font.

Only page-5 caption asset and display branch change; source image pixels are not embedded. 2,696 of 12,288 RGB555 words change. Actual EXE and BIN/CUE each: 322 full route views, 1 changed (23,999 pixels), 41 timed caption views, 29 changed (695,944 pixels). All 719,943 changed pixels restricted to the union of the old/new band at y150–224; all captured frames from relative VBlank 174 onward exact. 241 actual records exact except packet count (+8 bytes during display), logical page closes at relative VBlank 165 in both versions, last displayed caption persists through VBlank 168 in both due to frame pipeline. Key remains 1 with unchanged movement, collision and controls; 242 full route checks per format exact. Actual GPU verifies 12,288 caption and 8,192 neighboring skull/cliff words, zero mismatches; hashes dd91d033 and 4bfb2295. Endurance traces IDENTICAL to v0.274: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 832 sectors; linked geometric gap 56,476 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](key-caption-v275.md).

## v0.276 — Bone crossing: amber flared ends and cool green shaft

Supplied C694–696 shows amber-orange flared ends with a pale green/cyan shaft and shaded lower faces on the bone crossing. The prior flat yellow faces have been replaced with independently authored 8×8 closed ring vertex colors and native Gouraud shading. Existing eight rings, octagonal geometry, landing plane, collision and key remain unchanged. Actual independent marker-supported local source/native palette distances improve in three views (278→178, 246→159, 246→175). These are approximate unmatched local crops, not an exact source material or global accuracy score.

Only the bone rendering branch changes. Actual EXE and BIN/CUE each: 322 full route views, 4 changed (4,712 pixels), and 72 actual orbital views, 56 changed (98,831 pixels). All 103,543 changed pixels isolated to the independent native bone markers. 768 orbital actor/camera/physical states exact except packet count (+1,024 at the maximum); six full orbit durations exact, peak 59,996→61,020, zero overflow or drops. All 242 route checks per format exact, including the bone landing and key collection. Endurance traces IDENTICAL to v0.275: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 832 sectors; linked geometric gap 56,044 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](bone-light-v276.md).

## v0.277 — Skull bank: pale mossy sandstone and cyan shoreline

Supplied C696–710 shows a pale yellow-green cape beside the skull, dark moss/grass, and a cool blue-green edge near the water. The prior native route used uniform grass. Independently authored a 64×32 RGB555 bank material (216 palette entries), mapping the actual first two 260-unit terrain rows with continuous UV coordinates while retaining the exact original reconstruction geometry and support. Selected second revision with larger irregular moss patches and softer transition toward the later meadow. All four approximate source/native local palette distances improve (1068→315, 990→164, 959→196, 726→128). These are approximate unmatched local crops, not an exact source map or global accuracy score. No source pixels included.

Only the independent 2,048-word asset, its unused VRAM rectangle (800,136,64,32), and local UV assignments change. Per EXE and BIN/CUE: 322 full route views, 12 changed (106,831 pixels), 25 actual walking views all changed (447,654 pixels). All 554,485 changed pixels confined to the independent native bank markers. 98 actual walking physical and packet records exact, both keys and collision unchanged; 242 full route controls exact. Actual GPU verifies the 2,048 bank words twice, at day load and after the adjacent leaf/terrace upload: cumulative 4,096 words and 7,168 adjacent words, zero mismatch, hashes c7eacb1d and e6cc6c00. Endurance traces IDENTICAL to v0.276: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 834 sectors; linked geometric gap 53,020 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](skull-bank-v277.md).

## v0.278 — Skull bank: closed sloping shoreline and blue-green water bounce

Supplied C696–708 shows a raised sandy bank with visible sloping rock faces at the edge, blending into blue-green water. The native bank was a thin flat rectangle. Added independently authored two-ring slopes below the existing y=0 playable top, including bevels that close the three visible corner joins. Static audit: 65 nondegenerate triangles, 51 vertices, 14 exactly coincident top edges, 17 bottom edges near the water and four open end edges only at later-bank connections. Every vertex remains inside the established reconstructed support rectangle; the bottom reaches y147, just above the water plane y150. No new walkable surface, original profile, heightfield and collision unchanged. Three approximate local source/native palette distances of the newly visible shaded edges improve (727→256, 620→503, 836→556). Source dimensions and camera are not recovered; no source pixels included.

Actual EXE and BIN/CUE each: 322 full route views, 12 changed (62,133 pixels), 25 actual walking views all changed (161,212 pixels). All 223,345 changed pixels confined to the actual independent new-slope marker. 98 actual movement and camera records exact except render packet bytes; peak 53,784→54,424, no dropped GPU packets. All 242 full route controls exact, both keys and collision unchanged. Endurance traces IDENTICAL to v0.277: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 835 sectors; linked geometric gap 50,636 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](bank-slope-v278.md).

## v0.279 — Later meadow: pale moss clearings on a native 8-bit texture

Supplied C710–718 shows pale olive clearings on the dark jade meadow, including one around the visible key, with leafy irregular rims. Independently authored two localized patches with darker mottled grass, placing them approximately on the reconstructed later bank, not an original recovered layout. A first 32×32 RGB555 trial was visibly blocky; the selected 64×32 8-bit material doubles horizontal resolution in the same 32-word VRAM allocation, with a separate CLUT at y130. Three of four approximate local source/native palette distances improve (705→62, 716→422, 726→80; 112→341 tradeoff). Exact source locations, palette and textures are unrecovered; no source pixels included.

Only the independent 2,048 indexed pixels and local UV assignments change, preserving existing top geometry, collision and triangle count. 97 opaque palette entries used; 1,024 packed image words and separate 256-word CLUT. Actual EXE and BIN/CUE each: 322 full route views, 14 changed (139,263 pixels), and 25 actual walking views all changed (107,919 pixels). All 247,182 changed pixels confined to the actual independent meadow CLUT marker. 98 physical walking AND packet records exact; 242 full route controls exact, both keys and collision unchanged. Actual GPU verifies packed image and CLUT twice, initially and after the late terrain upload: 2,560 words and 4,608 adjacent words, zero mismatch, hashes a77f4185 and 04540615. Endurance traces IDENTICAL to v0.278: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 837 sectors; linked geometric gap 47,084 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](later-meadow-v279.md).

## v0.280 — Later meadow: folded jade leaf fringe around olive clearings

Supplied C710–718 shows low serrated dark jade foliage framing the pale clearings. Independently authored 54 low folded blades (108 Gouraud triangles) around the estimated clearing anchors, with broader dark-green surfaces and bright tips. Exact original shapes and positions are unknown. The primary key route keeps a clear gap; all blade vertices remain within the established support and between y−18 and y−1. Selected second variant with wider blades, darker bases and reduced red/blue. Three approximate local source/native palette distances improve (378→149, 296→115, 415→85). No source pixels included; cameras not matched.

Actual EXE and BIN/CUE each: 322 full route views, 11 changed (8,558 pixels), and 25 actual walking views all changed (8,214 pixels). All 16,772 changed pixels confined to the actual independent fringe marker. 98 actual movement states exact except render packet bytes (peak 54,424→57,448), and diagnostic actor-off native captures verify all 67,513 visible Alice pixels unchanged, zero extra occlusion. 242 full route controls exact, both keys and collision unchanged. Endurance traces IDENTICAL to v0.279: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 838 sectors; linked geometric gap 45,180 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](meadow-fringe-v280.md).

## v0.281 — Meadow opponent: amber reverse facets and mallet

Supplied C716–717 shows the pale front mask and black cross on the mallet; C718–719 shows warmer orange reverse facets as the opponent turns. The exact source material/light relationship is not established. Independently authored darker amber rear shell facets, two mallet flanks and the reverse cap while retaining the pale front, sockets, blue band, cross and all existing geometry. The first amber trial improved all three local colors but remained too bright; selected darker second variant, with aggregate RGB quartile distances 634→144, 767→162, 685→149 in the three approximate source/native crops (first candidate 312,390,318). No source pixels included; the camera angles are not matched and no global accuracy claim is made.

Actual EXE and BIN/CUE each: 322 full route views, 11 changed (646 pixels) and 40 actual opponent camera views, 38 changed (16,104 pixels). All 16,750 changed pixels isolated to independent actual warm-material marker support. Two complete real camera orbits (256 updates) have byte-identical physical, camera, attack, health and packet records and equal 130-update durations; peak packets 73,576 and 69,448, no overflow. All 242 full route controls per format exact; collision, attack pivots, keys and health unchanged. Endurance traces IDENTICAL to v0.280: 18,836 updates, 14 accesses, 61,182 VBlanks without GPU errors or watchdog timeout. Clean EXE/BIN/CUE identical; 838 sectors; linked geometric gap 45,180 bytes (not runtime RAM). Physical hardware not tested.

See [evidence notes](foe-warm-v281.md).

## v0.282 — Skull bank: continuous camera correction without traversing the mesh

The supplied C696–706 sequence identifies the skull, key socket, bone ledge and bank, but does not establish an original free-orbit camera solver. We corrected a demonstrable error in this independent reconstruction instead of inferring the unrecovered original camera. The actual native v0.281 camera could move behind or through the closed stone structure, obscuring Alice. A host intersection check reconstructs the existing 354 rendered skull triangles (front, outer side/rear and cavity surfaces) and tests the actual finite eye-to-torso segment from the native emulator trace. The native baseline has 286 intersections in 768 front/bank/eye orbit updates and 63 more in 512 side/rear updates. The first clamp removed intersections but produced jumps up to 586 units; a second continuous frontal clamp removed those jumps but the side clamp still produced jumps and affected five ordinary meadow views. The third candidate uses continuous front, side and rear envelopes with a distant corner blend; the requested controller yaw, ordinary route, character, key pickup, combat and skull geometry are unchanged.

FORMAT exe front, bank, eye
Actual reconstructed mesh triangles 354
base mesh segment hits 286 {('bone', 0): 35, ('bone', 1): 35, ('bank', 0): 51, ('bank', 1): 51, ('eye', 0): 57, ('eye', 1): 57} eye broad 32 {('bone', 0): 7, ('bone', 1): 7, ('bank', 0): 6, ('bank', 1): 6, ('eye', 0): 3, ('eye', 1): 3} max step {('bone', 0): 41, ('bone', 1): 41, ('bank', 0): 33, ('bank', 1): 33, ('eye', 0): 33, ('eye', 1): 33} steps >150 {} blocked {('bone', 0): 0, ('bone', 1): 0, ('bank', 0): 0, ('bank', 1): 0, ('eye', 0): 0, ('eye', 1): 0}
candidate mesh segment hits 0 {} eye broad 0 {} max step {('bone', 0): 41, ('bone', 1): 41, ('bank', 0): 33, ('bank', 1): 33, ('eye', 0): 33, ('eye', 1): 33} steps >150 {} blocked {('bone', 0): 51, ('bone', 1): 51, ('bank', 0): 69, ('bank', 1): 69, ('eye', 0): 75, ('eye', 1): 75}
PASS 768 exact player positions/yaw/health/keys; all mesh sight line crossings eliminated; max eye step <=45.
FORMAT exe side, rear
Actual reconstructed mesh triangles 354
base mesh segment hits 63 {('side', 0): 14, ('side', 1): 13, ('rear', 0): 21, ('rear', 1): 15} eye broad 78 {('side', 0): 20, ('side', 1): 19, ('rear', 0): 20, ('rear', 1): 19} max step {('side', 0): 27, ('side', 1): 19, ('rear', 0): 27, ('rear', 1): 19} steps >150 {} blocked {('side', 0): 0, ('side', 1): 0, ('rear', 0): 0, ('rear', 1): 0}
candidate mesh segment hits 0 {} eye broad 0 {} max step {('side', 0): 27, ('side', 1): 19, ('rear', 0): 27, ('rear', 1): 19} steps >150 {} blocked {('side', 0): 53, ('side', 1): 49, ('rear', 0): 53, ('rear', 1): 49}
PASS 512 exact player positions/yaw/health/keys; all mesh sight line crossings eliminated; max eye step <=45.
322 full-route views; 0 changed: []
PASS all unrelated and ordinary route frames byte-exact.
PASS 242 native full-route controls; 322 byte-exact ordinary views; 120 actual orbit views.
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK bone 0 57012 130
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK bone 1 55848 130
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK bank 0 56724 130
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK bank 1 56724 130
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK eye 0 56812 130
malice-ps1-v282-skull-camera3/build/skull-v282-exe/trace.log:SKULLPEAK eye 1 56872 130
malice-ps1-v282-skull-camera3/build/skullside-v282-exe/trace.log:SKULLPEAK side 0 59176 130
malice-ps1-v282-skull-camera3/build/skullside-v282-exe/trace.log:SKULLPEAK side 1 54316 130
malice-ps1-v282-skull-camera3/build/skullside-v282-exe/trace.log:SKULLPEAK rear 0 72520 130
malice-ps1-v282-skull-camera3/build/skullside-v282-exe/trace.log:SKULLPEAK rear 1 63680 130
PASS STRESS seed 123456789 14 area entries incl re-entry, 18836 actual updates, 61182 requested VBlanks, 18848 video frames, peakbytes 70712 maxpoly 1654 no GPU errors or watchdog timeout
FORMAT cue front, bank, eye
Actual reconstructed mesh triangles 354
base mesh segment hits 286 {('bone', 0): 35, ('bone', 1): 35, ('bank', 0): 51, ('bank', 1): 51, ('eye', 0): 57, ('eye', 1): 57} eye broad 32 {('bone', 0): 7, ('bone', 1): 7, ('bank', 0): 6, ('bank', 1): 6, ('eye', 0): 3, ('eye', 1): 3} max step {('bone', 0): 41, ('bone', 1): 41, ('bank', 0): 33, ('bank', 1): 33, ('eye', 0): 33, ('eye', 1): 33} steps >150 {} blocked {('bone', 0): 0, ('bone', 1): 0, ('bank', 0): 0, ('bank', 1): 0, ('eye', 0): 0, ('eye', 1): 0}
candidate mesh segment hits 0 {} eye broad 0 {} max step {('bone', 0): 41, ('bone', 1): 41, ('bank', 0): 33, ('bank', 1): 33, ('eye', 0): 33, ('eye', 1): 33} steps >150 {} blocked {('bone', 0): 51, ('bone', 1): 51, ('bank', 0): 69, ('bank', 1): 69, ('eye', 0): 75, ('eye', 1): 75}
PASS 768 exact player positions/yaw/health/keys; all mesh sight line crossings eliminated; max eye step <=45.
FORMAT cue side, rear
Actual reconstructed mesh triangles 354
base mesh segment hits 63 {('side', 0): 14, ('side', 1): 13, ('rear', 0): 21, ('rear', 1): 15} eye broad 78 {('side', 0): 20, ('side', 1): 19, ('rear', 0): 20, ('rear', 1): 19} max step {('side', 0): 27, ('side', 1): 19, ('rear', 0): 27, ('rear', 1): 19} steps >150 {} blocked {('side', 0): 0, ('side', 1): 0, ('rear', 0): 0, ('rear', 1): 0}
candidate mesh segment hits 0 {} eye broad 0 {} max step {('side', 0): 27, ('side', 1): 19, ('rear', 0): 27, ('rear', 1): 19} steps >150 {} blocked {('side', 0): 53, ('side', 1): 49, ('rear', 0): 53, ('rear', 1): 49}
PASS 512 exact player positions/yaw/health/keys; all mesh sight line crossings eliminated; max eye step <=45.
322 full-route views; 0 changed: []
PASS all unrelated and ordinary route frames byte-exact.
PASS 242 native full-route controls; 322 byte-exact ordinary views; 120 actual orbit views.
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK bone 0 57012 130
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK bone 1 55848 130
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK bank 0 56724 130
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK bank 1 56724 130
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK eye 0 56812 130
malice-ps1-v282-skull-camera3/build/skull-v282-cue/trace.log:SKULLPEAK eye 1 56872 130
malice-ps1-v282-skull-camera3/build/skullside-v282-cue/trace.log:SKULLPEAK side 0 59176 130
malice-ps1-v282-skull-camera3/build/skullside-v282-cue/trace.log:SKULLPEAK side 1 54316 130
malice-ps1-v282-skull-camera3/build/skullside-v282-cue/trace.log:SKULLPEAK rear 0 72520 130
malice-ps1-v282-skull-camera3/build/skullside-v282-cue/trace.log:SKULLPEAK rear 1 63680 130
PASS STRESS seed 123456789 14 area entries incl re-entry, 18836 actual updates, 61182 requested VBlanks, 18848 video frames, peakbytes 70712 maxpoly 1654 no GPU errors or watchdog timeout
PASS exe exact
PASS bin exact
PASS cue exact
PASS selected candidate: 349 actual mesh intersections and 110 broad camera-eye occupancy states reduced to zero per format; maximum inter-update eye movement unchanged (41 units).
                0x801f5864                        _end = .
Linked geometric gap 42908 bytes, not runtime RAM; disc 839 sectors.


See [evidence notes](skull-camera-v282.md).

## v0.283 — Alice: distinct lower iris reflection and tapered lower eyelash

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


See [evidence notes](alice-eye-reflection-v283.md).

## v0.284 — Alice: eye placement and coherent three-stage eyelid alignment

Supplied PS1 C730.0 and C730.2 show closer eye placement relative to visible iris height than our v0.283 three-quarter views. We considered four actual native material variants: one and two texels inward, with and without moving the warm periocular shadow. The selected fourth variant moves the existing independently authored eye cores two atlas texels toward the nose in open, intermediate and fully closed states. The surrounding skin is filled locally using the existing gradient; green iris and dark closed-lash core words, count, exact color and height preserved. This avoids changing the face geometry, animation timing, or letting the eyes slide between positions as the blink progresses. A source comparison uses supplied footage crops at two roughly corresponding three-quarter views. Distance between selected green core centroids normalized by mean green core height is 1.017 and 1.209 in C730.0/730.2, vs 1.433/1.505 in v0.283 and 1.238/1.264 in the selected variant. Sum of two local absolute spacing differences: 0.713→0.277. The one-texel variants give 0.479. The relative eye width ratio is not exactly matched (first sample moves farther from observed ratio, second nearer). Camera yaw, tilt, source resolution and lighting differ, so this is not an exact source match or global fidelity percentage. No source pixels or original UVs are copied.

day_alice_face left 47 core texels translated exactly 2 toward nose; RGB555 values/height preserved
day_alice_face right 45 core texels translated exactly 2 toward nose; RGB555 values/height preserved
PASS day_alice_face 502 local words, exact independent marker support
day_alice_blink left 22 core texels translated exactly 2 toward nose; RGB555 values/height preserved
day_alice_blink right 22 core texels translated exactly 2 toward nose; RGB555 values/height preserved
PASS day_alice_blink 88 local words, exact independent marker support
day_alice_half_lid left 42 core texels translated exactly 2 toward nose; RGB555 values/height preserved
day_alice_half_lid right 37 core texels translated exactly 2 toward nose; RGB555 values/height preserved
PASS day_alice_half_lid 250 local words, exact independent marker support
PASS bat words exact; 502 open + 88 closed + 250 intermediate local RGB555 words modified; strip FNV-1a d90742e6
PASS full 252 actual native records equal
PASS full 322 views / format; 83 changed; 10011 pixels all within actual eye marker union; EXE / CUE exact
PASS phase 450 actual native records equal
PASS phase 448 views / format; 333 changed; 58411 pixels all within actual eye marker union; EXE / CUE exact
PASS 69 closed-phase views shifted consistently, frame timing identical
PASS exe: two actual 2048-word strip readbacks, both neighboring rectangles 6144 words exact, 4096 open and 4096 closed words exact per readback
PASS cue: two actual 2048-word strip readbacks, both neighboring rectangles 6144 words exact, 4096 open and 4096 closed words exact per readback
exe PASS actual endurance state exact; last record: PASS STRESS seed 123456789 14 area entries incl re-entry, 18836 actual updates, 61182 requested VBlanks, 18848 video frames, peakbytes 70712 maxpoly 1654 no GPU errors or watchdog timeout
cue PASS actual endurance state exact; last record: PASS STRESS seed 123456789 14 area entries incl re-entry, 18836 actual updates, 61182 requested VBlanks, 18848 video frames, peakbytes 70712 maxpoly 1654 no GPU errors or watchdog timeout

c730.0.png source spacing 1.017, green-width ratio 0.800
variant 0 native angle 17: spacing 1.433, width ratio 0.778, local absolute spacing difference 0.417
variant 1 native angle 17: spacing 1.366, width ratio 0.889, local absolute spacing difference 0.350
variant 2 native angle 17: spacing 1.238, width ratio 0.900, local absolute spacing difference 0.222
variant 3 native angle 17: spacing 1.366, width ratio 0.889, local absolute spacing difference 0.350
variant 4 native angle 17: spacing 1.238, width ratio 0.900, local absolute spacing difference 0.222
c730.2.png source spacing 1.209, green-width ratio 0.556
variant 0 native angle 18: spacing 1.505, width ratio 0.400, local absolute spacing difference 0.297
variant 1 native angle 18: spacing 1.338, width ratio 0.455, local absolute spacing difference 0.130
variant 2 native angle 18: spacing 1.264, width ratio 0.455, local absolute spacing difference 0.055
variant 3 native angle 18: spacing 1.338, width ratio 0.455, local absolute spacing difference 0.130
variant 4 native angle 18: spacing 1.264, width ratio 0.455, local absolute spacing difference 0.055
sum of two local absolute spacing differences 0.713,0.479,0.277,0.479,0.277
PASS selected variant improves both sampled spacing comparisons; source/camera angle differences remain.


See [evidence notes](alice-eye-spacing-v284.md).
