# v0.165 — Concentrated light pools in the stone corridors

## Source-guided correction

User-supplied original PS1 recording C at 1504 seconds shows warm walls and a dark foreground floor, 1512 shows a local green light pool, and 1540/1544 show a very dark brown passage and yellow-green illuminated relief. The bright gold chamber at 1524 is retained. The independent light-field generator revises 330 of 1,804 floor nodes and 147 of 1,804 wall nodes, with a warmer near-floor shadow and a tapered dimmer side corridor. The actor-light formula keeps red hair and blue boots readable in darkness without replacing the existing red damage flash. Wall geometry, materials, reliefs, collision and gameplay logic are unchanged.

Six selected non-camera-matched local source RGB quartile distances decrease (near-floor 725→220, bend 298→171, side floor 519→333, wall 355→283, gold passage 454→122, green relief 151→149). Three retained entrance wall and gold chamber samples are unchanged. These are local direction-of-change measurements, not a reconstruction fidelity percentage. No source pixels were copied.

## Actual verification

Both native formats pass all 240 controls, all bird timings and positions, and measured update rates. In 73 matched native camera views, 68 differ by 2,142,227 pixels inside fixed-update neutral lighting support; opaque HUD pixels remain exact. All 73 camera/route states and 1,024 orbit states match, with zero dropped packets. Four actual benchmarks, three load/reload tags, and eight non-corridor load snapshots remain exact.

Among 320 full controller-suite images, 27 differ by 452,842 inspected lunar-lighting pixels and 293 are byte-identical. Sampled red damage-flash pixels and EXE/CUE views match.

Clean EXE/CUE byte-identical; 841 disc sectors agree outside generated timestamp/EDC/ECC fields. The native highest allocated address 0x801f6b60 leaves a 38,032-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [native proof](../verification/test-moon-shadow-pools-v165.log) and [proof checker](../tests/check_moon_shadow_pools_v165.py).
