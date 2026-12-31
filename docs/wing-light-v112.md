# v0.112 — Local forest illumination

The early winged route uses native Gouraud shaded textured polygons, dark forest surroundings and localized white/gold orb illumination with a cooler cyan strip during movement. Existing geometry, textures, depth order, UVs and player behavior remain unchanged. Actual original lighting equations are unknown.

## Actual verification

- 67 actual paired views and 2,998,987 changes confined to the local illumination support. Neutral rendering and game state are exact. Three of four selected local palette samples improve, with one cyan sample still pending.
- 200 updates per 600 VBlanks; 186 sampled moving updates, zero rejects.
- Earlier 5,632 stress updates and 39 human/44 witch poses remain exact per format. Full 240 native controller checks per format.

See [native proof](../verification/test-wing-light-v112.log). This is a partial independent recreation; original prototype and physical PS1 hardware validation are still unavailable.
