#!/usr/bin/env python3
"""Manual-map glyph harvester: crops chosen comps to char-named PNGs.

Usage: harvest.py <name> <bw.pbm> '<map>'
  map syntax: "0:C 2:p 3:b" -> comp idx to char
              "4=5,0"      -> split comp 4 into 2 pieces -> chars '5','0'
Splits cut at the lowest-ink column. Writes ch_NNN.png + map.json to glyphs/<name>/.
"""
import sys, os, json, re
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import align

def get_comps(pbm, ink):
    comps = align.components(pbm)
    comps = [c for c in comps if c['h'] >= 10 and c['w'] >= 2 and c['area'] >= 8]
    comps = align.merge_stacked(comps)
    comps = align.merge_dots(comps)
    comps.sort(key=lambda c: c['x'])
    est_w = max(6, np.median([c['w'] for c in comps]))
    comps = align.split_wide(comps, ink, est_w)
    comps.sort(key=lambda c: c['x'])
    return comps

def split_comp(c, n, ink):
    """Split comp into n pieces at the n-1 lowest-ink columns."""
    col = ink[c['y']:c['y']+c['h'], c['x']:c['x']+c['w']].sum(axis=0)
    order = np.argsort(col)
    cuts = []
    for i in order:
        if all(abs(i - k) >= c['w'] / (n + 1) for k in cuts):
            cuts.append(i)
        if len(cuts) == n - 1:
            break
    xs = [0] + sorted(cuts) + [c['w']]
    out = []
    for a, b in zip(xs, xs[1:]):
        piece = ink[c['y']:c['y']+c['h'], c['x']+a:c['x']+b]
        rows = np.where(piece.sum(axis=1) > 0)[0]
        cols = np.where(piece.sum(axis=0) > 0)[0]
        if len(rows) == 0:
            continue
        out.append(dict(x=c['x']+a+cols[0], y=c['y']+rows[0],
                        w=cols[-1]-cols[0]+1, h=rows[-1]-rows[0]+1))
    return out

def main(name, pbm, mapspec):
    im = Image.open(pbm).convert('L')
    ink = (np.array(im) < 128).astype(np.uint8)
    comps = get_comps(pbm, ink)
    outdir = f'glyphs/{name}'
    os.makedirs(outdir, exist_ok=True)
    mapping = {}
    n = 0
    for tok in mapspec.split():
        if '=' in tok:                      # split: "4=5,0"
            idx, chars = tok.split('=')
            idx = int(idx)
            chars = chars.split(',')
            pieces = split_comp(comps[idx], len(chars), ink)
            print(f'  comp {idx} split -> {len(pieces)} pieces for {chars}')
            for ch, g in zip(chars, pieces):
                fn = f'ch_{n:03d}_{ord(ch):04x}.png'
                pad = 4
                im.crop((max(0,g['x']-pad), max(0,g['y']-pad),
                         g['x']+g['w']+pad, g['y']+g['h']+pad)).save(f'{outdir}/{fn}')
                mapping[fn] = ch; n += 1
        else:
            idx, ch = tok.split(':')
            g = comps[int(idx)]
            fn = f'ch_{n:03d}_{ord(ch):04x}.png'
            pad = 4
            im.crop((max(0,g['x']-pad), max(0,g['y']-pad),
                     g['x']+g['w']+pad, g['y']+g['h']+pad)).save(f'{outdir}/{fn}')
            mapping[fn] = ch; n += 1
    json.dump(mapping, open(f'{outdir}/map.json', 'w'), indent=1)
    print(f'{name}: {n} glyphs -> {outdir}')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
