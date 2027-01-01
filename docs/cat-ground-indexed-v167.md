# v0.167 — Lossless feline atlas and reproducible native disc

Two existing feline ground atlases now use lossless indexed RGB555 data and short upload strips instead of raw static RGB555 arrays. Their 98,304 original colour words remain individually exact (65,536 + 32,768); the combined raw asset storage falls from 196,608 to 98,548 bytes. A new diagnostic-only guest reads back both GPU atlases after each of two actual feline reloads per disc format and compares every individual word against the corresponding source. Zero mismatches; identical FNV32 d812dcc5. No new staging buffer is allocated by the strip upload. This is native memory engineering, not a graphics redesign or a change to the original source material.

Both native formats pass all 240 controls, all six bird timing and position records, 14 menu/restore images, 98 feline/pond captures plus 146 lunar camera/benchmark captures, 2,048 camera/packet records and four actual benchmark lines. All 320 complete controller-suite screenshots remain byte-identical across baseline and both native formats. The feline transition takes three additional VBlanks (3 to 6, about 50 ms), while the gameplay states remain exact.

The verified static geometric gap from highest allocated ELF address to disc stack changes from 36,540 to 134,396 bytes (+97,856 bytes, approximately 95.6 KiB). This is not a measurement of runtime free RAM or a guarantee of stack usage.

The disc build now stages private input copies, applies the fixed volume and file timestamps used for reproducibility, and calls mkpsxiso on those copies without changing original input files or their timestamps. A separately built executable, BIN and CUE are byte-identical across different source modification times and timezones, with zero changed metadata sectors. Earlier preserved builds remain unchanged. The additional native RAM headroom supports subsequent models and textures. Tested in PCSX-ReARMed HLE, not physical PS1.

Reproduce with `tools/pack_cat_ground_lossless.py`, `tools/test_cat_ground_vram.sh` and `tests/check_cat_ground_indexed_v167.py`. [Proof](../verification/test-cat-ground-indexed-v167.log).
