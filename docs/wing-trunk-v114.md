# v0.114 — Sculpted tree trunks and roots

The early forest trees feature more irregular four-ring flared trunks, taper and five raised textured root buttresses. Actual gameplay centers, collision radii, existing occlusion guard and lighting remain unchanged; root extents stay within earlier bounds.

## Actual verification

- 67 actual paired views, 1,809,943 pixel changes confined to tree support. Independently suppressed rider diagnostics confirm all 415,595 formerly visible rider-support pixels remain visible with 1,193 additional support pixels in five views. No new rider occlusion.
- 200 updates per 600 VBlanks; 186 sampled moving updates, zero rejects.
- Earlier 5,632 stress updates and 39 human/44 witch poses remain exact per format. Full 240 native controller checks per format.

See [native proof](../verification/test-wing-trunk-v114.log). This is a partial independent recreation; original prototype and physical PS1 hardware validation are still unavailable.
