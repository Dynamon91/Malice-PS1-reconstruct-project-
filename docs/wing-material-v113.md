# v0.113 — Native bark and forest floor materials

Two independently authored opaque 64 × 64 native texture tiles refine dark teal floor and organic moss bark from C178/205/210. The local light palette is adjusted to preserve the original-style deep green shade and localized cyan illumination. Other atlas words and game state remain exact.

## Actual verification

- 67 actual paired views, 2,609,324 changed pixels confined to the bark/floor support; independent neutral renders exact. All four selected local palette samples improve, aggregate distance 1,059 to 544, not an overall fidelity score.
- 200 updates per 600 VBlanks; 186 sampled moving updates, zero rejects.
- Earlier 5,632 stress updates and 39 human/44 witch poses remain exact per format. Full 240 native controller checks per format.

See [native proof](../verification/test-wing-material-v113.log). This is a partial independent recreation; original prototype and physical PS1 hardware validation are still unavailable.
