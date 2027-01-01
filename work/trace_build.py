#!/usr/bin/env python3
"""Trace segmented glyphs to SVG and build an OTF via fontforge.

Mapping is per-source: (source_name, component_idx) -> char.
Quote pairs are grouped spans in the same line.
"""
import subprocess, os, sys, json

VENV = "/home/nobby/life_mag_font_forge/.venv"
WORK = "/home/nobby/life_mag_font_forge/work"

# glyph assignments: file idx -> unicode char
SHORTY_MAP = {
    (1, 2): "\u201c",            # open double quote (two marks)
    3: "S", 4: "h", 5: "o", 6: "r", 7: "t", 8: "y",
    (9, 10): "\u201d",           # close double quote
    11: "n", 12: "e", 13: "e2", 14: "d", 15: "s",
    16: "a",
    17: "s2", 18: "u", 19: "g", 20: "a2", 21: "r2", 22: "l", 23: "e3", 24: "s3", 25: "s4", 26: ",",
    27: "e4", 28: "n2", 29: "e5", 30: "r3", 31: "g2", 32: "y2", 33: "-",
    34: "l2", 35: "e6", 36: "s5", 37: "s6",
    38: "s7", 39: "o2", 40: "f", 41: "t2",
    42: "d2", 43: "r4", 44: "i", 45: "n3", 46: "k",
    47: "l3", 48: "i2", 49: "k2", 50: "e7", 51: "a3",
    52: "f2", 53: "o3", 54: "x",
    55: "n4", 56: "e8", 57: "e9", 58: "d3", 59: "s8", 60: "a4",
    61: "d4", 62: "o4", 63: "g3",
    64: "w", 65: "h2", 66: "i3", 67: "s9", 68: "t3", 69: "l4", 70: "e10", 71: ".",
}
# strip the dup-tag suffixes like "e2" -> keep the *first* occurrence of each char
def uniq_map(m):
    out = {}
    for k, v in m.items():
        ch = v[0] if len(v) > 1 and v[1:].isdigit() else v
        if ch not in out.values():
            out[k] = ch
    return out

BLOWUP_MAP = {
    0: "T", 1: "h", 2: "e", 3: "S", 4: "c", 5: "e2", 6: "n", 7: "e3", 8: "s",
    9: "T2", 10: "h2", 11: "a", 12: "t", 13: "L", 14: "o", 15: "s2", 16: "t2",
    17: "'", 18: "B", 19: "l", 20: "o2", 21: "w", 22: "-", 23: "U", 24: "P", 25: ",",
    26: "t3", 27: "h3", 28: "e4", 29: "S2", 30: "e5", 31: "a2", 32: "l2",
}

def trace(png_path, svg_path, pbm_path):
    subprocess.run(["magick", png_path, "-threshold", "60%", pbm_path], check=True)
    subprocess.run(["potrace", pbm_path, "-s", "-o", svg_path], check=True)

def build(source, mapping, glyphs_dir, svg_dir, out_otf, cap_px, name, family):
    os.makedirs(svg_dir, exist_ok=True)
    script = f'''
import fontforge, os
f = fontforge.font()
f.encoding = "UnicodeFull"
f.familyname = "{family}"
f.fontname = "{name}"
f.fullname = "{name}"
f.em = 1000
f.ascent = 800; f.descent = 200
'''
    man = json.load(open(os.path.join(glyphs_dir, "manifest.json")))
    # per-line baselines: median ink-bottom, in source-bitmap px
    bottoms = {}
    for m in man:
        bottoms.setdefault(m["line"], []).append(m["y"] + m["h"])
    baseline = {ln: sorted(v)[len(v) // 2] for ln, v in bottoms.items()}

    def cls(c):
        if c in "\u201c\u201d'": return "Q"   # quotes: top at cap height
        if c in ",.": return "BOT"            # sit on baseline
        if c in "-": return "MID"             # centered ~x-height middle
        if c.isupper() or c in "hkltfbdij": return "CAP"
        return "X"                            # a,c,e,m,n,o,r,s,u,v,w,x,z and descenders g,p,q,y
    # measure cap height inside the script for a uniform scale
    entries = []
    for idxs, ch in uniq_map(mapping).items():
        if isinstance(idxs, tuple):
            a, b = idxs
            ga, gb = man[a], man[b]
            x0 = min(ga["x"], gb["x"]); y0 = min(ga["y"], gb["y"])
            x1 = max(ga["x"]+ga["w"], gb["x"]+gb["w"]); y1 = max(ga["y"], gb["y"]+gb["h"])
            png = os.path.join(svg_dir, f"g{a}_{b}.png")
            crop_src = f"/home/nobby/life_mag_font_forge/work/crops/{source}_headline_bw.pbm"
            subprocess.run(["magick", crop_src, "-crop",
                            f"{x1-x0+20}x{y1-y0+20}+{x0-10}+{y0-10}", "+repage", png], check=True)
        else:
            png = os.path.join(glyphs_dir, man[idxs]["file"])
        svg = os.path.join(svg_dir, f"g_{ord(ch):04x}.svg")
        trace(png, svg, svg + ".pbm")
        entries.append((ch, svg, cls(ch)))

    cap_svg = next(s for c, s, _ in entries if c.isupper())
    script += f'''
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
{"g.transform((1,0,0,1,0,0))" if kls == "BOT" else ""}
ih = (bb[3]-bb[1]) * K
top = TOPS["{kls}"]
{"g.transform((1,0,0,1,0,top-ih))" if kls != "BOT" else ""}
{"g.transform((1,0,0,1,0,top-ih/2))" if kls == "MID" else ""}
g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45
'''
    script += f'''
f.generate("{out_otf}")
print("wrote {out_otf}")
'''
    script_path = os.path.join(svg_dir, "build.py")
    open(script_path, "w").write(script)
    r = subprocess.run(["fontforge", "-lang=py", "-script", script_path], capture_output=True, text=True)
    print(r.stdout[-800:], r.stderr[-800:])

if __name__ == "__main__":
    build("shorty", SHORTY_MAP, f"{WORK}/glyphs/shorty", f"{WORK}/svg/shorty",
          f"{WORK}/LIFESlab-Bold.otf", cap_px=68, name="LIFESlab-Bold", family="LIFESlab")
    build("blowup", BLOWUP_MAP, f"{WORK}/glyphs/blowup", f"{WORK}/svg/blowup",
          f"{WORK}/LIFESlab-Text.otf", cap_px=55, name="LIFESlab-Text", family="LIFESlab")
