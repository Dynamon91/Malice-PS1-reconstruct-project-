# v0.151 — folded foliage on the later grassy bank

Three independently authored broad folded green leaf clumps now decorate the later grassy bank near the local opponent, guided by C715 and C728. Their precise positions and sizes are visual estimates, not recovered level data. The conservative footprints remain within the existing bank; collision, controls, earlier vegetation and other assets are unchanged. An earlier version covered boot pixels; the final clumps are positioned farther from the tested player path and no longer obscure the previously visible actor in the dedicated orbit diagnostic.

## Actual verification

For each format all 1,308 prior route views are byte-identical; gameplay state records remain exact, with small render-work counter differences in early human poses. The new native diagnostic replays the cleared-opponent route at a fixed guest phase, then exercises 256 stationary orbit updates over two zooms, comparing 32 views with 47,291 changed pixels. All 148,193 actor-support pixels and 409,551 bright cyan/blue mask pixels remain exact, as verified using separate actor-off rendering diagnostics. Peak packet usage 57,220→59,180 and 53,492→54,948 bytes with zero rejects. Across 332 matching controller-suite views, only 11 later views change with 4,563 pixels, 321 remain exact. All 240 control checks per format pass. No recovered geometry or global fidelity claim.

See [native proof](../verification/test-day-late-leaves-v151.log). Independent partial recreation; physical PS1 hardware remains untested.
