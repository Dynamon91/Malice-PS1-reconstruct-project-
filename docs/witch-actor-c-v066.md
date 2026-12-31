# C 6/1/2 witch character, v0.66

Surviving later PS1 footage C330–380 shows an unusually tall
pear-shaped coiffure with a separate bluish top bun, warm gold-grey
upper highlights and dark violet-blue lower hair, a long pale nose,
cyan eye accents, dark narrow clothing, thin pale side ornaments,
long bent sleeves and tapered fingers. C377–378.5 shows the arms
opening and a hand raised or retracted during free play. The item
held beside the left hand in C330–350 is visibly turquoise/gold
and pointed; its identity is unresolved. It has no new gameplay
function here.

The prior illustrative spheres, broad dress and straight staff are
replaced by four locally authored octagonal ring volumes (body,
face, hair and bun: 19 rings total), closed end surfaces, local
Gouraud palette gradients, two angular hair grooves, separate
nose planes and cyan eyes, two narrow side strands, tapered
volumetric sleeves with articulated shoulders/elbows/wrists,
three elongated fingers per hand and tiny pointed shoes.
The pose cycle is reconstructed from visible gesture types, not
an exact timing/rig recovery. The existing VBlank cutaway and
spore mechanics, root (475,0,6665), house, dialogue lines,
pickup triggers, controls, collision and cameras are unchanged.

Two separately compiled no-actor diagnostic builds remove only
the old or new witch render. For the matched approach and first
dialogue poses, the actor-removed images are exact between both
versions; all differences of the full images fall inside the union
of the displaced/shaded actor masks. Actor height in the stationary
dialogue view increases 32→44 native pixels (C350 annotated
approximately 52.5 native pixels; camera differs). Local selected
blue-violet RGB sample distance improves 52.14→5.63; warm highlight
distance 61.29→6.36. The cyan eye accent is present in C377 and
now visibly renders three native pixels in the locked dialogue
view (previously zero). These are local comparisons, not a full
model fidelity percentage.

Normal controller free play after the dialogue approaches x297,
z6361 and leaves the player stationary. Twelve captured actor
crops are distinct; eleven show a right-hand warm accent outside
the cat region at x224–247 and y59–76. The no-actor diagnostic
changes the global idle phase, so the free-play comparison uses
only the local right-hand region and matched root/yaw, not an
exact full-frame comparison between different phases. Both EXE
and CUE render every current gesture and witch-path capture
identically. The upper bun can leave the viewport when the
player's free camera is close and pitched downward; it is fully
visible in the fixed dialogue pose. No original camera height
or animation timings are claimed.

All seven v0.65 sampled witch-path pose/phase states and ten
camera ray records remain exact; 22,287 old colored cat/scene
marker pixels in nine door views remain exact. The complete
v0.65 cat/house texture atlas is byte-identical. Earlier 76
cat/forest captures per format remain exact. The witch benchmark
remains 300 updates per 600 VBlanks, max1362 polygons and zero
overflow. Exact original hidden geometry, finer facial details,
facial animation and dialogue composition remain pending.

Private no-actor diagnostic EXE SHA256: old
`3cc94a1184f2150d914263b2964c440dd525f5c2b573420e8eeb423d3a2fd601`,
new `2d14ffe6173283c372d6b11da121c6065cef408d160237d337d1e5786c240de0`.
These two research binaries are not release builds.

Later regression: all 26 v0.65 daylight horizon/flight captures
per format are pixel-identical, including the previous fern and
flyer animation phases. All 240 full controller checks per format
pass. Other route rates remain cat600/600, pond300/600 and
daylight150/600 with zero observed overflow.

Independent clean rebuild: EXE and CUE byte-identical; 805 BIN
sectors with only timestamp metadata and dependent EDC/ECC
differences in sectors 16 and 22.
