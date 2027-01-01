# Post-mortem: how the font build went wrong

## The root inversion

**The process optimized for completing a glyph inventory, not preserving a
typeface's identity.** Every downstream failure follows from that. A font is a
*system* — the relationship between letters — but the pipeline treated it as a
collection: find the best `e` anywhere, the best `S` anywhere, done. That's not
building a font; that's clipping a ransom note, which is literally what it
produced.

## Causal chain

**1. The name was laundered guesswork.** "Miss Claredon" was coined in the
earlier session as a nickname for "the heavy slab ad face" in a five-font
lineup. It was never verified against a real specimen. Once it was named, the
name anchored everything — searches looked for "slab serif," and faces that
weren't slab at all (bold grotesques, rounded heavies) got waved through as
"close enough." A hypothesis became a schema.

**2. No ground-truth specimen was ever designated.** The correct move — pick
*one* canonical headline and declare "the font is whatever this is" — never
happened. Instead ~21 headlines were judged "similar" on contact-sheet
thumbnails. At thumbnail scale, near-twin faces are indistinguishable. A later
montage proved >=4 different faces passed the "same face" filter.

**3. The harvest strategy forced mixing.** One line = one face, but few lines
contain a full alphabet. So to fill the charset checklist, the pipeline *had*
to pull from many lines — and with no identity check, "many lines" silently
became "many faces." Coverage was achieved by destroying the thing being
covered.

**4. The picker chose the worst possible heuristic.** "Largest pixel height
wins" maximizes per-glyph cleanliness while maximizing inter-glyph variance —
it preferentially picks the *outliers* (oversized crops, contaminated crops,
different-but-bigger faces). It also picked contaminated crops, which is why
`e`, `w`, `5` all needed pinning by hand.

**5. bbox+pad extraction contaminated every glyph.** Rectangular crops captured
neighbor ink → ghost outlines → a full repair pass on component-pure
extraction. The fix worked — but it made the ransom note *crisper*, not more
coherent.

**6. The "classifier" was vibes with numbers.** Stroke width + ink density +
edge/mid ratio measure *weight*, not *identity*. TAREYTON and MARLBORO
grotesques scored identically to the target face. A weight filter was presented
as a face filter.

**7. Verification asked the wrong question.** Proof renders tested "does it
read?" — legibility — never "are these the same face?" So it passed every check
while being wrong. A human eyeball on a 100px glyph atlas caught in seconds
what six sentence-proofs didn't.

**8. Session handoff amplified everything.** Resumed work via summary inherited
the naming, the harvest pool, and the "coverage" objective without re-deriving
the premise. Classic sunk-cost continuation.

## What's salvageable

The machinery is fine — the *selection* was broken: component-pure extraction,
potrace→fontforge assembly, the per-line feature table over 9,563 crops, and
the harvest scripts all work. They just need one thing they never had: a
declared canonical specimen to match against.

## The corrected process, in one line

**Declare the specimen first** (one headline, verified by a human), **match
glyphs by shape** to expand coverage, **harvest whole lines**, **never mix
sources** — coverage gaps stay gaps rather than borrowing letters from
strangers.
