# v0.102 — Alice stepping and airborne model poses

Later PS1 footage C724–731 and C1307–1313 gives visual evidence of a wide stepping stance, knee bend, opposing arm movement, forward upper-body inclination and an airborne tuck. User-provided stills complement the character's proportions. The footage is not an original animation rig and exact timing is not known.

The independently authored native model now uses the existing movement phase for a wider stride, alternating foot lift and knee bend, a subtle opposite free-arm movement, and a forward lean of the connected upper body. The airborne pose follows the existing vertical velocity. Root movement, collision, jump height, landing, weapon/attack logic, geometry count, texture data, idle pose and stationary swing are unchanged. Ride and wing-head calls retain their neutral path.

## Actual verification

- 31 controller-driven fixed-frame motion views per executable/disc format; 24 changed, confined to the actual model silhouette support (173,126 pixels). Background, HUD, idle, stop, landing and recorded game logic are unchanged.
- The native side footwear span increases from 44 to 66 pixels, a local model check, not a percent similarity to the historical game.
- 3,584 matched stress updates per format, zero rejected GPU submissions, previous benchmark update pace retained.
- 274 unrelated full-suite views are identical, with 46 intentional moving-human views changed. Cat and wing views remain exact.
- 240 controller checks per format; clean native EXE and disc rebuild checked.

The model remains a work in progress. Original mesh, animation rig, timings and unseen scenes are unknown. See [native proof](../verification/test-actor-gait-v102.log).
