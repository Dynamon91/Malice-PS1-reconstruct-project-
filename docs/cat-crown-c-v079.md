# C 6/1/2 — Feline lateral crown and red outer-ear markings (v0.79)

## Evidence and bounds

C461.00 shows three separated dark markings across the red side of
the feline head above the pale cheek. C460.75/462.00 and J32/J34
provide corroborating profile and rear-fold views; the later PS1
footage C remains primary. Original textures, exact camera and
hidden mesh surfaces are unavailable.

## Implementation

- Independent 64×32 RGB555 texture, losslessly packed into 365
  words. Four existing triangles on the two upper lateral crown
  sectors receive two side strips of red with tapered dark bars.
- Ten existing red outer-ear triangles (five per ear) receive a
  neutral modulating texture and retain their previous per-face red
  tint. The front rim, pale inner ears, ear bases, central red rear,
  green eyes, cheek lobes, all original vertices, winding, triangle
  order, cached transforms and gameplay are preserved.
- The new 64×32 rectangle occupies x960,y128 in cat-mode VRAM; it is
  reloaded on every cat entry. The day scene still reloads its health
  texture into the shared area when entered. Real cat→day→cat replay
  verifies that the rendered feline material is restored.
- Candidate A applied the material to the lateral crown only, but the
  existing outer ear folds obscured most of it. Candidate B extends
  the source-observed red outer-fold marks without touching the
  inner pale surfaces. Independent old F3 and new FT3 native masks
  isolate the exact converted triangles.

No reference pixels or later-console designs are used in native art.

## Verification

- 2,048 guarded RGB555 words decoded by the actual C RLE routine;
  SHA-256 bb16013ed6fa5d2c528c7749e6c57e1361483a563c706f17e98061076c3dfcc4.
  The independent generator exactly reproduces the header, and seven
  control columns each contain three distinct dark bands.
- 143 actual paired native controller poses per format: 8 orbit,
  52 camera/action, 46 rear/side pond poses, 10 crystal-route,
  5 shoreline crossing, 10 pad walk-off and 12 cap views.
  10,016 changed visible pixels are confined to the union of actual
  old/new converted-facet GPU masks; 131 changed views, 12 exact.
  EXE and CUE match; all green masks and simulation fields exact.
  The explicit packet-count comparison records one orbit and 15
  camera/action changes of only one or two packets, including three
  old diagnostic-only one-packet variations; all other sampled packet
  counts match. No pixels outside the target facets change.
- C461.00 selected red-side crop x219–230/y270–286 contains three
  separated dark components 12/15/20 pixels (plus two small edge
  fragments). Native selected upper-ear regions show three distinct
  marks instead of none on both side orbits: component sizes 3/7/16
  and 3/3/14 pixels. This is a local motif count, not a reconstruction
  accuracy score or a match to the unknown original camera.
- Real cat→day→cat replay restores pixel-identical before/after
  images and exact state trace; normal forest replay remains exact.
  Menu route cat entry 77 converted-facet pixels change, other 41
  non-cat day/menu views exact. All 240 control checks per format pass;
  witch 300/600 updates (max 1287 packets), pond 300/600 (max 934),
  daylight 150/600 (max 1437), prior bird timing retained; zero overflow.
- Clean independent EXE and CUE byte-identical; 780 disc sectors
  match apart from timestamp/derived EDC/ECC data in sectors 16/22.
  Linker end 0x801cf524, nominal 199,388-byte gap to 2 MiB.
