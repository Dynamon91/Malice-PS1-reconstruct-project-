# v0.157 — grounded feline locomotion

When the feline root is stationary against a solid boundary, directional input previously advanced the running animation and step counter. Movement now advances the feline gait only with actual grounded displacement; airborne motion, the initial jump input and intended facing are retained. The non-feline paths sharing the update routine preserve their prior behavior. No collision dimensions, models, textures or gameplay route are changed.

## Actual verification

A real native controller probe walks to x=-1419,z=-173 in the cat forest, then holds left for another 35 collision updates. The previous guest records 35 active gait samples and 35 extra steps while stationary; the corrected guest records 35 idle samples and no extra steps. Heading 3072 and actual collision count remain exact. A direction-held jump still reaches apex -132 with 27 collision updates and 22 sampled airborne gait states, and a retreat moves 330 units with 30 actual steps, heading 1024 and no collision; release returns to idle. Both EXE and CUE produce matching probe images and state. Of six paired target views, five contain 8,350 local gait-phase pixel differences; the final retreat view is identical. The comparisons were visually inspected.

Both native formats pass all 240 controls. All 74 earlier foe/leaf/sand captures and tagged state records per format remain exact. The 320 fresh controller-suite images have two feline gait-related visual changes (2,437 pixels) and 318 byte-identical images. Clean EXE/CUE identical; 838 disc sectors match outside generated timestamp/EDC/ECC fields. Native highest allocated address 0x801f4d70 leaves a 45,696-byte geometric gap, not measured runtime free RAM. Tested in PCSX-ReARMed HLE, not physical PS1.

See [native proof](../verification/test-cat-gait-v157.log).
