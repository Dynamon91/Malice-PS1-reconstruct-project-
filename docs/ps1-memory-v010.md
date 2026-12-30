# Static PS1 RAM budget (v0.10)
Toolchain GNU size: text 1,021,016 B, data 2,164 B, BSS 229,808 B.
ELF load starts 0x80010000; ELF BSS end / _end = 0x80141e8c.
2 MiB PS1 cached RAM upper boundary = 0x80200000. Static remaining
778,612 bytes (760.36 KiB) before runtime heap/stack. SDK startup
initializes heap from _end toward 0x801ffff8; stack and dynamic allocations
share the remaining headroom (not measured high-water). Scratchpad is
separate and not counted as main RAM. No claim of physical console validation.
Current budget is adequate for this milestone; no risky asset refactor.
As more areas/dialogues are added, compress bitmap pages and stream/load
area assets rather than retaining all in main RAM.
