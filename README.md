<div align="center">

<img src="docs/images/malice-ps1-logo.png" alt="Malice — original PlayStation title artwork" width="480" />

# Malice PS1 — Reconstruction Project

**An independent, ongoing reconstruction of Argonaut Games’ cancelled original PlayStation prototype**

`PS1 / MIPS R3000A` · `GPU + GTE` · `Work-in-progress v0.47`

[Download the current test build](#downloads) · [Project status](#project-status) · [Build from source](#build-from-source) · [Historical references](#historical-references)

</div>

> **Active work in progress — incomplete reconstruction.** This is an early development snapshot, not a finished game. The original PS1 prototype ROM has not been made publicly available to this project.

## About

This preservation-oriented recreation studies surviving footage and still images of the cancelled **PlayStation 1** edition of *Malice*. It prioritizes the later PS1 evidence (source C, build number not verified); the earlier PS1 build is used for corroboration only, not merged indiscriminately with it. Until an authentic prototype ROM becomes available, the aim is to use the surviving preserved footage, screenshots, historical accounts and frame-by-frame study to recreate the documented original as faithfully and accurately as possible, including environments, character models, animations, textures, interface, mechanics and story clues. Development is ongoing and each milestone is independently tested.

**This is an unofficial reconstruction, not a recovered prototype, original ROM dump, decompilation, or official Argonaut release.** The original source code and assets have not been recovered. Geometry, controls, timing and connections between incomplete recordings remain estimates where evidence is missing. Later Xbox/PS2 content is not treated as original PS1 evidence. Any proposed connections across cuts or missing footage are explicitly identified as hypotheses, rather than facts about the original game.

## Downloads

| Build | File |
|---|---|
| v0.47 PS-X EXE | [Download executable](https://raw.githubusercontent.com/Dynamon91/Malice-PS1-reconstruct-project-/main/downloads/v0.47/malice-calibration.exe) |
| v0.47 disc image | [BIN](https://raw.githubusercontent.com/Dynamon91/Malice-PS1-reconstruct-project-/main/downloads/v0.47/malice-calibration.bin) + [CUE](https://raw.githubusercontent.com/Dynamon91/Malice-PS1-reconstruct-project-/main/downloads/v0.47/malice-calibration.cue) |

Place BIN and CUE in the same folder and load the CUE in a compatible PS1 emulator. Alternatively load the PS-X EXE directly if supported. The files are generated homebrew, not the original game. [SHA-256 checksums](downloads/v0.47/SHA256SUMS).

**Validation:** 240 controller-driven checks passed for each format under PCSX-ReARMed with its HLE BIOS. Seven additional [Bat material and render checks](verification/test-bat-frames.log) passed. Three additional [hair silhouette checks](verification/test-alice-hair-frames.log) passed. Four additional [clothing and shoe checks](verification/test-alice-clothing-frames.log) passed; side-sway sampling retains the prior hair and Bat material thresholds. Five additional [face and blink checks](verification/test-alice-face-frames.log) passed. Four additional [cranial mesh and textured hair checks](verification/test-alice-head-frames.log) passed. Four additional [clothing and boot material checks](verification/test-alice-materials-frames.log) passed; two new three-quarter views from normal controller input. Three additional [facial profile checks](verification/test-alice-profile-frames.log) passed. Four additional [swept lock and binding checks](verification/test-alice-locks-frames.log) passed. No physical PS1 hardware validation yet. [Previous v0.46 snapshot](downloads/v0.46/) · [v0.45 snapshot](downloads/v0.45/) · [v0.44 snapshot](downloads/v0.44/) · [v0.43 snapshot](downloads/v0.43/) · [v0.42 snapshot](downloads/v0.42/) · [v0.41 snapshot](downloads/v0.41/) · [v0.40 snapshot](downloads/v0.40/) · [v0.39 snapshot](downloads/v0.39/) · [v0.38 snapshot](downloads/v0.38/) · [v0.37 snapshot](downloads/v0.37/) · [v0.36 snapshot](downloads/v0.36/) · [v0.35 snapshot](downloads/v0.35/) · [v0.34 snapshot](downloads/v0.34/) · [v0.33 snapshot](downloads/v0.33/) · [v0.32 snapshot](downloads/v0.32/) · [v0.31 snapshot](downloads/v0.31/) · [v0.30 snapshot](downloads/v0.30/) · [v0.29 snapshot](downloads/v0.29/) · [v0.28 snapshot](downloads/v0.28/) · [v0.27 snapshot](downloads/v0.27/) · [v0.26 snapshot](downloads/v0.26/) · [v0.25 snapshot](downloads/v0.25/) · [v0.24 snapshot](downloads/v0.24/) · [v0.23 snapshot](downloads/v0.23/) · [v0.22 snapshot](downloads/v0.22/) · [v0.21 rollback](downloads/v0.21/). See the [EXE](verification/test-exe.log) and [CUE](verification/test-cue.log) test logs. The [health glyph checks](verification/test-health-glyphs.log) verify three rendered states; [moon chamber health checks](verification/test-moon-health.log) verify five further captures; [final chamber checks](verification/test-moon-final.log) verify six more HUD captures and the fade; [forest tutorial checks](verification/test-wing-frames.log) verify six page states and four health captures; [late forest checks](verification/test-wing-late.log) verify four more health captures, fade and Continue choices; [sand-area checks](verification/test-sand-frames.log) verify eleven further 5/5 HUD captures; [fiery-area checks](verification/test-fire-frames.log) verify 24 captures of 5/5, 4/5, 3/5, 1/5 and 0/5, plus black output; [escort opening checks](verification/test-escort-frames.log) verify 33 captures of 5/5 and 4/5, the rendered three-line request, visible magenta blooms, bright green foliage, black and selector. [Asset RLE validation](verification/asset-rle-tests.log) verifies exact decoded RGB555 bytes.

## Project status

| Recorded selector | Location | Reconstruction status |
|---|---|---|
| 6 / 1 / 1 | Forest, red wing-like silhouette and orb | Partial playable native recreation |
| 6 / 1 / 2 | Cat woods, witch, nest, lily pond | Partial playable native recreation |
| 6 / 1 / 5 | Grassy islands, riddle, Bat tutorial, cliff, nests and orange entrance | Partial playable native recreation |
| 6 / 1 / 7 | Sandy clearing and ramps | Partial playable native recreation |
| 6 / 1 / 9 | Fiery interior | Partial playable native recreation |
| 6 / 1 / 13 | Dark forest, pillars, escort | Partial playable native recreation |
| 6 / 1 / 15 | Eclipse and stone corridors | Partial playable native recreation |

Seven of seven **documented** area codes are partially playable. This is not a percentage of the original full game. The current build includes a native title/selector, an A/B forest study, cat exploration and witch cutaway, riddle intro, tutorial, floating islands, a skull/grass route, three cap platforms, seven local keys through tall nest creatures and the orange octagonal entrance. The v0.23 model refinement added a sculpted normal-form head, articulated hair, refined clothing and a hand-attached wooden Bat with metal collar. The v0.24 local meadow opponent has estimated attacks, damage feedback, dynamic HP gauge and defeat fragments; original combat timing is still unknown. The next destination is unknown. The v0.25 milestone adds a separate native eclipse cutaway followed by the green/gold tiled corridor, carved relief, turn, chain and first chamber in 6/1/15. The v0.26 adds golden/green wall reliefs, a luminous moving hazard and local 5/5 to 4/5 health reaction, a dark passage and a gold object with a flash. The original object identity, map connections, exact geometry and illumination remain uncertain. v0.27 extends the local route with mossy ledges, two provisional jumps, spiral-base pillars, animated torch flames and a short return to the stone passage. The exact original topology remains unverified. v0.28 models the last recorded 6/1/15 chamber: twisted green pillars, eight provisionally placed gold shapes, suspended magenta/gold shape, luminous sweep and the observed 4/5 to 0/5 terminal reaction followed by black. Exact object semantics and the trigger remain estimated; no original ending or next stage is inferred. v0.29 adds the separate 6/1/1 tutorial and initial tethered forest run, six observed instruction pages, provisional horizontal steering, crouch-delay jump, knockdown and double-Cross recovery. v0.30 extends the local 6/1/1 route with fire arches, stumps, warning signs, gold and heart shapes, striated interior and the observed fade to Continue. The 4/5 HUD remains unchanged before black; Yes restarts the tutorial, No returns to selector as a provisional development choice. The original map, identity and trigger remain uncertain. v0.31 opens a distinct native 6/1/7 study, with a dark slope, ochre clearing, independently modeled rock platforms, gold-contact sparks, violet ramp and orange-green plant. Exact topology remains pending. v0.32 extends the local 6/1/7 study with a wider ochre clearing, additional raised rocks, three provisional gold contacts, footprint-like ground marks, smooth shaded lighting around a white bulb, a pale curved wall and a faceted purple shelf near an unidentified dark cavity. The recording subsequently goes black and later shows a system menu and relaunch; there is no inferred original ending or crash cause. v0.33 opens the separate 6/1/9 warm inner corridor with dark maroon route, red wood ring, violet growths, gold contacts and red chamber with a jumpable shelf. The visible 5/5 to 4/5 change is modeled with a provisional local trigger; exact damage cause and topology remain unknown. Four existing RGB555 textures are now losslessly packed, with 42,176 net static bytes saved in an isolated v0.32 comparison. Combined v0.47 static headroom: approximately 259.6 KiB before heap/stack. v0.34 extends the local 6/1/9 study through 4/5 to 3/5 and 0/5, retaining movement and jumps at zero as visible in the recording. It adds a pale puff, violet clusters, green leaf-like shape, raised purple wedge and larger concentric red pad. The damage triggers, placement and original death logic remain unverified; no automatic ending or next map is inferred. v0.35 extends the documented local 6/1/9 study through the narrow golden-lit corridor, rounded violet overhead forms, observed 0/5 to 1/5 display, return to the large pad, yellow polygon and black. The later interior return is presented as a local replay retaining 1/5 followed by observed 0/5. The intervening exterior glimpse is deliberately not implemented as a cross-area connection; the original destination and recovery/damage triggers remain unknown. v0.36 opens the final independently documented selector code 6/1/13 with dark foliage, curved turquoise root, carved blue tiers, a mossy ledge, normal Alice carrying the Bat, pale winged figure and the visible escort request. Four local tier jumps and request acceptance/following are playable; original topology, quest mechanics, enemies, nest and reward are still pending. All seven documented codes now have partial native scenes, not a finished game. v0.37 extends area 13 with a provisional gap recovery, blue-walled clearing, three local gold contacts, two bright winged encounter studies (the first keeps 5/5, the second changes to 4/5), close Bat reaction, pink blooms and a raised stone threshold. The original enemy identity and quest mechanics are not established; no nest delivery or reward is inferred. v0.38 extends area 13 with a blue carved passage, two local rises, brighter green foliage using independent RGB555 texture and vertex lighting, pink blooms, slender blue stalk, gold contact and a provisional lower path with return jump. The 4/5 HUD remains unchanged as observed. v0.39 extends the last recorded 6/1/13 section with an independent luminous angular green form, lower/upper ledges, pink blooms, carved stump, crooked pale stem with violet cap and green arch. Explicit SELECT+START at the local end shows black and returns to the observed area-13 selector; original reason or quest success is not asserted. This completes the initial playable motif pass over the seven documented codes, not the original game. v0.40 begins the fidelity passes: a beveled Bat head, four engraved broad side faces, olive-yellow spiral end and brown grip based on later PS1 reference C. Independent native 64x64 RGB555 material artwork; face/blink textures, VRAM footprint and gameplay unchanged. [Evidence notes](docs/bat-shape-c-v040.md). v0.41 refines the normal-form Alice silhouette from the C footage: six articulated rings for each compact red swept lock, narrower rear and frontal extent, fuller rear scalp, retained blue band and gold ties. The face textures, Bat, body and gameplay remain unchanged. [Evidence notes](docs/alice-hair-c-v041.md). v0.42 refines the normal-form clothing and shoes from later C source views: tapered five-ring torso with pale upper shirt and blue bib/straps, five-layer beveled footwear with blue heel, cyan forward band and pale toe/sole. Hair, head and face textures, Bat, arm/leg joint positions and gameplay remain unchanged. [Evidence notes](docs/alice-clothing-c-v042.md). v0.43 refines the normal-form face from primary C 730s and two PS1-attributed stills: independent RGB555 expression maps, broader red fringe, brighter green irises and closed eyelids, golden pale skin, subtle cheeks. Geometry, Bat textures, gameplay and existing blink timing are preserved. [Evidence notes](docs/alice-face-c-v043.md). v0.44 responds to the need for closer period-authentic models and textures. A new eight-ring twelve-sided cranial mesh, continuous curved headband, eight-vertex swept lock cross sections and native independent RGB555 strand atlas improve the character's rendered detail. The model remains an approximation and needs further visual comparison before the animation pass. [Evidence notes](docs/alice-head-c-v044.md). v0.45 refines period-authentic blue cloth, white sleeves and footwear using independent RGB555 materials. Close PS1 stills support blue toes, raised cyan ankle rim and pale sole rather than the earlier large pale toe panel. Native front/rear three-quarter captures allow more comparable views, but original camera/pose and overall visual fidelity remain unresolved. [Evidence notes](docs/alice-materials-c-v045.md). v0.46 sculpts the normal-form facial profile with sixteen-vertex cranial rings, fuller cheeks and modeled nose ridge. Angular face UVs over a 225-degree arc retain the green iris in side and three-quarter views rather than compressing it into a strip. Existing face/blink maps, body, hair, Bat and local gameplay are unchanged. [Evidence notes](docs/alice-profile-c-v046.md). v0.47 reconstructs the swept lock geometry with seven eight-point rings in a fixed-point 3D tangent frame, higher broad crowns, shorter tips and narrow encircling golden bindings. Texture maps, facial profile, sway, clothing and local gameplay are unchanged. [Evidence notes](docs/alice-locks-c-v047.md). Further evidence-calibrated art, model, animation, lighting, topology and mechanic refinement remains ongoing.

The [roadmap](docs/whole-game-roadmap.md) distinguishes confirmed observations, tentative hypotheses and pending work. [Full development history](docs/BUILD_HISTORY.md) contains detailed controls and milestone notes.

### Controls

- **D-pad**: move / menu navigation
- **Cross**: jump or advance revealed dialogue; select menu item
- **Square / Circle**: local attack/action studies
- **L1 / R1**: orbit camera
- **SELECT**: zoom in gameplay
- **START**: local reset (development behavior)
- **SELECT + START**: return to title
- **Triangle on title/selector**: A/B forest study shortcut

These are reconstruction controls; exact original input bindings are not established.

## Build from source

The current native binary is built using [PSn00bSDK v0.24](https://github.com/Lameguy64/PSn00bSDK/releases/tag/v0.24), with MIPS GCC 12.3, `elf2x` and `mkpsxiso`.

```bash
bash tools/bootstrap.sh
make
make disc
python3 tests/check_dialog_rle.py
```

Set `SDK=/path/to/PSn00bSDK-0.24-Linux` when you already have the SDK. Checked-in generated RGB555 assets allow compilation without source footage. Some research/generation scripts require the original visual references, which are deliberately not distributed.

To run the controller test harness, provide the PCSX-ReARMed libretro core and its matching `libretro.h` locally as documented in [the development history](docs/BUILD_HISTORY.md); `tools/test.sh` exercises both formats. No original retail BIOS is supplied.

## Historical references

- [PlayStation Museum — Malice](https://www.playstationmuseum.com/malice.html)
- [Recorded selector-to-area evidence](docs/video03-area-evidence.csv)
- [PS1 story and quest clues](docs/plot-ps1-source-notes.md)
- [Current reference index](docs/SOURCE_INDEX.md)
- [Historical initial catalogue](docs/REFERENCE.md)

## Credits and disclaimer

The historical title artwork shown above is a visual reference only, not an official endorsement. Original *Malice* concept, characters and PlayStation prototype: Argonaut Games and its original creative team. This fan reconstruction is an independent tribute and is not affiliated with the original developers or rights holders. All rights in the original property remain with their respective owners. The repository excludes raw reference videos, original ROMs, commercial BIOS files and original music. The source and test builds here are explicitly incomplete, reference-based recreation work.
