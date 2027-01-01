# LIFE magazine font forge

Pipeline that harvests headline glyphs from scanned 1967 LIFE issues and builds
OTF fonts (potrace + fontforge). Source scans live in `1967-ALL/` (~6.4k pages,
git-ignored); line crops in `work/headlines/` (git-ignored; index kept at
`work/headlines/manifest.jsonl`); scripts + glyph harvest + fonts in `work/`.

## Non-negotiable lessons (see POSTMORTEM.md for the full story)

- **Declare ONE canonical specimen before harvesting.** The font is whatever
  that headline is — don't name it, don't classify it, match it.
- **One line = one face.** Harvest whole lines; never mix glyphs across lines
  unless shape-matching proves same-face. Coverage gaps beat borrowed letters.
- **Pick glyphs by same-face consistency, not "largest pixels."** The tallest
  instance is usually the outlier.
- **Extract component-pure pixels** (labels whose centroid is inside the comp
  bbox — see `work/extract_pure.py`), never bbox+pad rectangles.
- **Weight stats discriminate weight, not identity.** Stroke width / ink
  density / edge-mid ratio can't tell near-twin bold faces apart; use
  normalized bitmap shape-matching against seed glyphs.
- **Verify with a per-glyph atlas** (every char at ~100px), not sentence
  proofs — legibility masks face-mixing.
- **When resuming prior work, re-derive the premise**, don't inherit it.

## Commands

```bash
# venv: /home/nobby/life_mag_font_forge/.venv (pillow, numpy, fonttools)
# tools: magick, potrace, fontforge on PATH (/home/linuxbrew/.linuxbrew/bin)
cd work && ../.venv/bin/python build_clarendon.py   # assemble OTF -> work/clarendon/
```
