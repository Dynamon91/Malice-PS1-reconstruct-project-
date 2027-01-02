<div align="center">

<img src="docs/images/malice-ps1-logo.png" alt="Malice — original PlayStation title artwork" width="480" />

# Malice PS1 — Reconstruction Project

**An independent, ongoing reconstruction of Argonaut Games’ cancelled original PlayStation prototype**

`PS1 / MIPS R3000A` · `GPU + GTE` · `Work-in-progress v0.284`

[Download](#downloads) · [Coverage](#project-status) · [Build from source](#build-from-source) · [References](#historical-references)

</div>

> **Active work in progress, incomplete reconstruction.** The original PS1 prototype ROM and source have not been made available to this project. This is an independently authored, reference-based native recreation, not a recovered prototype, original ROM dump, decompilation or official Argonaut release.

## About

This preservation-oriented project studies surviving footage and still images of the cancelled **PlayStation 1** edition of *Malice*. It prioritizes the later PS1 evidence (source C, build number not verified), using earlier PS1 footage only as supplementary evidence. It does not import content from the released PS2/Xbox versions.

The goal is to preserve the observed original art direction, models, textures, movement, camera, interface, scenes and gameplay as faithfully as the surviving material permits. Exact original geometry, timing, input bindings and unrecorded connections remain unknown. The recreated code and native builds are actively tested; missing parts are documented rather than presented as recovered facts.

## Downloads

| Build | File |
|---|---|
| v0.284 PS-X EXE | [Download executable](https://raw.githubusercontent.com/Dynamon91/Malice-PS1-reconstruct-project-/main/downloads/v0.284/malice-calibration.exe) |
| v0.284 disc image | [BIN](https://raw.githubusercontent.com/Dynamon91/Malice-PS1-reconstruct-project-/main/downloads/v0.284/malice-calibration.bin) + [CUE](https://raw.githubusercontent.com/Dynamon91/Malice-PS1-reconstruct-project-/main/downloads/v0.284/malice-calibration.cue) |

Place BIN and CUE in the same folder and load the CUE in a compatible PS1 emulator. Alternatively load the PS-X EXE directly if supported. The files are generated homebrew, not the original game. [SHA-256 checksums](downloads/v0.284/SHA256SUMS) · [Previous builds](downloads/).

### First play

1. Open the CUE with its BIN in the same folder and press **Cross** on the title screen.
2. In the reconstruction selector, use Up/Down to select a row and Left/Right to set **Subcontinent 6 / Level 1** (not Intro 1), then choose an Area.
3. Highlight the bottom **Return** row and press Cross to launch. Choose Area 2 for immediate cat movement or Area 15 to explore the lunar ruins. The default cold-boot tuple is unsupported until changed.

Area 15 starts with an intentional eclipse introduction: about 22 seconds at 60 Hz, including nearly 8 seconds of black before control returns. Area 5 has an introductory riddle with movement locked for about 17 seconds at 60 Hz. These are timings of the reconstruction, not recovered original timings. Select + Start returns to the title on these routes.

**Inspect Alice’s face:** select Area 6 / 1 / 5, let the introductory riddle finish and advance the three revealed tutorial pages with Cross. At the stationary starting point, tap Select to zoom and hold R1 until the face is visible. See the [open-eye and partial-lid evidence](docs/alice-eye-silhouette-v236.md) and [secondary iris reflection](docs/alice-eye-reflection-v283.md) and [eye spacing](docs/alice-eye-spacing-v284.md).

**Current validation:** 242 native full-route controls, 770 native route/phase views per format; 18,836 actual endurance updates. [Eye spacing proof](verification/test-eye-spacing-v284.log). [Clean build](verification/verify-v284-build.log) confirms reproducible EXE/BIN/CUE.

Real PlayStation hardware validation is still pending. A separate [independent emulator smoke](docs/independent-core-smoke.md) remains unresolved with Beetle PSX/OpenBIOS; regular test results refer to PCSX-ReARMed.

## Project status

| Recorded selector | Location | Reconstruction status |
|---|---|---|
| 6 / 1 / 1 | Forest, wing-like silhouette and orb | Partial playable native recreation; refined rider appendages, deep crimson hair, dark headband, sculpted pale lower crescent, side wisps, pale root bindings and local illumination, bark and forest floor materials, sculpted trunks and roots, round luminous orb and separate leading form with animated amber crest and a longer curved golden visual connection with raised and proportioned leading crest, refined wide stance, dark legs and sculpted red-brown boots, fitted cropped vest, pale waist, slender articulated arms and red gloves; corrected side-tree collision with tapered steering support; refined six tutorial pages and late tunnel geometry/material/flame opening/illumination, golden ground motif red heart and warning signs, outdoor flame arches and stumps; lossless atlas memory optimization and late exterior green lighting, golden bark material and side branch, source-guided tutorial sweep/fold cadence with blended transition to the preserved airborne appendage animation, closed folded red-gold shell geometry, independently refined crimson/gold material and red rider lighting and bent green-crowned stalk and gold crystals |
| 6 / 1 / 2 | Feline woods, witch, nest, lily pond | Partial playable native recreation; refined feline head and elongated green eyes, body, elongated curved brush silhouette and pond; corrected unsupported floor movement and stationary blocked gait; witch silhouette and hands refined; corrected witch-house side collision; both ground atlases now losslessly indexed |
| 6 / 1 / 5 | Grassy islands, riddle, Bat, cliffs and nests | Partial playable native recreation; refined local islands/shore/flight and muted emerald terrain and late folded leaf clumps; flared opponent mallet with integrated cross, tapered opponent shell with elongated sockets and blue-rim cap; revised human Alice, elongated green eyes, pale angular hands and cuffs, compact ponytails and separated forehead locks, olive Bat shaft and silver relief, boots, riddle speaker skull, robe, collar and upright form, hut and flanking scenic cliffs |
| 6 / 1 / 7 | Sandy clearing and ramps | Partial playable native recreation; sculpted orange-green plant and early ochre floor/shadows and layered rocks, bark, late floor lighting and flank refined; solid flared trunk bases and corrected blocked gait/footprints; lossless texture memory optimization |
| 6 / 1 / 9 | Fiery interior | Partial playable native recreation; corridor materials, boundary, rings, wedge, scenic forms and lighting refined |
| 6 / 1 / 13 | Dark forest, pillars and escort | Partial playable native recreation; winged forms, pillars, threshold, root, late renderer, slate/masonry, clearing material, luminous form, magenta flowers and blue stalk, violet plant, organic arch and final trunks refined |
| 6 / 1 / 15 | Eclipse and stone corridors | Partial playable native recreation; celestial relief/corona, cloud forms, broad masonry, carved relief and local illumination; corrected obstructed corridor camera; lossless texture memory optimized |

Seven of seven **documented selector codes** have partial playable studies. This is not a percentage of the original full game. The title and area selector are cross-area work, not an eighth stage.

**Reference audio:** [Unofficial offline jukebox](audio/jukebox/README.md), kept separate from the playable build. Four candidate effects and one unattributed montage excerpt are preserved as supplied reference audio, not an official soundtrack. To listen offline, extract the full project ZIP or repository and open `audio/jukebox/index.html` in your browser, keeping its adjacent audio files in place.

**Latest milestone (v0.284, Alice):** Closer eye placement with exact two-texel inward alignment across all three eyelid states; RGB555 iris and closed-lash colors preserved. [Evidence notes](docs/alice-eye-spacing-v284.md).

**Next:** verify blocked movement in other areas and collision behavior, and continue evidence-guided character, scene and interface refinement. The reconstruction remains partial. Exact original models, assets and unrecorded scenes are unknown.

The [coverage roadmap](docs/whole-game-roadmap.md) distinguishes recreated features, remaining evidence-guided work and undocumented details. The [full build history](docs/BUILD_HISTORY.md) retains earlier detail and milestone evidence.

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

Use GNU Make 4.3 or later; [incremental build and BIN/CUE reliability](docs/build-graph-v118.md) is verified.

The current native binary is built using [PSn00bSDK v0.24](https://github.com/Lameguy64/PSn00bSDK/releases/tag/v0.24), with MIPS GCC 12.3, `elf2x` and `mkpsxiso`.

```bash
bash tools/bootstrap.sh
make
make disc
python3 tests/check_dialog_rle.py
python3 tests/check_verification_guards.py
```

Set `SDK=/path/to/PSn00bSDK-0.24-Linux` when you already have the SDK. Checked-in generated RGB555 assets allow compilation without source footage. Some research/generation scripts require private reference captures.

To run the controller test harness, provide the PCSX-ReARMed libretro core and its matching `libretro.h` locally as documented in the [development history](docs/BUILD_HISTORY.md).

## Historical references

- [PlayStation Museum — Malice](https://www.playstationmuseum.com/malice.html)
- [Recorded selector-to-area evidence](docs/video03-area-evidence.csv)
- [PS1 story and quest clues](docs/plot-ps1-source-notes.md)
- [Current reference index](docs/SOURCE_INDEX.md)
- [Historical initial catalogue](docs/REFERENCE.md)

## Credits and disclaimer

Original *Malice* concept, characters and PlayStation prototype belong to their original creators and rights holders. This independent preservation-oriented recreation credits the Argonaut Games team and is not affiliated with or endorsed by them. The historical title artwork above is a visual reference only; the original assets, BIOS, recordings and unreleased ROM are not included. Unrecorded music and sound are not reconstructed from external protected works.
