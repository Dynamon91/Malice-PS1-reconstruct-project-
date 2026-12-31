# Lossless menu atlas storage, v0.68

The checked-in menu atlas contains 65,536 16-bit VRAM words
(256×256, 131,072 bytes). This is the existing art, not a graphics
redesign. In v0.68 it is encoded using the project's existing
bounded RLE format in five full-width strips, rows 56/56/56/56/32:
4,483 / 5,728 / 5,508 / 5,682 / 4,039 packed words, total 50,880
bytes. The encoded payload saves 80,192 bytes.

The native menu loader uploads the strips at x640, y256/312/368/
424/480 with the original 256-wide UV layout. Each fits the old
14,336-word, 28,672-byte aligned staging surface. The shared
decoder and DrawSync before/after each DMA are unchanged, and
the title world's separate x896 upload is untouched. No additional
full atlas buffer exists. The forest restoration remains a raw
transfer in this intentionally one-atlas milestone.

The actual C decoder, not a separate speculative decoder,
regenerates all 65,536 original words exactly (including bit 15).
Per-strip guard words remain intact, the target covers every
row 256–511 exactly once, and all UI UV macros match the old
header. Decoded SHA256:
`148b0c7603196978efb856f893c4488230783059b673738e2137be351e69834e`.

A separate native diagnostic uses the SDK's GPU StoreImage
readback to hash all 65,536 actual VRAM words after upload.
The exact FNV32 b2ec946d matches the original source words on
cold boot and on A, daylight and cat return to title, for both
EXE and BIN/CUE. Continue→title leaves the same fourth upload
intact. This instrumented diagnostic is not the release binary.

A second native controller harness compares 14 transitions and
14 visible frames per format against the verified v0.67 binary.
Thirteen of fourteen captured views are pixel-identical
(selector, unavailable, cat/day/A and matched title returns).
The cold animated title frame is sampled at elapsed 126 vs 127
VBlanks, rather than the same animation phase; the GPU atlas
readback proves its art is unchanged. All 14 current views
match EXE/CUE exactly. Cold startup to trace-frame 10 costs
33 instead of 31 VBlanks; three title reloads each add one
VBlank before submitted state, the following completed frame
and other transitions remain identical. These measured load
costs are explicitly accounted for, not described as an
unchanged startup time.

Actual linker map: static end 0x801da138→0x801c6848,
a net 80,112-byte (78.23 KiB) reduction including descriptors
and loader code. The nominal gap to 0x80200000 rises from
155,336 to 235,448 bytes (151.70→229.93 KiB), before stack/heap.
PS-X EXE decreases by 79,872 bytes; disc by 39 sectors
(91,728 bytes). This is not a measurement of free heap, nor an
assertion about physical PS1 hardware.

All 240 controller-route checks per format pass; later scene
performance and existing native source images are preserved
where the phase matches. This reserve supports the following
font, environment and animation fidelity passes. Forest and
cat ground strip packing remain optional separate milestones;
no art is removed or downgraded in this change.

Diagnostic EXE SHA256:
`9c08670f38c56ae6b5e89ed98771abb8a51098a92dffbf91dd9fadcfcbfb483b`.

Final preservation audit: all native source files are byte-identical
to v0.67 except the two menu serialization files. Per format,
164 actual gameplay, cat/forest, daylight horizon/flight, witch
dialogue/actor, idle and lateral entry captures are pixel-identical
to v0.67 (328 matched images total). The witch retains 300/600 and
daylight 150/600 updates with zero overflows; both formats retain
the exact 232-VBlank/45-update bird approach. All historical and
current regression checks pass. Clean rebuild EXE/CUE identical;
768-sector BIN differences confined to timestamp metadata at
sectors 16 and 22 and dependent EDC/ECC.
