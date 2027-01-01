#!/usr/bin/env python3
"""Align segmented glyph components to a known headline text.

Usage: align.py <bw.pbm> "<text line>" <outdir> [min_h]
- splits comps wider than 1.6*est char width at min-ink columns
- merges i-dots / small upper frags onto stems
- assigns chars L->R to comps; per-word validation
- emits char-named crops + map.json; prints what matched
"""
import json, os, subprocess, sys, re
from PIL import Image
import numpy as np

def components(pbm):
    out = subprocess.run(["magick", pbm,
        "-define", "connected-components:verbose=true",
        "-define", "connected-components:area-threshold=6",
        "-connected-components", "8", "null:"],
        capture_output=True, text=True)
    comps = []
    for line in out.stdout.splitlines() + out.stderr.splitlines():
        m = re.search(r"(\d+)x(\d+)\+(\d+)\+(\d+)\s+[\d.]+,[\d.]+\s+(\d+)\s+gray\((\d+)\)", line)
        if m and int(m.group(6)) == 0:
            w, h, x, y, area, _ = map(int, m.groups())
            comps.append(dict(x=x, y=y, w=w, h=h, area=area))
    return comps

def split_wide(comps, ink, est_w):
    """Split comps wider than 1.6*est_w into round(w/est_w) pieces at min-ink cols."""
    out = []
    for c in comps:
        n = round(c["w"] / est_w)
        if n <= 1 or c["w"] < est_w * 1.6:
            out.append(c); continue
        col = ink[c["y"]:c["y"]+c["h"], c["x"]:c["x"]+c["w"]].sum(axis=0)
        # choose n-1 cut points: lowest-ink columns, spread apart >=0.6*est_w
        order = np.argsort(col)
        cuts = []
        for i in order:
            if all(abs(i - k) >= est_w * 0.6 for k in cuts):
                cuts.append(i)
            if len(cuts) == n - 1:
                break
        cuts = sorted(cuts)
        xs = [0] + cuts + [c["w"]]
        for a, b in zip(xs, xs[1:]):
            if b - a < 3: continue
            piece = ink[c["y"]:c["y"]+c["h"], c["x"]+a:c["x"]+b]
            rows = np.where(piece.sum(axis=1) > 0)[0]
            if len(rows) == 0: continue
            out.append(dict(x=c["x"]+a, y=c["y"]+rows[0],
                            w=b-a, h=rows[-1]-rows[0]+1, area=int(piece.sum())))
    return sorted(out, key=lambda c: c["x"])

def merge_dots(comps):
    """Attach small upper fragments to the stem beneath them."""
    hs = sorted(c["h"] for c in comps)
    med = hs[len(hs)//2] if hs else 0
    stems = [c for c in comps if c["h"] >= med * 0.6]
    frags = [c for c in comps if c["h"] < med * 0.6]
    used = set()
    for s in stems:
        for i, f in enumerate(frags):
            if i in used: continue
            cx = f["x"] + f["w"] / 2
            above = s["y"] - (f["y"] + f["h"])
            if s["x"] - f["w"] <= cx <= s["x"] + s["w"] + f["w"] and -2 <= above < med:
                nx = min(s["x"], f["x"]); ny = min(s["y"], f["y"])
                s["w"] = max(s["x"]+s["w"], f["x"]+f["w"]) - nx
                s["h"] = max(s["y"]+s["h"], f["y"]+f["h"]) - ny
                s["x"], s["y"] = nx, ny
                used.add(i)
    return stems + [f for i, f in enumerate(frags) if i not in used]

def merge_stacked(comps, max_gap=14):
    """Merge comps whose x-intervals overlap >55% and y-gap is small —
    rejoins letters split horizontally by scan artifacts."""
    hs = sorted(c["h"] for c in comps)
    med = hs[len(hs)//2] if hs else 0
    changed = True
    while changed:
        changed = False
        comps.sort(key=lambda c: (c["x"], c["y"]))
        for i, a in enumerate(comps):
            for j, b in enumerate(comps):
                if i == j: continue
                if min(a["h"], b["h"]) < med * 0.33:
                    continue  # small piece -> handled by merge_dots/punct
                ov = min(a["x"]+a["w"], b["x"]+b["w"]) - max(a["x"], b["x"])
                if ov <= 0 or ov < 0.55 * min(a["w"], b["w"]):
                    continue
                gap = max(b["y"], a["y"]) - min(a["y"]+a["h"], b["y"]+b["h"])
                if 0 < gap <= max_gap or gap <= 0 and ov > 0:
                    nx = min(a["x"], b["x"]); ny = min(a["y"], b["y"])
                    a["w"] = max(a["x"]+a["w"], b["x"]+b["w"]) - nx
                    a["h"] = max(a["y"]+a["h"], b["y"]+b["h"]) - ny
                    a["x"], a["y"], a["area"] = nx, ny, a["area"] + b["area"]
                    comps.pop(j)
                    changed = True
                    break
            if changed: break
    return comps

def main(pbm, text, outdir, min_h=10):
    im = Image.open(pbm).convert("L")
    ink = (np.array(im) < 128).astype(np.uint8)
    H, W = ink.shape
    comps = components(pbm)
    comps = [c for c in comps if c["h"] >= min_h and c["w"] >= 2 and c["area"] >= 8]
    if not comps:
        print("no comps"); return

    # merge dots + vertically-split letters, then split wide merges
    comps = merge_stacked(comps)
    comps = merge_dots(comps)
    comps.sort(key=lambda c: c["x"])
    est_w = max(6, np.median([c["w"] for c in comps]))
    comps = split_wide(comps, ink, est_w)
    comps.sort(key=lambda c: c["x"])

    chars = [c for c in text if c != " "]
    # word boundaries in text vs x-gaps in comps
    comp_groups = [[comps[0]]]
    for c in comps[1:]:
        if c["x"] - (comp_groups[-1][-1]["x"] + comp_groups[-1][-1]["w"]) > est_w * 0.55:
            comp_groups.append([c])
        else:
            comp_groups[-1].append(c)
    words = text.split(" ")
    print(f"{len(comps)} comps, {len(comp_groups)} groups; text: {len(chars)} chars, {len(words)} words")
    if len(comp_groups) != len(words):
        print(f"  GROUP MISMATCH ({len(comp_groups)} vs {len(words)}) — mapping by global order")
        # fall back: align everything flat
        comp_groups = [comps]; words = [text.replace(" ", "")]

    os.makedirs(outdir, exist_ok=True)
    mapping = {}
    idx = 0
    for w, grp in zip(words, comp_groups):
        wchars = [c for c in w]
        if len(wchars) != len(grp):
            print(f"  '{w}': {len(grp)} comps != {len(wchars)} chars — skipped")
            idx += len(grp); continue
        for c, g in zip(wchars, grp):
            fn = f"ch_{idx:03d}_{ord(c):04x}.png"
            pad = 4
            crop = im.crop((max(0,g["x"]-pad), max(0,g["y"]-pad),
                            min(W,g["x"]+g["w"]+pad), min(H,g["y"]+g["h"]+pad)))
            crop.save(os.path.join(outdir, fn))
            mapping[fn] = c
            idx += 1
        print(f"  '{w}': mapped")
    json.dump(mapping, open(os.path.join(outdir, "map.json"), "w"), indent=1)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 10)
