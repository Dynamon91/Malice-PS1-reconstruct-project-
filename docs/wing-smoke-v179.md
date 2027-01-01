# v0.179 — Woodland dust plume and local color

The surviving PS1 footage C208 shows warm billowing dust, followed by a green cast around C211 and a mixed plume around C212. The earlier native reconstruction used small cyan stipples. A newly authored 64×64 indexed texture (1,952 visible RGB555 STP words) is rendered using six staggered expanding native translucent quads, with a warm-to-green localized tint confined to the early woodland route. Actual native paired omission frames verify the affected pixels. C208 warm class count changes from 0 to 2,966 (88×75 bounds versus approximate source bounds 81×60); C211 green class 828→4,064 (86×81 versus source 98×75); local green color distance improves 865→90. Source crop includes background ground and camera differs, so this is not an exact alpha, positioning, original particle implementation or overall fidelity measurement.

Per format, 215 matched actual views have 17 smoke-only changes (59,621 pixels); all 80 tutorial and 68 late views remain exact. Both formats preserve all 1,686 lateral-route updates, 240 controls and six bird records per format. Among 320 ordinary native screenshots, four wing-only views change by 14,382 pixels; 316 remain exact. Idle pace remains 200 updates / 600 VBlanks; the 329 late-moving updates remain 940 VBlanks; zero dropped packets.

An independent clean build with different source timestamps and timezone yields byte-identical EXE/BIN/CUE (822 sectors). Highest allocated native address 0x801ece34 leaves geometric gap 78,268 bytes to configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

Reproduce with `tools/test_wing_smoke_v179.sh` and `tests/check_wing_smoke_v179.py`. [Proof](../verification/test-wing-smoke-v179.log).
