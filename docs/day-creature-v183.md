# v0.183 — Day creature cap, body and articulated appendages

The C590.0–591.2 footage shows a squat, purple-capped creature with a pale underside, followed by a taller blue body with dark facial marks and paddle-like appendages. The new independently estimated low-poly local model uses layered cap rings, a pale-to-blue body, face detail and four tapered dark appendages; the visual alert interpolates with local distance. The creature's original identity, AI and rig are not recovered. Attack conditions, hit and quake logic, collision, player movement and the earlier distant rendering are unchanged. A first candidate that rendered the detailed model offscreen caused a later bird-approach timing regression; it was rejected. The final candidate retains the legacy distant path beyond z1800.

In each format, 42 actual direct poses have 35 creature-only changes (11,214 pixels) and 19 actual orbit poses have 18 changes (13,284 pixels). Both neutral omission backgrounds are exact, and all guest records and zero dropped packets remain exact. Both formats pass all 240 controls and six bird records. Among 320 ordinary native screenshots, nine day-only views change by 2,342 pixels; 311 remain exact, EXE/CUE agree.

An independent clean build yields byte-identical EXE/BIN/CUE (828 sectors). Highest allocated native address 0x801f02e8 leaves a 64,776-byte geometric gap to the configured stack, not runtime free memory. Tested under PCSX-ReARMed HLE, not physical PS1.

Reproduce with `tools/test_day_creature_v183.sh` and `tests/check_day_creature_v183.py`. [Proof](../verification/test-day-creature-v183.log).
