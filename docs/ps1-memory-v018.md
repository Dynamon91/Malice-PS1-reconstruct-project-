# v0.18: lossless dialogue compression and RAM headroom

The v0.17 native EXE had text 1,301,332, data 2,164 and BSS 230,116 bytes.
The linker reported _end = 0x801866c0. Against the 2 MiB PS1 upper
cached RAM address 0x80200000, static headroom was 497,984 bytes.

The 12 witch and 5 daylight RGB555 dialog pages are now packed with
16-bit RLE. Original pixel values (including zero transparency) retained.
A packet's low 15 bits specify the length; high bit indicates repeat,
otherwise the packet provides literal words. One 4-byte-aligned 28,672
byte scratch page is reused for every upload, with GPU DrawSync before
decoding and after DMA completion. Invalid streams blank the destination
rather than displaying stale pixels. No change to geometry, rules, or
dialog words; the reveal uses VBlank as before.

| Metric | v0.17 | v0.18 |
| --- | ---: | ---: |
| Raw/stored dialogue words (bytes) | 466,944 | 114,276 |
| ELF text | 1,301,332 | 949,424 |
| ELF data | 2,164 | 2,164 |
| ELF BSS | 230,116 | 258,788 |
| _end | 0x801866c0 | 0x80137810 |
| Static RAM headroom | 497,984 | 821,232 |

Dialogue storage decreased 75.53%; static headroom increased 323,248
bytes (315.67 KiB), from 486.31 to 801.98 KiB. This is not a measurement
of runtime heap/stack high water, and not a physical console test.

Tests: tests/check_dialog_rle.py compiles the very same C decoder used in
the PS1 binary, compares all 17 decoded pages (233,472 RGB555 pixels) to
SHA-256 digests of the v0.17 raw arrays, checks buffer sentinels, rejects
five malformed streams. The two updated generators reproduce their
checked-in headers byte-for-byte. The existing 71 controller tests pass
separately for EXE and BIN/CUE. In CUE screenshot comparison against
v0.17, 105/106 PPMs are byte-identical; the remaining screenshot
day-red-cap differs by 39 pixels (one additional letter during the
time-based reveal). Later fully-revealed day-ride-invite is identical.
No claim of cycle-identical timing. No new areas or music included.

Separate package-source rebuild produces byte-identical EXE. The rebuilt
BIN differs only in sectors 16 and 22 (ISO volume/directory timestamps
and associated sector parity); embedded EXE payload is identical.
