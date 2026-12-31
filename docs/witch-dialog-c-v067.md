# C 6/1/2 main conversation framing, v0.67

Surviving later PS1 C330/350/370 shows the dwelling and witch
behind the large foreground feline, which remains visible under
a darkened translucent dialog band. Earlier native shots used
the distant cutaway camera and an opaque band, hiding the cat
once it entered the caption region.

The main conversation pages 1–7 and 9–11 now use a separate
112-unit GTE lens, relative frozen-player eye (+15, -330, -410),
and pitch (3908,1228). A rear three-quarter render-only head
orientation swings slightly; the actual held heading, root,
collision, pickup and gameplay state are untouched. The lens
returns to 210 outside the main pages. Original cutaways,
mushroom page 8, repeat page 12 and free camera are left intact.
The inferred camera is an approximation, not the original
projection or rig.

The native GPU draws the same y150–224 panel with mode-0
semitransparency (background/2 plus black), using a draw-mode
packet before the panel. Two independently compiled control
diagnostics remove only the panel or cat. All 24,000 sampled
panel pixels are exactly half their original RGB555 or unchanged;
20,759 pixels change and no pixels outside the band do.
The two diagnostic renders have the exact same root and phase
as the first conversation. All 12,098 previous nonzero glyph
pixels in four sampled captions remain exact.

The first new image has 3,648 actual feline-related pixels
isolated by the no-cat diagnostic (bbox 138,116–203,223);
2,710 occur inside the panel, no viewport edge contact. A
selected source-local red mask (C330 screenshot normalized to
320×240, not a whole model segmentation) improves 307→1,259
native pixels vs source 4,105; in the panel 0→675 vs source
3,282. The new scene is still smaller/differently shaped than
the recording, and exact proportions remain pending. The
first candidate clipped the white tail tip; the final distance
retains a margin in four actual dialogue page captures.

The wider lens initially caused a measurable performance
regression to 200–231 updates/600 VBlanks. The exact horizontal
tile bound now uses multiplication rather than division; previous
floor, meadow and trunks are skipped only when provably behind
this fixed camera. The locked tile selection and tints are cached
in a bounded 20×13 array, in unchanged draw order. A checked
near-plane fast path for actual modeled cat vertices avoids repeated
triangle checks; hidden rear/sides are omitted only at centered
front view. Center benchmark restored to 300 updates/600 VBlanks,
max1,274 polygons and zero overflow.

All seven sampled control states and ten free doorway camera
records match v0.66. First three animation phases match; later
capture phases shift because renderer/cutaway timing changes.
Selected old free-doorway markers remain visible (2,289–2,905);
all 76 earlier cat/forest captures per format remain exact.
Two real controller lateral entry routes at x±209 exercise
the relative camera and input lock.

During retesting, the old fixed 220-VBlank bird-terrace test
could stop at x1463 just before the target, with no fall, key
loss or collision. Instrumenting the verified v0.66 executable
measured 231 VBlanks and 45 simulation updates to x1485. The
new test waits for the actual target within a 250-VBlank bound,
asserts exact x1485 and 44–46 trace updates, then retains all
existing daybirdseen, keys, lower, fall and progression checks.
Both final formats measured 232 VBlanks, 45 updates, x1485;
three carried keys, no fall. This is correction of a brittle
test timing boundary, not a claim of recovered original mechanics.

The following daylight idle phase differs but source day geometry,
bird and normal-form model hashes remain exact. Fern crop and cap
projection are exact; 75,353 landing pixels and 96,000 lower
coastal pixels remain exact. All 32 island support bits, 47 haze
updates, 74 visible flyer samples and eight distinct masks, exact
grip and original material remain. Earlier exact phase checks
are retained on archived verified captures. Both formats pass
240 full controller checks. Independent rebuild EXE/CUE identical;
807 BIN sectors differ only in timestamp metadata sectors 16/22
and dependent EDC/ECC.

No source footage distributed publicly. Private diagnostic EXE
SHA256: no band d09d86d0c5547e06437740f8d0feb1511df7a847f35c865a818343b0ed265869;
no cat a9cdc0ed40baed9645180632f3bafe29bd659a876e26f8f764d55ec0584d38a8.
The glyph design and exact source composition remain approximate.

The final camera also passed 32 actual locked idle samples per
format at eight-update spacing, max selected feline y229, with no
bottom edge pixels. This confirms the sampled animated poses
have a margin, rather than assuming a single still.

Both lateral entries preserved 300/600 updates (left maximum
1,276, right 1,252 polygons, zero overflow). A separately compiled
uncached renderer produces byte-identical native approach and
first dialog images, so the static tile cache changes performance,
not the compared visual output.
