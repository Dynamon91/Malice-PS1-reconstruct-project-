# v0.156 — tapered meadow opponent shell

## Reference and scope

Re-examination of user-supplied PS1 recording C at approximately 716.55 and 717.45 seconds shows a tall tapered mask-like pale shell, two elongated dark sockets, a small triangular dark nose, orange side facets, a cooler pale rear surface, a slanted pale cap with a thin blue band, and a small dark open loop near the cap. The exact original topology, attachment details and unrecorded surfaces remain unknown. The low-resolution footage is a reference for an independent reconstruction rather than a texture source.

The native version replaces the orange ellipsoid and protruding round eyes with a closed ring-based faceted shell, integrates the socket and nose regions into the front surface, narrows the lower neck, reshapes the cap and adds the observed open loop. Front/side/rear material colors are independently approximated. The existing mallet, blue feet, red side loop, attack pivots, health, timings and collision logic are retained. The name and nature of the opponent are not verified.

## Actual verification

Both native formats pass all 240 existing controller checks under PCSX-ReARMed HLE. A matched two-zoom orbit yields 32 native frames per format: 26 differ (15,557 local changed pixels), the common shell-omitted guest is used to inspect each region, and 256 normalized native state records match exactly with zero GPU rejects. Peak workload is 66,816 / 59,056 packet bytes. All 45 separate late-leaf, cat boundary and blocked sand gait/footprint captures per format and their tagged state records remain exact. The 320 fresh controller-suite images have 10 opponent-local changes (2,905 pixels) and 310 byte-identical images; no global fidelity percentage is implied. Clean rebuilt EXE/CUE are byte-identical; 837 disc sectors match outside generated timestamp/EDC/ECC fields. The native highest allocated address is 0x801f4af0, leaving a 46,336-byte geometric gap, not measured runtime free RAM. Real PS1 hardware remains untested.

See [native proof](../verification/test-foe-mask-v156.log), [independent clean rebuild](../verification/verify-v156-build.log) and [retail layout](../verification/test-v156-retail-ram.log).
