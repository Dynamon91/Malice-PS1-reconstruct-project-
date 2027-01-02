# v0.247 — Escort dialogue: independently authored storybook lettering

C1341–1345 source has narrow, irregular blue-white storybook letters filling nearly the width of the screen. The previous generic serif differed noticeably. Reuse an independently authored stroke alphabet and add a capital P, retain the three transcribed lines unchanged, and adjust caption band position, width, row height and aspect ratio to the observed arrangement. Original reveal timing, controls and interaction preserved; no source pixels used.

8,192 decoded scene atlas words exact; 6,663 of 12,288 caption RGB555 words changed. 354 matched views per format, 8 changed and 109,232 changed pixels confined to the caption band; all non-dialogue scenes pixel-exact. All 25 follower route/benchmark records and 250 full control/bird records exact. Actual native GPU caption 12,288 words and 12,288 adjacent texture words read back with zero mismatches; hash 7ca84743. Endurance traces IDENTICAL to v0.246, 18,836 updates/14 accesses per format, 61,049 VBlanks, zero GPU errors or watchdog timeout. Clean EXE/BIN/CUE byte identical, 839 sectors, linked gap 42,040 bytes (not runtime RAM). Physical hardware not tested.

Reproduce with `tools/test_escort_caption_v247.sh`. [Proof](../verification/test-caption-v247.log).
