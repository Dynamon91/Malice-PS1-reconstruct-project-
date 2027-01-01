# v0.185 — Day woodland broad ground rosettes

The supplied C590–595 footage shows low broad green radial plants near the large tree. Two existing estimated anchors now use independently authored six-leaf rosettes with broad folded faceted leaves and localized foliage colours. Each of the 84 static mesh vertices follows the reconstructed root surface, raised by 4–17 units; all are outside the trunk radius. The mesh generator is deterministic and the original distant rendering and third clump are retained. The source does not establish exact plant geometry or original coordinates; no collision, AI, gameplay, or camera change is introduced.

Per format, 51 matched native root views show 19,802 changed pixels exclusively within the rosette omission support, omitted backgrounds exact, 380 root controller states exact, zero packet drops, 54 camera checks exact and 240 controls plus bird records exact. Among 320 ordinary native screenshots, 11 day-area views alone change (2,557 pixels), 309 are byte-identical. Independent clean EXE/BIN/CUE identical (831 sectors). Highest allocated 0x801f19dc leaves geometric gap 58,900 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

Reproduce with `tools/make_day_rosettes.py` and `tests/check_day_rosettes_v185.py`. [Proof](../verification/test-day-rosettes-v185.log).
