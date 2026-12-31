# v0.125 — outdoor flame arches

The outdoor arches visible in C232 are now represented by independently authored irregular red/orange flame ribbons with a narrow hot yellow streak. The existing flame atlas, centers, collision and hazard logic remain unchanged; exact original shapes and flame timing are unknown.

## Actual verification

68 native late-route views, 31 changed, 56,020 pixels confined to the outdoor arch support; 60 of 67 earlier views exact, with 3,040 changes confined to the seven approach views. Rider support changes from 441,288 to 441,381 pixels, with 712 losses and 805 additions inside the flame mask, including 36 losses in the central screen strip. This is measured physical overlap, not a claim of identical visibility. The same 329 actual moving updates take exactly 1,110 VBlanks; packet peak 42,072→42,360 bytes, zero rejects. Earlier 5,632 stress updates and 39 human/44 witch/409 riddle poses remain exact per format; 240 controller checks per format.

See [native proof](../verification/test-wing-outdoor-arch-v125.log). Independent partial recreation; physical PS1 hardware remains untested.
