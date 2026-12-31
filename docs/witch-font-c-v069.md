# Milestone v0.69 — independent storybook dialogue lettering (C, 6/1/2)

Scope: text appearance only, not a reconstruction of the original font file or
additional script. Later PS1 footage C is the primary reference; its exact build
number is not established. C330, C350 and C370 show tall, thin, irregular
storybook letter forms, curved vertical strokes, pale highlights shading into
blue and circular PlayStation button badges. No original font/texture pixels
have been copied into assets.

## Native reconstruction

- Independently authored pen-stroke paths for 50 letters, numerals and
  punctuation, plus independently drawn Cross, Circle and Square badges.
  Fourfold coverage sampling creates a 16–18-pixel-tall native glyph with
  a warm pale highlight and blue lower shading. See `tools/make_witch_font.py`.
- All 12 existing dialogue textures retain their original text and page breaks,
  256×56 RGB555 layout, transparent zero word, lossless RLE and same VRAM slot.
  The caption quad moves down 5 pixels; its width, reveal speed and prompt,
  panel blend, camera, environment, animation and controller logic are unchanged.
- Line-specific tracking on the four directly measured source lines matches
  their local widths without stretching/raster-copying source glyphs. Other
  lines use the authored natural widths; no clipping or omitted letters.
  Actual source timing and unknown line timings remain estimates.

## Local measurements

At 320×240 equivalent, selected pale/blue pixel threshold masks in the supplied
C footage give the following horizontal extents. Native authoring measured
bright RGB555 glyph extent for the corresponding lines, not background pixels.
Source compression/occlusion and selection affect these estimates.

| Source | Selected line | Source width | v0.68 | v0.69 | Bright glyph height, old → new |
|---|---|---:|---:|---:|---:|
| C330 | Greeting | 190 | 165 | 189 | 10 → 16 |
| C350 | Ingredients, first line | 120 | 99 | 119 | 13 → 16 |
| C350 | Ingredients, second line | 138 | 120 | 141 | 10 → 18 |
| C370 | Square tutorial | 252 | 197 | 248 | 12 → 16 |

Combined absolute width error: 119 → 9 pixels across these four selected
lines only. This is not a full-game or original-font similarity percentage.
C370 shows a partially revealed line lower in the panel than the current
two-line page; exact source vertical layout/reveal state is unresolved.

## Verification

- Independently regenerate all 24 arrays. All 12 non-dialogue textures are
  byte-identical to v0.68, including the cat face (the existing face generator
  used leading-space serialization, retained in the unified generator).
- Decode all old and new RGB555 pages with the actual shared C decoder;
  retain historical v0.17 hashes on the archived v0.68 sources, with a
  separate v0.69 hash manifest for the intentional font replacement.
- Actual controller-driven captures of all 12 pages, partial reveal and
  full prompt, paired with v0.68 at the same state and scene phase: 68,186
  changed pixels per format, confined to x25..280, y155..215. All 15 logged
  state records match, all 14 native views match between EXE and CUE.
- The previous panel/actor assertions remain executable on the archived
  v0.68 captures. Current gameplay route and camera tests continue unchanged:
  126 non-caption native views and all 14 menu/return views per format are
  pixel-identical; 38 conversation/idle/lateral captures differ only within
  the caption bounds. All 240 controller checks per format pass. The 300/600
  witch and 150/600 daylight benchmarks and exact bird timing remain.

The new graphical pages use 11,104 additional static bytes; the actual nominal
linker gap before the two-MiB RAM boundary is 224,344 bytes (~219 KiB) before
stack and heap. Independent EXE/CUE rebuilds match exactly; all 773 disc sectors
match outside timestamp metadata and associated EDC/ECC in sectors 16/22.

The former ordinary bold serif is replaced by a closer visual interpretation,
not the original proprietary typography. Original prototype ROM, original
font metrics and complete script remain unavailable. Emulator-only validation.
