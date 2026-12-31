<div align="center">

<img src="docs/images/malice-ps1-logo.png" alt="Malice — original PlayStation title artwork" width="480" />

# Malice PS1 — Reconstruction Project

**An independent, ongoing reconstruction of Argonaut Games’ cancelled original PlayStation prototype**

`PS1 / MIPS R3000A` · `GPU + GTE` · `Work-in-progress v0.83`

[Download](#downloads) · [Coverage](#project-status) · [Build from source](#build-from-source) · [References](#historical-references)

</div>

> **Active work in progress, incomplete reconstruction.** The original PS1 prototype ROM and source have not been made available to this project. This is an independently authored, reference-based native recreation, not a recovered prototype, original ROM dump, decompilation or official Argonaut release.

## About

This preservation-oriented project studies surviving footage and still images of the cancelled **PlayStation 1** edition of *Malice*. It prioritizes the later PS1 evidence (source C, build number not verified), using earlier PS1 footage only as supplementary evidence. It does not import content from the released PS2/Xbox versions.

The goal is to preserve the observed original art direction, models, textures, movement, camera, interface, scenes and gameplay as faithfully as the surviving material permits. Exact original geometry, timing, input bindings and unrecorded connections remain unknown. The recreated code and native builds are actively tested; missing parts are documented rather than presented as recovered facts.

## Downloads

| Build | File |
|---|---|
| v0.83 PS-X EXE | [Download executable](https://raw.githubusercontent.com/Dynamon91/Malice-PS1-reconstruct-project-/main/downloads/v0.83/malice-calibration.exe) |
| v0.83 disc image | [BIN](https://raw.githubusercontent.com/Dynamon91/Malice-PS1-reconstruct-project-/main/downloads/v0.83/malice-calibration.bin) + [CUE](https://raw.githubusercontent.com/Dynamon91/Malice-PS1-reconstruct-project-/main/downloads/v0.83/malice-calibration.cue) |

Place BIN and CUE in the same folder and load the CUE in a compatible PS1 emulator. Alternatively load the PS-X EXE directly if supported. The files are generated homebrew, not the original game. [SHA-256 checksums](downloads/v0.83/SHA256SUMS) · [Previous builds](downloads/).

**Current validation:** 240 controller-driven checks passed for each format under PCSX-ReARMed with its HLE BIOS. [v0.83 pillar proof](verification/test-escort-pillar-v083.log) covers 22 matched controller views, independent column-on/off isolation, and preserved encounter state and update budget. [Regression log](verification/test-v083-regressions.log) preserves the earlier verified milestones through v0.82. [Clean build comparison](verification/verify-v083-build.log) confirms byte-identical EXE/CUE and disc data outside generated timestamp metadata.

Real PlayStation hardware validation is still pending.

## Project status

| Recorded selector | Location | Reconstruction status |
|---|---|---|
| 6 / 1 / 1 | Forest, wing-like silhouette and orb | Partial playable native recreation |
| 6 / 1 / 2 | Feline woods, witch, nest, lily pond | Partial playable native recreation; refined feline head, body, tail and pond |
| 6 / 1 / 5 | Grassy islands, riddle, Bat, cliffs and nests | Partial playable native recreation; refined local islands/shore/flight |
| 6 / 1 / 7 | Sandy clearing and ramps | Partial playable native recreation |
| 6 / 1 / 9 | Fiery interior | Partial playable native recreation |
| 6 / 1 / 13 | Dark forest, pillars and escort | Partial playable native recreation; both winged forms and blue pillar material refined; threshold and clearings next |
| 6 / 1 / 15 | Eclipse and stone corridors | Partial playable native recreation |

Seven of seven **documented selector codes** have partial playable studies. This is not a percentage of the original full game. The title and area selector are cross-area work, not an eighth stage.

**Latest milestone (v0.83):** a separate opaque blue fluted pillar material with dark double collars, retaining the existing geometry and other environment textures. Actual 22 paired controller views isolate 288,460 changes to the columns; the local five-view color distance improves 564→193. The generated header now correctly triggers recompilation. [Evidence notes](docs/escort-pillar-c-v083.md).

**Next:** correct pre-existing side-threshold occlusion and refine the local carved stone border, clearings and environment against later PS1 evidence. The exact original map and quest outcomes remain unknown.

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

The current native binary is built using [PSn00bSDK v0.24](https://github.com/Lameguy64/PSn00bSDK/releases/tag/v0.24), with MIPS GCC 12.3, `elf2x` and `mkpsxiso`.

```bash
bash tools/bootstrap.sh
make
make disc
python3 tests/check_dialog_rle.py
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
