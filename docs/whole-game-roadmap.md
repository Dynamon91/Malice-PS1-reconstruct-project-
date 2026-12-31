# Malice PS1 — whole reconstruction checklist

Scope: preserve the *more recent PS1 prototype's* observed art direction,
UI, movement, camera, cutscenes, puzzles, objects, models, audio (only
authorized or original replacement material) and gameplay. Do not mix
early-build content by default or invent unseen material as recovered fact.
Give credit to the original Argonaut PS1 team. Only the available recorded
excerpts can be used to establish factual fidelity. No original ROM/source.

## Primary later PS1 source C documented areas (build number unverified)
| Area (6/Level1) | Observed location | Status, v0.47 |
|---|---|---|
| 1 | Forest, red wing-like silhouette and orb | Partial playable native recreation; six tutorial pages, scroll/steering, delayed leap, knockdown and double-tap recovery; extended local forest with fire arches, stumps, Danger signs, gold/heart shapes, striated tunnel and observed Continue/replay; exact original map/physics and fidelity pending |
| 2 | Cat woods, witch, nest, lily pond | Partial playable native recreation; refined cat rig; exact physics, full route, ingredients, creatures and visuals pending |
| 5 | Bright cliffs, hut, bat tutorial, floating islands | Shore, carrier ride, three tested islets/local key, branch/nest effect, mound, bone and skull route with two observed pickups; initial hut/riddle cinematic approximation, red cap ascent and third observed key; higher island route, combat, three tall nests/local keys, full three-head ascent and seventh observed key at orange entrance; refined Alice normal model and Bat, optional meadow opponent and health gauge approximation, unknown destination and exact creature trigger pending |
| 7 | Sandy clearing, ramps, purple protuberances | Partial playable native recreation; dark slope, ochre clearing, three local rock platforms, gold effects, violet ramp and orange-green plant; later clearing with additional mossy rocks, provisional gold contacts, footprint-like marks, white bulb and yellow light, pale wall and purple shelf; exact topology and fidelity pending |
| 9 | Fiery interior | Partial playable native recreation; warm sloping walls, maroon ground, circular ring, violet growth, gold sparks, red chamber and raised shelf; 5/5 to 4/5 provisional trigger; later dark chamber and provisional HUD sequence to 3/5 then 0/5 with sustained movement, pale puff, green leaf form, triangular shelf and large red pad; later narrow passage, 0/5 to 1/5 with provisional trigger, return to red pad, yellow aperture, black and local replay of observed interior return; intervening exterior connection and exact topology unknown |
| 13 | Dark forest, pillars, escort | Partial playable native recreation; dark foliage, teal root, carved blue pillars and four local tiers, winged form and visible escort request; gap jump/recovery, later blue-walled clearing, three gold contacts, flying form with provisional Bat reaction and 5/5 to 4/5, pink blooms and stone threshold; blue carved passage, brighter green terraces with gold and slender blue stalk, provisional lower route and return jump; final luminous angular form, lower/upper ledges, crooked violet-cap stalk, explicit development black/selector return; enemy/reward semantics and exact topology pending |
| 15 | Moonlike introduction and corridors | Partial playable native recreation; eclipse, first stone passage, illuminated chamber, provisional luminous hazard with 5/5→4/5, dark extension and gold-object flare, mossy ledges with two provisional jump gaps, torch-lit ruins and return to masonry corridor; gold/purple object chamber, observed 4/5 to 0/5 and fade; exact map, geometry and enemy/object semantics pending |
Other selectors without confirmed footage remain unverified. Seven area
codes are not proof of total game size. No percentage of the whole game can
honestly be measured from these files.

## Cross-area work
- Title/selector/Continue: V2 attract cycle and estimated 16-keyframe route (v0.13); partial native UI; exact demo sequence, menu completeness, fonts,
  transitions, results/health/keys/crystals and inventory pending.
- Human Alice: partial A/B appearance and controls; later-build model,
  v0.40 beveled Bat head and stamped/olive RGB555 material refined from C; further character proportions, animation, movement and camera validation pending.
- Cat Alice: native articulated visual approximation (v0.11);
  movement/animations, combat semantics, water and interactions remain approximate.
- All enemies/NPCs, effects, collectibles, geometry, textures, lighting,
  event order, puzzles and camera behavior: reconstruct from C where shown.
- Sound: no protected music fetched or recreated; retain silence until
  authorized material or original replacements selected. Ten source AAC tracks inventoried; cue attribution not yet verified (v0.19).
- Integration: 17 dialogue pages losslessly compressed (v0.18); four additional texture arrays losslessly compressed (v0.33, 42,176 net static bytes in isolated v0.32 comparison). Combined v0.39 static headroom about 282.6 KiB below 2 MiB before heap/stack. Asset streaming, runtime high-water and real PS1 hardware validation pending.
- Unseen content: clearly distinguish confirmed context, hypotheses and unknown details. Original PS1 story/quest clues: docs/plot-ps1-source-notes.md.


## Next accuracy pass

All seven documented selector codes have initial playable motif studies.
This is not a recovered complete original map or an original-game progress
percentage. The next iterations should prioritize reference-calibrated
character and Bat proportions/animation, area-specific contour and camera
matching with held-out views, texture and lighting/material refinement,
and visible interaction/quest mechanics. Preserve the existing playable
baseline and regression checks. Original unknown connections, unrecorded
content and audio remain separate from documented fidelity.

### v0.40 fidelity pass
Bat shape and materials refined from C; 237 checks per format, 7 new rendered/asset checks. Static end 0x801b94e4 (~282.8 KiB before heap/stack). All seven area studies remain partial.

### v0.41 fidelity pass
C normal-form head and hair silhouette refined with six-ring compact swept red locks; exact face maps and all other player mechanics unchanged. Three additional native silhouette checks. Static end 0x801b9524 (~282.7 KiB before heap/stack). All seven area studies remain partial.

### v0.42 fidelity pass
C normal-form clothing and shoes refined using 5-ring torso and 5-layer beveled footwear; 238 controller tests per format, 4 clothing checks, and full side-sway sampling retaining earlier thresholds. Face and body animation details pending. Static end 0x801b9d14 (~280.7 KiB before heap/stack). All seven area studies remain partial.

### v0.43 fidelity pass
C face fringe, iris, cheeks, eyelid maps refined from PS1 visual evidence; 239 controller checks per format, 5 expression checks and 14 prior model checks. Geometry and Bat assets unchanged. Static end 0x801b9d14 (~280.7 KiB before heap/stack). All seven area studies remain partial.

### v0.44 visual fidelity correction
User requested closer models and textures before animation. Head rebuilt with eight rings × twelve vertices, integrated curved band and new independently mapped 64x64 RGB555 hair atlas. 239 controller checks per format, 23 model checks. Existing scene and gameplay preserved; remaining profile, garments, hair shape, lighting, environment and original asset accuracy unresolved. Static end 0x801bc2b8 (~271.3 KiB before heap/stack). All seven area studies remain partial.

### v0.45 visual fidelity pass
Close PS1 stills support blue toes, raised cyan rim and pale sole; independent RGB555 fabric/boot atlas and refined pale sleeves, two native three-quarter views. 240 controller checks per format and 27 model checks. Static end 0x801bec68 (~260.9 KiB before heap/stack). More visual fidelity pending.

### v0.46 visual fidelity pass
Angular facial UV arc and sixteen-vertex cranial rings restore lateral iris visibility, sculpted cheek/nose profile. 240 controller checks each format, 30 model checks. Source shape still needs comparative refinement; static end 0x801bed18 (~260.7 KiB before heap/stack).

### v0.47 visual fidelity pass
Swept red locks rebuilt as seven tangent-oriented eight-point rings; higher angular crowns, compact lower tips and narrow gold binding. 240 controller checks per format, 34 model checks; static end 0x801bf1b8 (~259.6 KiB before heap/stack). All seven area studies remain partial.
