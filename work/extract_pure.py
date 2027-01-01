#!/usr/bin/env python3
"""Re-extract glyph PNGs containing ONLY the target component's pixels.

align.py/harvest.py crops are bbox+pad rectangles: neighbor ink (apostrophes,
commas, adjacent letters) that overlaps the rectangle contaminates the glyph.
Here we label the binarized page ourselves (two-pass union-find) and keep only
labels whose centroid falls inside the target comp's bbox.

Emits glyphs/pure/<src>/ch_NNN_XXXX.png + pool.json (char -> file, height).
"""
import sys, os, json, glob
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import align
from collections import deque

def label_image(ink):
    """Two-pass union-find labeling, 8-connectivity. Returns label array."""
    H, W = ink.shape
    lab = np.zeros((H, W), dtype=np.int32)
    parent = [0]
    def find(a):
        while parent[a] != a:
            parent[a] = parent[a]; a = parent[a]
        return a
    nxt = 1
    for y in range(H):
        row = ink[y]
        for x in np.nonzero(row)[0]:
            nb = set()
            for dy, dx in ((0,-1),(-1,-1),(-1,0),(-1,1)):
                ny, nx = y+dy, x+dx
                if 0 <= ny < H and 0 <= nx < W and lab[ny,nx]:
                    nb.add(find(int(lab[ny,nx])))
            if not nb:
                lab[y,x] = nxt; parent.append(nxt); nxt += 1
            else:
                m = min(nb)
                lab[y,x] = m
                for o in nb:
                    if o != m: parent[o] = m
    for y in range(H):
        for x in np.nonzero(ink[y])[0]:
            lab[y,x] = find(int(lab[y,x]))
    return lab

def comp_map_for(src):
    """Return list of (target_bbox or None, char) — comp-index maps."""
    MP = f'glyphs/{src}/map.json'
    m = json.load(open(MP))
    # contiguous align.py dirs: filename number == comp index
    idxs = sorted(int(f.split('_')[1]) for f in m)
    contiguous = all(f'ch_{i:03d}_{ord(json.load(open(MP))[f"ch_{i:03d}_"+f.split("_")[2]]):04x}.png' == f for i,f in enumerate(sorted(m))) if False else None
    return m

MANUAL = {
 'mc_campbell': [(0,'C'),(2,'p'),(3,'b'),(7,'3'),(9,'N')],
 'mc_comfort': [(2,'o'),(3,'m'),(4,'f'),(8,'b'),(9,'l'),(10,'e')],
 'mc_find501': [(0,'F'),(5,'5'),(6,'0'),(7,'1'),(8,'l'),(9,'a'),(10,'b'),(11,'e'),(12,'l')],
 'mc_hell': [(1,'H'),(1,'e'),(2,"'"),(3,'l'),(4,'l'),(6,'s'),(7,'a'),(8,'y')],   # comp1 splits L->R: H then e
 'mc_make': [(0,'M'),(1,'a'),(2,'k'),(3,'e'),(4,'t'),(5,'h'),(6,'e'),(7,'S')],
 'mc_ok': [(2,'O'),(3,'K'),(5,'e'),(6,'d'),(7,'C')],
 'mc_ouragents': [(1,'u'),(2,'r'),(3,'a'),(4,'g'),(5,'e'),(6,'n'),(7,'t'),(8,'s'),(9,'k'),(10,'e'),(11,'e')],
 'mc_punch': [(0,'P'),(1,'u'),(2,'n'),(3,'c'),(4,'h'),(5,'-'),(6,'c'),(7,'a'),(8,'r')],
 'mc_roulette': [(0,'R')],
 'mc_save': [(2,'$'),(4,'5'),(4,'0'),(7,'$'),(8,'7'),(8,'0')],                  # comps 4,8 split L->R
 'mc_triple': [(0,'T'),(1,'r'),(2,'i'),(3,'p'),(4,'l'),(5,'e'),(6,'D'),(7,'a')],
 'mc_youdlike': [(0,'y'),(1,'o'),(2,'u'),(3,"'"),(5,'d'),(7,'e'),(8,'u'),(9,'s')],
 'mc_youre': [(0,'Y'),(1,'o'),(2,'u'),(3,"'"),(5,'w'),(6,'o')],
}

def get_comps(pbm, ink):
    comps = align.components(pbm)
    comps = [c for c in comps if c['h']>=10 and c['w']>=2 and c['area']>=8]
    comps = align.merge_stacked(comps); comps = align.merge_dots(comps)
    comps.sort(key=lambda c: c['x'])
    est_w = max(6, np.median([c['w'] for c in comps]))
    comps = align.split_wide(comps, ink, est_w)
    comps.sort(key=lambda c: c['x'])
    return comps

def split_cols(c, n, ink):
    """Same min-ink column split as harvest.py."""
    col = ink[c['y']:c['y']+c['h'], c['x']:c['x']+c['w']].sum(axis=0)
    order = np.argsort(col); cuts=[]
    for i in order:
        if all(abs(i-k) >= c['w']/(n+1) for k in cuts): cuts.append(i)
        if len(cuts)==n-1: break
    xs=[0]+sorted(cuts)+[c['w']]
    out=[]
    for a,b in zip(xs,xs[1:]):
        piece=ink[c['y']:c['y']+c['h'], c['x']+a:c['x']+b]
        rows=np.where(piece.sum(axis=1)>0)[0]; cols=np.where(piece.sum(axis=0)>0)[0]
        if len(rows)==0: continue
        out.append(dict(x=c['x']+a+cols[0], y=c['y']+rows[0], w=cols[-1]-cols[0]+1, h=rows[-1]-rows[0]+1))
    return out

def extract(src):
    pbm = f'crops/{src}.pbm'
    im = Image.open(pbm).convert('L')
    ink = (np.array(im) < 128).astype(np.uint8)
    comps = get_comps(pbm, ink)
    lab = label_image(ink)
    # centroids per label
    cents = {}
    for l in np.unique(lab)[1:]:
        ys, xs = np.nonzero(lab == l)
        cents[l] = (xs.mean(), ys.mean(), xs.min(), ys.min(), xs.max(), ys.max())
    def labels_in(bb):
        out=[]
        for l,(cx,cy,x0,y0,x1,y1) in cents.items():
            if bb['x']-2 <= cx <= bb['x']+bb['w']+2 and bb['y']-2 <= cy <= bb['y']+bb['h']+2:
                out.append(l)
        return out

    # resolve entries: (comp_idx, char) possibly repeated -> split pieces
    entries = []
    if src in MANUAL:
        spec = MANUAL[src]
        i = 0
        while i < len(spec):
            idx, ch = spec[i]
            if i+1 < len(spec) and spec[i+1][0] == idx:      # same idx repeated -> split
                group = [(idx,ch)]
                while i+1 < len(spec) and spec[i+1][0] == idx:
                    i += 1; group.append(spec[i])
                pieces = split_cols(comps[idx], len(group), ink)
                for ( _ , c2), g in zip(group, pieces):
                    entries.append((g, c2, comps[idx]))
                i += 1
            else:
                entries.append((comps[idx], ch, comps[idx])); i += 1
    else:
        m = json.load(open(f'glyphs/{src}/map.json'))
        for fn, ch in m.items():
            idx = int(fn.split('_')[1])
            entries.append((comps[idx], ch, comps[idx]))

    outdir = f'glyphs/pure/{src}'
    os.makedirs(outdir, exist_ok=True)
    mapping = {}
    n = 0
    for bb, ch, _ in entries:
        labs = labels_in(bb)
        if not labs: print(f'  {src} WARN no labels for {ch}'); continue
        mask = np.isin(lab[bb['y']:bb['y']+bb['h'], bb['x']:bb['x']+bb['w']], labs)
        sub = mask.astype(np.uint8)
        rows = np.where(sub.sum(axis=1)>0)[0]; cols = np.where(sub.sum(axis=0)>0)[0]
        if len(rows)==0: continue
        y0,y1,x0,x1 = rows[0],rows[-1]+1,cols[0],cols[-1]+1
        piece = (1 - sub[y0:y1, x0:x1]) * 255          # black glyph on white
        fn = f'ch_{n:03d}_{ord(ch):04x}.png'
        Image.fromarray(piece.astype(np.uint8),'L').save(f'{outdir}/{fn}')
        mapping[fn] = ch; n += 1
    json.dump(mapping, open(f'{outdir}/map.json','w'), indent=1)
    print(f'{src}: {n} pure glyphs')

if __name__ == '__main__':
    for d in sorted(glob.glob('glyphs/mc_*')):
        src = os.path.basename(d)
        if not os.path.exists(f'glyphs/{src}/map.json') or not json.load(open(f'glyphs/{src}/map.json')):
            continue
        extract(src)
