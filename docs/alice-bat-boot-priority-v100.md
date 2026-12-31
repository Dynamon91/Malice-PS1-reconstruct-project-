# v0.100 — Bat and boots, absolute-frame model comparison

The later PS1 evidence C730, C1308, C1332 and C1348 and supplied user-10/11 stills show a tapered timber Bat with a marked silver collar and broad angular olive end, plus chunky blue boots with a raised cyan rim and pale sole. The side view in user-11 particularly supports a tapered wooden body rather than the earlier uniformly wide square head. Exact original mesh, materials, dimensions, and unseen ornament remain unavailable; the precise build of the supplied stills is not established.

The independently authored Bat uses six rings and eight facets, a tapered olive/brown timber shaft, broad engraved silver collar and faceted cut end, plus two restrained collar details. Its previous axial grip and distal values (-12 and 86) and attack/collision/ride logic are unchanged. The new shaft material occupies only a previously unused 16×32 reserve panel; all existing cloth/boot texels are unchanged.

Boots retain ankle positions, joints and ground contact. Slight outward shoe orientation and a broader continuous upper cyan rim refine the silhouette indicated by the stills. The shared body is used in five documented areas; the independently modeled wing rider, heads, faces and environment remain unchanged.

## Verification

A separate controller-only `humanphaseexact` mode selects eight camera angles at the same **absolute world frame**, idle hair phase, blink state, root and heading. The initial equal-idle-only experiment exposed a small difference in a distant rotating gold collectible, so exact global time was imposed rather than treating those pixels as character changes.

- 15,038 changed pixels across eight views in each format, all confined to the actual Bat/boot render support using two independent diagnostic builds. Other model parts, surroundings and HUD are byte-identical.
- Native classified cyan accent pixels increase from 642 to 1,989 across the eight rendered views. This is a material/shape diagnostic, not a percent similarity to original reference.
- 240 controller checks per format; 3,584 matched stress updates with zero rejected GPU submissions, previous benchmark update counts retained.
- Earlier source/visual checks preserved and rerun against their immutable captures, independent clean build.

See [native proof](../verification/test-bat-boot-v100.log). Further character proportions, clothing, lighting, animation and scene calibration remain. No original ROM or physical-console test.
