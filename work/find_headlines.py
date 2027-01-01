#!/usr/bin/env python3
"""Scan every page in 1967-ALL for bold display-size text lines.
Emits crops to work/headlines/ + a manifest.jsonl of candidates."""
import json, os, re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor

ROOT = "/home/nobby/life_mag_font_forge/1967-ALL"
OUT = "/home/nobby/life_mag_font_forge/work/headlines"

OBJ = re.compile(r"^\s*(\d+):\s+(\d+)x(\d+)\+(\d+)\+(\d+)\s+[\d.]+,[\d.]+\s+(\d+)\s+gray\((\d+)\)")

def components(bw, val=0):
    r = subprocess.run(
        ["magick", bw, "-define", "connected-components:verbose=true",
         "-connected-components", "4", "null:"],
        capture_output=True, text=True)
    objs = []
    for line in r.stdout.splitlines():
        m = OBJ.match(line)
        if m and m.group(7) == str(val):
            _, w, h, x, y, area, _ = m.groups()
            objs.append(dict(x=int(x), y=int(y), w=int(w), h=int(h),
                             area=int(area)))
    return objs

def lines_of(objs):
    """Cluster letter components into text lines: same y-band + small x-gap."""
    for o in objs:
        o["cy"] = o["y"] + o["h"] / 2
    lines = []  # each: {mem:[], cy, med, x0, x1}
    for o in sorted(objs, key=lambda o: o["cy"]):
        best = None
        for L in lines:
            if abs(o["cy"] - L["cy"]) > L["med"] * 0.5:
                continue
            # x-adjacent? (within ~1.6 median heights of the line's extent)
            if o["x"] <= L["x1"] + L["med"] * 1.6 and o["x"] + o["w"] >= L["x0"] - L["med"] * 1.6:
                if best is None or abs(o["cy"] - L["cy"]) < abs(o["cy"] - best["cy"]):
                    best = L
        if best is None:
            lines.append(dict(mem=[o], cy=o["cy"], med=o["h"],
                              x0=o["x"], x1=o["x"] + o["w"]))
        else:
            best["mem"].append(o)
            hs = sorted(m["h"] for m in best["mem"])
            best["med"] = hs[len(hs) // 2]
            best["cy"] = sum(m["cy"] for m in best["mem"]) / len(best["mem"])
            best["x0"] = min(best["x0"], o["x"])
            best["x1"] = max(best["x1"], o["x"] + o["w"])
    return [L["mem"] for L in lines]

def score_line(ln, pw):
    hs = sorted(o["h"] for o in ln)
    med = hs[len(hs)//2]
    if med < 14: return None                      # body text
    big = [o for o in ln if abs(o["h"]-med) <= med*0.45]
    if len(big) < 5 or len(big) < len(ln)*0.4: return None
    x0 = min(o["x"] for o in big); x1 = max(o["x"]+o["w"] for o in big)
    y0 = min(o["y"] for o in big); y1 = max(o["y"]+o["h"] for o in big)
    if x1 - x0 < med * 4: return None             # too short to be a line
    ink = sum(o["area"] for o in big)
    density = ink / ((x1-x0)*(y1-y0))
    if density > 0.55 or density < 0.10: return None  # solid art or hairlines
    return dict(bbox=(x0,y0,x1,y1), med=med, n=len(ln), density=round(density,3))

def process(path):
    issue = os.path.basename(os.path.dirname(path))
    page = os.path.splitext(os.path.basename(path))[0]
    try:
        bw = path + ".bw.pbm"
        subprocess.run(["magick", path, "-colorspace", "gray", "-threshold",
                        "58%", bw], check=True, capture_output=True)
        dims = subprocess.run(["identify", "-format", "%w %h", bw],
                              capture_output=True, text=True).stdout.split()
        pw, ph = int(dims[0]), int(dims[1])
        objs = [o for o in components(bw)
                if 10 <= o["h"] <= int(ph*0.2) and o["w"] <= o["h"]*2.5]
        os.unlink(bw)
        hits = []
        for i, ln in enumerate(lines_of(objs)):
            s = score_line(ln, pw)
            if not s: continue
            x0,y0,x1,y1 = s["bbox"]
            pad = 6
            crop = os.path.join(OUT, f"{issue}__{page}__L{i}.png")
            subprocess.run(["magick", path, "-crop",
                f"{min(x1+pad,pw)-max(x0-pad,0)}x{min(y1+pad,ph)-max(y0-pad,0)}+{max(x0-pad,0)}+{max(y0-pad,0)}",
                "+repage", crop], check=True, capture_output=True)
            hits.append(dict(issue=issue, page=page, line=i, crop=crop, **s))
        return hits
    except Exception as e:
        return [dict(issue=issue, page=page, error=str(e)[:100])]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    pages = []
    for d in sorted(os.listdir(ROOT)):
        dd = os.path.join(ROOT, d)
        if not os.path.isdir(dd): continue
        for f in sorted(os.listdir(dd)):
            if f.lower().endswith((".jpg", ".png")):
                pages.append(os.path.join(dd, f))
    print(f"{len(pages)} pages", file=sys.stderr)
    with open(os.path.join(OUT, "manifest.jsonl"), "w") as man:
        with ProcessPoolExecutor(12) as ex:
            done = 0
            for hits in ex.map(process, pages):
                for h in hits: man.write(json.dumps(h) + "\n")
                done += 1
                if done % 200 == 0: print(done, file=sys.stderr)
    print("done", file=sys.stderr)
