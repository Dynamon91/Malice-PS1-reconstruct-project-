# v0.107 — skeletal riddle speaker model

Later PS1 reference C542–546/653–654 shows an angular pale skull with large dark sockets, a wide yellow/cream collar, a short ragged red coat, thin curved green-brown limbs and a dark hat with pale/blue details. A pale crescent is visible during the gesture; its function and the exact original model/rig are unknown.

The independent native model refines the skull rings and projecting cheek, the uneven pale collar and shaded short coat, dark lower strips, tapered articulated bones and joints, hands, and subdued hat. A small pale decorative detail follows the observed color/silhouette without asserting its identity. The speaker remains a non-interactive cutscene figure; existing root behavior, gesture phase, crescent, camera, environment, caption text, input lock and transition are preserved. No source pixels or original game assets were used in the model.

## Actual verification

- 455 matched native timed intro updates, 1,020 VBlanks, zero GPU rejects. Both actual renderer routes capture 409 visible ticks; independently rendered model-off diagnostics share 268 matched ticks with the actual routes.
- 824,681 pixel changes confined to the speaker support in those 268 views per format. Neutral backgrounds, subtitles and game state are identical. The model-off diagnostics are faster, so comparison uses the exact shared cue tick rather than mismatched phases.
- Earlier 5,632 stress records and 39 human/44 witch poses remain exact per format.
- All 240 actual controller checks per format pass. Unrelated game images and clean native EXE/CUE rebuild are verified.

See [native proof](../verification/test-riddle-model-v107.log). The original prototype is still unrecovered; only a partial independent recreation exists, and physical PlayStation hardware remains untested.
