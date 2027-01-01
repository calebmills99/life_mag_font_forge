# LIFESlab-Clarendon Build Log

## Goal
Working OTF from the "Miss Claredon" heavy slab face — the dominant 1967 LIFE
ad typeface. Thick even strokes, bracketed slab serifs, ball terminals.
This log documents every step/decision/failure for reuse as a skill reference.

## Pipeline (established)
1. `find_headlines.py` — connected-components line detection over binarized
   pages (threshold 58%); scores candidate display lines by median component
   height, consistency, ink density. Output: line crops + manifest.jsonl.
   - LESSON: IM `-define connected-components:verbose=true` output format is
     `id: WxH+X+Y cx,cy AREA gray(N)`; gray(0)=black ink.
   - LESSON: multi-column pages break naive y-clustering; cluster by
     y-overlap + x-gap instead (columns split naturally at gaps).
   - LESSON: IM morphology: Erode expands BLACK (min filter), Dilate expands
     white. Dilation to merge lines failed — photos/gutters bridge.
2. `align.py` — aligns components to transcribed text L->R:
   merge_stacked (horizontal-band split repair) -> merge_dots (i-dots) ->
   split_wide (kerning-touch splits at min-ink columns) -> word-group match.
   - LESSON: scans have horizontal banding that splits letters -> merge
     x-overlapping stacked comps (guard: both pieces >= 0.33*med height or
     commas get eaten).
3. `trace_build.py` — potrace -> SVG -> fontforge (uniform K = 700/cap_h,
   class-based tops: CAP=700 X=450 Q=700 BOT=0 MID=300; space=260).
   - LESSON: potrace SVG coords are decipts (10 units/px); fontforge import
     already flips y — do NOT y-flip manually (glyphs go upside down).
   - LESSON: measure cap height inside fontforge (import cap svg, bb) rather
     than trusting bitmap estimates.

## Specimen curation
Candidates: slab-family line crops from headlines/manifest.jsonl.

## Resume work — component-pure extraction + first OTF (2026-01-01)

### Bug: bbox+pad crops contaminate glyphs
harvest.py/align.py crops are bbox+pad rectangles. Any neighbor ink overlapping the
rectangle (apostrophes, i-dots, adjacent letters, registration marks) gets traced
into the glyph -> rendered as stray outlines/double-edge artifacts.

### Fix: extract_pure.py
- Own two-pass union-find labeling in numpy (no scipy/cv2 available).
- For each target comp bbox: keep only labels whose CENTROID is inside the bbox
  (+-2px). Unmerged comp = 1 label; merged comp (dot+stem) = several labels, all
  included. Frags whose centroid lies outside are excluded even when their ink
  protrudes into the rectangle.
- Split pieces (fused comps cut by min-ink columns): compute piece bbox first,
  then apply the same centroid rule within it.
- Manual comp->char maps for non-contiguous sources are in MANUAL dict inside
  extract_pure.py; contiguous align.py dirs reuse ch_NNN == comp idx.
- Output: glyphs/pure/<src>/ch_NNN_XXXX.png + map.json.

### Pick rule pitfall
"largest pixel height wins" in gather_pool() picks contaminated crops (tall =
includes junk). Added PICKS override dict in build_clarendon.py pinning clean
sources per char: e=mc_everybody, i=mc_write, w=mc_wasnt, c=mc_punch,
r=mc_punch, .=mc_everybody, digits=mc_find501.

### Result
work/clarendon/MissClarendon.otf, 48 glyphs:
$ ' , - . 0 1 3 5 7 B C D F G H K M N O P R S T U W Y
a b c d e f g h i j k l m n o p r s t u v w x y “ ”
Missing: caps A E I J L Q V X Z; lowercase q z; digits 2 4 6 8 9.
Known nits: fat round period, occasional small specks on some glyphs.

### Testing
fc-cache install: cp work/clarendon/MissClarendon.otf ~/.local/share/fonts/
Quick proof: PIL ImageFont.truetype (as used for /tmp proof sheets).
