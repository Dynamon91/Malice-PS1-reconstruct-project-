# v0.150 — muted emerald island grass material

The daylight island terrain now has a more muted emerald/blue-green turf with independently drawn organic leafy marks, guided by C715 and C728. Only the 4,096 RGB555 words of the 64×64 grass tile change; all other 20,480 atlas words and other textures, geometry, collision and controls remain unchanged. The existing derived island-side material uses this tile as well. A selected source turf crop has blue/green median ratio 0.216–0.300 versus native old 0.000 and new 0.222; green median falls 80→64, still brighter than the source samples 33–37 (different viewpoint/lighting). These are directional cues, not a global metric.

## Actual verification

For each format 1,308 paired route views were compared; 448 changed with 5,957,086 changed pixels on shared terrain/derived surface diagnostic support (including 409 riddle cutaway views of the same grass). All gameplay, pose and packet records remain byte-identical, including 5,632 stress updates with zero rejects. Across 332 matching controller-suite views, 103 change with 2,419,821 pixels and 229 remain exact. A separate bright cyan/blue mask retains all sampled pixels exactly: 998,146 in isolated captures and 998,118 in the main capture suite, where ten witch diagnostic poses differ in baseline phase (not a semantic whole-water segmentation). All 240 control checks per format pass. Generator reproduces exact RGB555 words on replay; no recovered original art or global fidelity claim.

See [native proof](../verification/test-day-grass-material-v150.log). Independent partial recreation; physical PS1 hardware remains untested.
