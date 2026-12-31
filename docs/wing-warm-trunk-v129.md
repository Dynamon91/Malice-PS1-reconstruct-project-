# v0.129 — golden trunk material

One existing right-hand trunk is refined with independently authored ochre bark, bent broad ridges, dark knots and asymmetric local gold illumination based on the conspicuous golden trunk visible in C240. Its 64 × 64 RGB555 tile uses a 139-entry native indexed dictionary. The existing tree geometry, center, roots, collision and controls are unchanged; its exact placement and original texture remain unknown. The source branch is not yet reconstructed.

## Actual verification

68 native late-route views, 25 changed, 143,404 changes exclusively in selected trunk support; 63 of 67 early views exact, four approach views with 7,989 trunk-only changes. All 441,345 prior rider-support pixels remain visible. The same 329 actual moving updates take 1,110 VBlanks; packet peak 42,384→42,728 bytes, zero rejects. Selected source-local RGB distances 767→122 and 596→66 (not global fidelity). Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format. Static _end 0x801ee4b0→0x801ef940, about 65 KiB to RAM end including heap/stack.

See [native proof](../verification/test-wing-warm-trunk-v129.log). Independent partial recreation; physical PS1 hardware remains untested.
