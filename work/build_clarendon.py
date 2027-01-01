#!/usr/bin/env python3
"""Assemble MissClarendon.otf from harvested char PNGs across all sources.

For each char, picks the instance with the largest pixel height (cleanest
trace). Also merges select shorty glyphs (x, comma, quotes) via SHORTY_MAP.
Traces PNG->PBM->SVG via potrace, then fontforge -> OTF.
"""
import subprocess, os, json, glob, sys

WORK = "/home/nobby/life_mag_font_forge/work"
SVG_DIR = f"{WORK}/svg/clarendon"
OUT = f"{WORK}/clarendon/MissClarendon.otf"

# char class -> top y (em=1000, baseline=0). CAP top=700, X top=450.
def cls(c):
    if c in "\u201c\u201d'": return "Q"
    if c in ",.": return "BOT"
    if c == "-": return "MID"
    if c.isdigit() or c == "$" or c.isupper() or c in "hkltfbdij": return "CAP"
    return "X"

# Preferred source dir per char (cleanest instances; tallest-px default picks
# up contaminated crops).
PICKS = {"e": "mc_everybody", "i": "mc_write", "w": "mc_wasnt", "c": "mc_punch",
         "5": "mc_find501", "0": "mc_find501", "1": "mc_find501",
         "r": "mc_punch", ".": "mc_everybody"}

def gather_pool():
    pool = {}  # ch -> (height, png_path)
    for d in sorted(glob.glob(f"{WORK}/glyphs/pure/mc_*/map.json")):
        src = os.path.dirname(d)
        name = os.path.basename(src)
        for fn, ch in json.load(open(d)).items():
            p = os.path.join(src, fn)
            from PIL import Image
            h = Image.open(p).size[1]
            if PICKS.get(ch) == name:
                pool[ch] = (h, p)
            elif ch not in pool or (h > pool[ch][0] and PICKS.get(ch) is None):
                pool.setdefault(ch, (h, p))
                if ch not in PICKS and h > pool[ch][0]:
                    pool[ch] = (h, p)
    return pool

def shorty_extras(want):
    """Pull extra chars from the shorty glyph set via its idx->char map."""
    from trace_build import SHORTY_MAP, uniq_map
    man = json.load(open(f"{WORK}/glyphs/shorty/manifest.json"))
    out = {}
    for idxs, ch in uniq_map(SHORTY_MAP).items():
        if ch not in want:
            continue
        if isinstance(idxs, tuple):
            a, b = idxs
            ga, gb = man[a], man[b]
            x0 = min(ga["x"], gb["x"]); y0 = min(ga["y"], gb["y"])
            x1 = max(ga["x"]+ga["w"], gb["x"]+gb["w"]); y1 = max(ga["y"], gb["y"]+gb["h"])
            png = os.path.join(SVG_DIR, f"g{a}_{b}.png")
            subprocess.run(["magick", f"{WORK}/crops/shorty_headline_bw.pbm", "-crop",
                            f"{x1-x0+20}x{y1-y0+20}+{x0-10}+{y0-10}", "+repage", png], check=True)
            out[ch] = png
        else:
            out[ch] = os.path.join(f"{WORK}/glyphs/shorty", man[idxs]["file"])
    return out

def trace(png, svg):
    pbm = svg + ".pbm"
    subprocess.run(["magick", png, "-colorspace", "Gray", "-threshold", "60%", pbm], check=True)
    subprocess.run(["potrace", pbm, "-s", "-o", svg], check=True)

def main():
    os.makedirs(SVG_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    pool = gather_pool()
    # shorty fills: x, comma, quotes, period fallback
    for ch, png in shorty_extras(set("x,\"'\u201c\u201d") - set(pool)).items():
        pool[ch] = (0, png)
    print("charset:", "".join(sorted(pool)))

    entries = []
    for ch, (h, png) in sorted(pool.items()):
        svg = os.path.join(SVG_DIR, f"g_{ord(ch):04x}.svg")
        trace(png, svg)
        entries.append((ch, svg, cls(ch)))

    cap_svg = next(s for c, s, _ in entries if c.isupper())
    script = f'''
import fontforge
f = fontforge.font()
f.encoding = "UnicodeFull"
f.familyname = "MissClarendon"
f.fontname = "MissClarendon-Regular"
f.fullname = "MissClarendon Regular"
f.em = 1000
f.ascent = 800; f.descent = 200
capg = f.createChar(0xE000)
capg.importOutlines("{cap_svg}")
CAP_H = capg.boundingBox()[3] - capg.boundingBox()[1]
K = 700.0 / CAP_H
f.removeGlyph(capg)
TOPS = {{"CAP": 700, "X": 450, "Q": 700, "BOT": 0, "MID": 300}}
sp = f.createChar(32)
sp.width = 260
'''
    for ch, svg, kls in entries:
        script += f'''
g = f.createChar({ord(ch)})
g.importOutlines("{svg}")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["{kls}"]
{"g.transform((1,0,0,1,0,top-ih))" if kls != "BOT" else ""}
{"g.transform((1,0,0,1,0,top-ih/2))" if kls == "MID" else ""}
g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45
'''
    script += f'''
f.generate("{OUT}")
print("wrote {OUT}")
'''
    sp = os.path.join(SVG_DIR, "build.py")
    open(sp, "w").write(script)
    r = subprocess.run(["fontforge", "-lang=py", "-script", sp], capture_output=True, text=True)
    print(r.stdout[-1500:], r.stderr[-800:])

if __name__ == "__main__":
    main()
