# v0.127 — lossless wing atlas optimization

The existing wing-forest RGB555 atlas now uses two exact 8-bit dictionaries, one per 128 × 64 half. The existing aligned texture upload scratch surface is reused, and all 16,384 original texture words are restored exactly to the same VRAM coordinates. The atlas payload falls from 32,768 to 16,980 bytes; linked static RAM savings are 15,504 bytes (_end 0x801f2010→0x801ee380). This is a lossless technical optimization, not a graphics redesign.

## Actual verification

The same 67 early and 68 late actual views are byte-identical per format, as are the traced states, 200 idle updates over 600 VBlanks, 186 sampled advances, and 329 moving updates over 1,110 VBlanks. Zero packet rejects; all 240 controls per format, 5,632 earlier stress updates and 39 human/44 witch/409 riddle poses remain exact. The host decoder verifies original RGB555 words, bounds and canaries; the independent generator reproduces the header byte-for-byte. Approximately 71 KiB remains to the end of physical RAM including heap and stack, versus about 56 KiB before.

See [native proof](../verification/test-wing-indexed-v127.log). Independent partial recreation; physical PS1 hardware remains untested.

## Retail RAM layout check

The frozen v0.127 ELF allocatable sections and PT_LOAD memory span end at 0x801EE380; the padded EXE load ends at 0x8019F800. All lie inside retail 2 MiB RAM. The exact EXE embedded in BIN is verified. Standalone EXE stack fields are zero, while packaged SYSTEM.CNF requests 0x801FFFF0, leaving a **geometric gap of 72,816 bytes**, not a measured runtime allowance. The new read-only [layout gate](../tools/verify_retail_ram.py) checks allocated and padded load ranges and actual disc metadata. See [retail layout proof](../verification/test-v127-retail-ram.log). No stack high-water or physical hardware claim.

A separate host-only diagnostic replayed the same 240-check route on both exact frozen formats, observing allocator fields at 79,916 emulator callbacks each without writing guest RAM. The SDK heap started at 0x801EE384, peaked at 0x801EF8D0 (5,452-byte growth), and reported peak allocation of 5,331 bytes. The SDK arena limit was 0x801FFFFC; that does not bound the live CPU stack. This is measured allocator behavior on the tested route, not a measured stack margin. [Reproducible sampler](../tools/verify_heap_runtime.sh) · [run log](../verification/test-v127-heap-runtime.log).
