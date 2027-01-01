# v0.137 — riddle panorama flanking cliffs

The riddle panorama in area 6/1/5 now has two independently authored thick flanking rocky islands with irregular strata, green rims and tapered lower profiles, based on C542/C548. A new 32 × 64 indexed cliff material occupies the unused half of the cone atlas; all existing cone RGB555 words are preserved exactly. The source island coordinates and topology remain estimates. Conservative back-facing strip culling restores the previous measured cutscene pace.

## Actual verification

All 409 matched actual panorama views change, with 4,850,348 changes restricted to the two cliff supports; neutral cliff-off scenes and all 455 actual states are exact. 455 updates over 1,020 VBlanks, peak 53,052 bytes, zero rejects and existing tutorial entry exact. Selected right cliff C542 local RGB distance 606→109, not global fidelity. The separate foreground-off diagnostic was not phase-aligned with production because removing foreground cost accelerated updates; no exact foreground visibility-mask claim is made from it. All 135 wing early/late route views and states, 5,632 earlier stress updates and 39 human/44 witch poses remain exact per format; 240 controller checks per format. Static _end 0x801f0bb0→0x801f1ba0.

See [native proof](../verification/test-riddle-landscape-v137.log). Independent partial recreation; physical PS1 hardware remains untested.
