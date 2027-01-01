#!/usr/bin/env python3
"""Segment binarized headline crops into glyph bitmaps.

Usage: segment.py <bw.pbm> <outdir>
Emits glyph_NNN.png in reading order plus montage.png, and a manifest.
Uses ImageMagick -connected-components for labeling, then merges
dot/comma fragments onto their stems by geometry.
"""
import subprocess, sys, os, re, json
from PIL import Image

def components(pbm_path):
    """Return list of dicts {x,y,w,h,area} for black components."""
    out = subprocess.run(
        ["magick", pbm_path,
         "-define", "connected-components:verbose=true",
         "-define", "connected-components:area-threshold=8",
         "-connected-components", "8", "null:"],
        capture_output=True, text=True)
    comps = []
    # lines like:  77: 45x64+1328+188 1349.6,220.6 1721 gray(0)
    for line in out.stderr.splitlines() + out.stdout.splitlines():
        m = re.search(r"(\d+)x(\d+)\+(\d+)\+(\d+)\s+[\d.]+,[\d.]+\s+(\d+)\s+gray\((\d+)\)", line)
        if m and int(m.group(6)) == 0:
            w, h, x, y, area, _ = map(int, m.groups())
            comps.append({"x": x, "y": y, "w": w, "h": h, "area": area})
    return comps

def merge_fragments(comps, img_h):
    """Merge small upper fragments (i/j dots, quotes, umlauts) into the stem below."""
    comps = sorted(comps, key=lambda c: c["area"], reverse=True)
    if not comps:
        return []
    med_h = sorted(c["h"] for c in comps)[len(comps)//2]
    stems = [c for c in comps if c["h"] >= med_h * 0.6]
    frags = [c for c in comps if c["h"] < med_h * 0.6]
    merged = []
    used = set()
    for s in stems:
        x0, x1 = s["x"], s["x"] + s["w"]
        y0, y1 = s["y"], s["y"] + s["h"]
        for i, f in enumerate(frags):
            if i in used:
                continue
            cx = f["x"] + f["w"] / 2
            # dot: horizontally over stem, above it, small gap
            if x0 - f["w"] <= cx <= x1 + f["w"] and f["y"] + f["h"] <= y0 + med_h * 0.5 and y0 - (f["y"] + f["h"]) < med_h:
                s["x"] = min(s["x"], f["x"]); s["y"] = min(s["y"], f["y"])
                s["w"] = max(x1, f["x"] + f["w"]) - s["x"]
                s["h"] = max(y1, f["y"] + f["h"]) - s["y"]
                x0, x1, y0, y1 = s["x"], s["x"] + s["w"], s["y"], s["y"] + s["h"]
                used.add(i)
        merged.append(s)
    merged += [f for i, f in enumerate(frags) if i not in used]
    return merged

def main(pbm, outdir):
    os.makedirs(outdir, exist_ok=True)
    im = Image.open(pbm).convert("L")
    W, H = im.size
    px = im.load()
    comps = components(pbm)
    # split into text lines via horizontal projection
    rows = [0]*H
    for y in range(H):
        for x in range(W):
            if px[x, y] < 128:
                rows[y] += 1
    lines, cur = [], None
    for y, c in enumerate(rows):
        if c > 0 and cur is None:
            cur = [y, y]
        elif c > 0:
            cur[1] = y
        elif c == 0 and cur is not None and y - cur[1] > 4:
            lines.append(tuple(cur)); cur = None
    if cur: lines.append(tuple(cur))

    glyphs = []
    for ly0, ly1 in lines:
        lcomps = [c for c in comps if c["y"] + c["h"] > ly0 and c["y"] < ly1]
        lcomps = merge_fragments(lcomps, H)
        lcomps.sort(key=lambda c: c["x"])
        for c in lcomps:
            glyphs.append({**c, "line": lines.index((ly0, ly1))})

    manifest = []
    for i, g in enumerate(glyphs):
        pad = 6
        box = (max(0, g["x"]-pad), max(0, g["y"]-pad),
               min(W, g["x"]+g["w"]+pad), min(H, g["y"]+g["h"]+pad))
        crop = im.crop(box)
        fn = f"glyph_{i:03d}_L{g['line']}.png"
        crop.save(os.path.join(outdir, fn))
        manifest.append({"file": fn, "idx": i, "line": g["line"], **{k: g[k] for k in "xywh"}})

    # montage: glyphs side by side with index labels
    thumbs = []
    for m in manifest:
        t = Image.open(os.path.join(outdir, m["file"])).convert("RGB")
        t.thumbnail((64, 64))
        thumbs.append((m["idx"], t))
    if thumbs:
        mw = sum(t.width + 8 for _, t in thumbs) + 8
        mont = Image.new("RGB", (mw, 96), "white")
        x = 8
        for idx, t in thumbs:
            mont.paste(t, (x, 70 - t.height))
            x += t.width + 8
        mont.save(os.path.join(outdir, "montage.png"))
    json.dump(manifest, open(os.path.join(outdir, "manifest.json"), "w"), indent=1)
    print(f"{len(glyphs)} glyph components across {len(lines)} lines -> {outdir}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
