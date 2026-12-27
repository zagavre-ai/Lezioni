#!/usr/bin/env python3
"""Ridisegno vettoriale dei cartamodelli (Supporto B, Laboratori 12).
Rilevamento geometrico: fondi piatti -> poligoni; linee -> assi (scheletro) con spessore e colore misurati;
scritte -> veri <text> (Figtree) posizionati sulla scritta originale. Nessun potrace."""
import sys, json, base64, io, math, os
import numpy as np, cv2
from PIL import Image, ImageFont
from skimage.morphology import skeletonize
from scipy import ndimage as ndi

BOXD = '/tmp/claude-0/s/751120197615/scratchpad/boxes'
K = 4  # fattore di ingrandimento di lavoro
FONTS = os.path.join(os.path.dirname(__file__), '..', '..', 'kit', 'caratteri')
FONTFILE = {400: 'Figtree-Regular.ttf', 500: 'Figtree-Medium.ttf', 600: 'Figtree-SemiBold.ttf',
            700: 'Figtree-Bold.ttf', 800: 'Figtree-ExtraBold.ttf'}
WHITE = np.array([255, 255, 255], float)

def load(path):
    return np.array(Image.open(path).convert('RGB'), float)

def up(img, k=K):
    h, w = img.shape[:2]
    return cv2.resize(img.astype(np.float32), (w * k, h * k), interpolation=cv2.INTER_LANCZOS4).clip(0, 255).astype(float)

def hexc(c): return '#%02x%02x%02x' % tuple(int(round(v)) for v in c)

def blend_t(img, base, col):
    """coverage t della linea 'col' sullo sfondo 'base', residuo."""
    d = col - base
    dd = float((d * d).sum())
    v = img - base
    t = (v @ d) / dd
    res = np.linalg.norm(v - np.clip(t, 0, 1)[..., None] * d, axis=-1)
    return t, res

# ------------------------------------------------------------------ testo
def ink_mask(img, bg, ink, tol=45, tmin=0.3):
    t, res = blend_t(img, np.array(bg, float), np.array(ink, float))
    return (t > tmin) & (res < tol), np.clip(t, 0, 1)

def erase_text(img, items):
    out = img.copy()
    found = []
    for it in items:
        x0, y0, x1, y1 = it['box']
        sub = out[y0:y1, x0:x1]
        bg = it['bg']
        m, t = ink_mask(sub, bg, it['ink'], it.get('tol', 45), it.get('tmin', 0.3))
        m_full = m.copy()
        if not it.get('keep_border'):
            lab_, n_ = ndi.label(m, structure=np.ones((3, 3)))
            for k in range(1, n_ + 1):
                ys, xs = np.nonzero(lab_ == k)
                if ys.min() == 0 or xs.min() == 0 or ys.max() == m.shape[0] - 1 or xs.max() == m.shape[1] - 1:
                    m[lab_ == k] = False
            if not m.any():
                print('  avviso: %r tutto a contatto col bordo, uso la box intera' % str(it['s'])[:20]); m = m_full
        found.append((m, t))
    # cancella dopo aver misurato tutto
    for it, (m, t) in zip(items, found):
        x0, y0, x1, y1 = it['box']
        md = ndi.binary_dilation(m, iterations=it.get('grow', 1))
        out[y0:y1, x0:x1][md] = np.array(it['bg'], float)
    return out, found

def split_lines(m):
    rows = m.any(axis=1)
    segs, s = [], None
    for i, r in enumerate(rows):
        if r and s is None: s = i
        if not r and s is not None: segs.append((s, i)); s = None
    if s is not None: segs.append((s, len(rows)))
    # unisci segmenti separati da <2 px (accenti, i, j)
    mer = []
    for a in segs:
        if mer and a[0] - mer[-1][1] < 2: mer[-1] = (mer[-1][0], a[1])
        else: mer.append(a)
    return mer

def subpix_bbox(m, t):
    ys, xs = np.nonzero(m)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1

def font_for(weight, size):
    return ImageFont.truetype(os.path.join(FONTS, FONTFILE[weight]), int(round(size * 10)))

def fit_text(s, w_meas, h_meas, weight, mode='height'):
    """Ritorna (size, ink-bbox dell'ink a size, advance) per far combaciare la scritta."""
    f = font_for(weight, 10)
    l, t, r, b = f.getbbox(s, anchor='ls')  # a size 10 (px*10)
    iw, ih = (r - l) / 10.0, (b - t) / 10.0   # a size 10 px -> scalato /10 -> size 10? f e' a 100px
    # f e' a 100 px: bbox/10 = bbox a 10 px
    return f, (l / 10.0, t / 10.0, r / 10.0, b / 10.0)

def text_svg(it, found, used_chars, min_size=0):
    """Una voce di testo: it['s'] (una riga o piu' righe in lista). Ritorna lista di <text>."""
    x0, y0, x1, y1 = it['box']
    m, t = found
    lines = it['s'] if isinstance(it['s'], list) else [it['s']]
    rot = it.get('rot', 0)
    if rot:  # ruota la maschera in orizzontale
        m = np.rot90(m, 1 if rot == -90 else -1)
    if not m.any(): raise SystemExit('testo senza inchiostro: %r box=%s' % (lines[0][:30], it['box']))
    segs = split_lines(m) if len(lines) > 1 else [(m.any(axis=1).nonzero()[0].min(), m.any(axis=1).nonzero()[0].max() + 1)]
    if len(segs) != len(lines) and len(lines) > 1:   # righe a contatto: taglia sui minimi di inchiostro
        a_, b_ = segs[0][0], segs[-1][1]; prof = m[a_:b_].sum(1).astype(float); nl = len(lines); cuts = []
        pitch = len(prof) / nl
        for q in range(1, nl):
            c0 = int(round(pitch * q)); lo, hi = max(1, int(c0 - pitch * 0.38)), min(len(prof) - 1, int(c0 + pitch * 0.38) + 1)
            cuts.append(a_ + lo + int(np.argmin(prof[lo:hi])))
        edges = [a_] + cuts + [b_]
        segs = [(edges[i], edges[i + 1]) for i in range(nl)]
    if len(segs) != len(lines):
        raise SystemExit('testo %r: righe trovate %d attese %d' % (lines[0][:30], len(segs), len(lines)))
    out = []
    wt = it.get('weight', 400)
    blk = None
    if it.get('block'):
        fb = font_for(wt, 10); szs = []; bl = []
        for (ya, yb), s_ in zip(segs, lines):
            cols = m[ya:yb].any(axis=0).nonzero()[0]
            l_, tp_, r_, b_ = fb.getbbox(s_, anchor='ls')
            szs.append((cols.max() + 1 - cols.min()) / ((r_ - l_) / 100.0)); bl.append(yb - b_ / 100.0 * 1.0)
        csz = float(np.median(szs))
        xmins = [m[ya:yb].any(axis=0).nonzero()[0].min() for (ya, yb) in segs]
        blk_x0 = int(min(xmins))
        base = []
        for (ya, yb), s_ in zip(segs, lines):
            l_, tp_, r_, b_ = fb.getbbox(s_, anchor='ls'); base.append(yb - b_ / 100.0 * csz)
        ii = np.arange(len(base)); co = np.polyfit(ii, base, 1) if len(base) > 2 else None
        blk = (csz, [float(np.polyval(co, i)) if co is not None else base[i] for i in ii], blk_x0)
    for (ya, yb), s in zip(segs, lines):
        sub = m[ya:yb]
        cols = sub.any(axis=0).nonzero()[0]
        xa, xb = cols.min(), cols.max() + 1
        # bordo subpixel: usa copertura
        tt = t if not rot else np.rot90(t, 1 if rot == -90 else -1)
        wmeas, hmeas = xb - xa, yb - ya
        f = font_for(wt, 10)  # 100 px
        l, tp, r, b = f.getbbox(s, anchor='ls')
        fw, fh = (r - l) / 100.0, (b - tp) / 100.0   # per 1 px di size
        size_h = hmeas / fh
        size_w = wmeas / fw
        if it.get('at'):
            xa, yb = it['at'][0] - x0, it['at'][1] - y0
            sz_ = it.get('size') or size_h
            xb = xa + fw * sz_; ya = yb - fh * sz_; wmeas = xb - xa; hmeas = yb - ya
            size_h = size_w = sz_
        size = it.get('size') or min(size_h, size_w * it.get('wfit', 1.04))
        if it.get('fit') == 'width': size = size_w
        size = max(size, min_size)
        adv = f.getlength(s) / 100.0 * size
        inkw = fw * size
        # posizione: ink sinistro = xa ; baseline: ink basso = yb  (ink basso a size = b/100*size sopra/sotto baseline)
        bx = xa - (l / 100.0) * size
        by = yb - (b / 100.0) * size
        if blk:
            size = blk[0]; by = blk[1][lines.index(s) if lines.count(s) == 1 else segs.index((ya, yb))]
            adv = f.getlength(s) / 100.0 * size; inkw = fw * size
            if xa - blk[2] > 1.5: wmeas = -1; xa = blk[2]   # inizio riga mancato dal rilievo: margine sinistro del blocco
            bx = xa - (l / 100.0) * size
        # centra se la scritta ingrandita (min_size) deborda: tiene il centro
        if (size > min(size_h, size_w * 1.04) * 1.02 or it.get('center')) and not blk:
            cx = (xa + xb) / 2; cy = (ya + yb) / 2
            bx = cx - (l / 100.0) * size - inkw / 2
            by = cy + (-(tp + b) / 200.0) * size * 0 + ((b + tp) / -200.0) * size * -1 * 0
            by = cy - ((tp + b) / 200.0) * size
        # lunghezza: adatta lo spazio fra lettere se la scritta originale e' piu' larga/stretta (entro 12%)
        attrs = ''
        ratio = wmeas / inkw if wmeas > 0 else 1.0
        if abs(ratio - 1) > 0.02 and not it.get('free'):
            if 0.9 < ratio < 1.15 and len(s) > 3:
                attrs = ' textLength="%.2f" lengthAdjust="spacing"' % (adv * ratio)
            elif not blk:
                bx += (wmeas - inkw) / 2   # centra nel riquadro misurato
        if os.environ.get('VECDBG'): print('  testo %-12r x %.1f-%.1f y %.1f-%.1f  size %.1f (h %.1f w %.1f)' % (s[:12], x0 + xa, x0 + xb, y0 + ya, y0 + yb, size, size_h, size_w))
        # coordinate nell'immagine originale (x0,y0 della box)
        if rot == 0:
            X, Y = x0 + bx, y0 + by
            tr = ''
        elif rot == -90:   # scritta che sale (ruotata -90): m = rot90(m,1)
            # punto (u,v) nella maschera ruotata -> originale: x = x0 + v , y = y1 - u  (rot90 antiorario)
            X, Y = x0 + by, y1 - bx
            tr = ' transform="rotate(-90 %.2f %.2f)"' % (X, Y)
        else:
            X, Y = x1 - by, y0 + bx
            tr = ' transform="rotate(90 %.2f %.2f)"' % (X, Y)
        used_chars.setdefault(wt, set()).update(s)
        out.append('<text x="%.2f" y="%.2f" font-size="%.2f" font-weight="%d" fill="%s"%s%s>%s</text>' % (
            X, Y, size, wt, hexc(it['color']), attrs, tr, s.replace('&', '&amp;').replace('<', '&lt;')))
    return out

# ------------------------------------------------------------- geometria
def classify(imgU, fills, lines, dwhite=None, dfill=None, white=WHITE):
    """Etichetta ogni pixel: ('F',i) fondo, ('L',j,base) linea. Ritorna label, tmap, base."""
    H, W = imgU.shape[:2]
    bases = [white] + [np.array(f['rgb'], float) for f in fills]
    nb = len(bases)
    dist = np.stack([np.linalg.norm(imgU - b, axis=-1) for b in bases], -1)
    best_base = dist.argmin(-1)
    best_d = dist.min(-1)
    lab = best_base.copy()               # 0 bianco, 1.. fondi
    lt = np.zeros((H, W)); lline = np.full((H, W), -1)
    resbest = best_d.copy()
    for j, ln in enumerate(lines):
        c = np.array(ln['rgb'], float)
        for bi, b in enumerate(bases):
            if bi > 0 and ln.get('only_white'): continue
            if bi == 0 and ln.get('only_fill'): continue
            t, res = blend_t(imgU, b, c)
            ok = (t > ln.get('tmin', 0.42)) & (res < ln.get('tol', 38)) & (res < resbest - (0 if ln.get('hair') else 3))
            if 'sat' in ln:
                sat = imgU.max(-1) - imgU.min(-1)
                ok &= (sat >= ln['sat'][0]) & (sat <= ln['sat'][1])
            if ln.get('notred'): ok &= ((imgU[..., 0] - imgU[..., 1]) < ln['notred'])
            if 'gb' in ln: ok &= (np.abs(imgU[..., 1] - imgU[..., 2]) <= ln['gb'])
            if ln.get('awayfill'):
                ok &= (dfill >= ln['awayfill'] * K)
            if ln.get('inside'):
                ok &= (dwhite >= ln['inside'] * K)
            if 'hue' in ln:   # (canale a, canale b, minimo a-b)
                a_, b_, m_ = ln['hue']; ok &= (imgU[..., a_] - imgU[..., b_] >= m_)
            # il pixel deve essere piu' vicino alla linea che al fondo puro
            if not ln.get('hair'):
                ok &= (np.linalg.norm(imgU - c, axis=-1) < dist[..., bi])
            lline[ok] = j; lt[ok] = np.clip(t[ok], 0, 1); resbest[ok] = res[ok]; lab[ok] = bi
    return lab, lline, lt, resbest

def trace(sk, spur=8):
    sk = sk.astype(np.uint8)
    H, W = sk.shape
    pad = np.pad(sk, 1)
    nb = sum(np.roll(np.roll(pad, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy or dx))[1:-1, 1:-1]
    deg = nb * sk
    ys, xs = np.nonzero(sk)
    pts = set(zip(ys.tolist(), xs.tolist()))
    def nbrs(p):
        y, x = p
        return [(y + dy, x + dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy or dx) and (y + dy, x + dx) in pts]
    isnode = {p for p in pts if deg[p] != 2}
    used = set()
    paths = []
    def walk(start, nxt):
        path = [start, nxt]
        used.add((start, nxt)); used.add((nxt, start))
        prev, cur = start, nxt
        while cur not in isnode:
            cand = [q for q in nbrs(cur) if q != prev and (cur, q) not in used]
            if not cand: break
            # preferisci vicini 4-connessi
            cand.sort(key=lambda q: abs(q[0] - cur[0]) + abs(q[1] - cur[1]))
            q = cand[0]
            used.add((cur, q)); used.add((q, cur))
            path.append(q); prev, cur = cur, q
            if cur == start: break
        return path
    for n in sorted(isnode):
        for q in nbrs(n):
            if (n, q) not in used:
                paths.append(walk(n, q))
    covered = {p for pa in paths for p in pa}
    for p in sorted(pts - covered):
        if p in covered: continue
        for q in nbrs(p):
            if (p, q) not in used:
                pa = walk(p, q); paths.append(pa); covered.update(pa); break
    # pota rametti corti che finiscono su un incrocio
    keep = []
    for pa in paths:
        e0, e1 = pa[0], pa[-1]
        d0, d1 = deg[e0], deg[e1]
        if len(pa) < spur and ((d0 == 1 and d1 >= 3) or (d1 == 1 and d0 >= 3)):
            continue
        keep.append(pa)
    return keep

def simplify(path, eps, sm=3):
    a = np.array([[p[1], p[0]] for p in path], np.float32).reshape(-1, 1, 2)
    if len(a) < 3: return a.reshape(-1, 2)
    if sm and len(a) > 2 * sm + 2:
        b = a.reshape(-1, 2).copy()
        pad = np.concatenate([np.repeat(b[:1], sm, 0), b, np.repeat(b[-1:], sm, 0)])
        ker = np.ones(2 * sm + 1) / (2 * sm + 1)
        c = np.stack([np.convolve(pad[:, i], ker, 'valid') for i in range(2)], 1)
        c[0] = b[0]; c[-1] = b[-1]
        a = c.astype(np.float32).reshape(-1, 1, 2)
    closed = path[0] == path[-1]
    s = cv2.approxPolyDP(a, eps, False).reshape(-1, 2)
    return s

def smooth_path(pts):
    """polilinea -> path con rette (nessuna modifica): restituisce 'M..L..'"""
    return 'M' + ' L'.join('%.2f,%.2f' % (x, y) for x, y in pts)

def bigcomps(mask, minarea=3000):
    nl, cc, st, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), connectivity=8)
    keep = np.zeros(nl, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= minarea
    return keep[cc]

def ring_paths(mask, spur=6, eps=1.4, sm=3, minlen=6):
    mk = mask.astype(np.uint8)
    nl, cc, st, ce = cv2.connectedComponentsWithStats(mk, connectivity=8)
    paths = []
    for k in range(1, nl):
        if st[k, cv2.CC_STAT_AREA] < 20: continue
        sk = skeletonize(cc == k)
        for pa in trace(sk, spur):
            pts = simplify(pa, eps, sm)
            if len(pts) < 2: continue
            if float(np.sum(np.hypot(*np.diff(pts, axis=0).T))) < minlen: continue
            paths.append(pts)
    if not paths: return []
    idm = np.zeros(mask.shape, np.int32)
    for ii, p in enumerate(paths):
        cv2.polylines(idm, [np.round(p).astype(np.int32).reshape(-1, 1, 2)], False, ii + 1, 1)
    idx = ndi.distance_transform_edt(idm == 0, return_distances=False, return_indices=True)
    ids = idm[idx[0][mask], idx[1][mask]]
    area = np.bincount(ids, minlength=len(paths) + 1)
    out = []
    for ii, p in enumerate(paths):
        L = float(np.sum(np.hypot(*np.diff(p, axis=0).T)))
        out.append((p / K, area[ii + 1] / max(L, 1) / K))
    return out

def build(cfg):
    n = cfg['n']
    src = cfg['src']
    img0 = load(src)
    H0, W0 = img0.shape[:2]
    used_chars = {}
    # testi: misura ed elimina
    items = cfg.get('text', [])
    clean, found = erase_text(img0, items)
    imgU = up(clean)
    fills = cfg.get('fills', []); lines = cfg.get('lines', [])
    dwhite = ndi.distance_transform_edt(~(np.linalg.norm(imgU - WHITE, axis=-1) < 14)) if any(l.get('inside') for l in lines) else None
    dfill = None
    if fills and any(l.get('awayfill') for l in lines):
        fm = np.zeros(imgU.shape[:2], bool)
        for f_ in fills: fm |= np.linalg.norm(imgU - np.array(f_['rgb'], float), axis=-1) < 40
        dfill = ndi.distance_transform_edt(~fm)
    lab, lline, lt, res = classify(imgU, fills, lines, dwhite, dfill)
    H, W = lab.shape
    parts = []
    # fondi: assegna i pixel-linea al fondo piu' vicino non-linea
    isline = lline >= 0
    if isline.any():
        idx = ndi.distance_transform_edt(isline, return_distances=False, return_indices=True)
        base_lab = lab[idx[0], idx[1]]
        # per i pixel-linea il fondo e' stato dedotto in classify (lab); preferisco quello
        fl = lab.copy(); fl[isline] = base_lab[isline]
    else:
        fl = lab
    ring_masks = {}
    for i, f in enumerate(fills, 1):   # gli anelli (bordi colorati) restano sotto il disegno: il fondo vicino li ricopre
        if f.get('ring') and f.get('near'):
            ek = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (f['ring'], f['ring']))
            mk_ = (fl == i).astype(np.uint8)
            nm_ = ndi.binary_dilation(bigcomps(fl == f['near']), iterations=f.get('near_d', 28))
            mk_ = (mk_.astype(bool) & nm_).astype(np.uint8)
            thick_ = cv2.dilate(cv2.morphologyEx(mk_, cv2.MORPH_OPEN, ek), np.ones((3, 3), np.uint8)) & mk_ if f.get('thick', True) else np.zeros_like(mk_)
            rg_ = mk_.astype(bool) & ~cv2.dilate(thick_, np.ones((5, 5), np.uint8)).astype(bool)
            ring_masks[i] = (rg_, thick_)
    order = sorted(range(1, len(fills) + 1), key=lambda i: -int((fl == i).sum()))
    for i in cfg.get('fill_order') or order:
        f = fills[i - 1]
        mk = (fl == i).astype(np.uint8)
        if f.get('ring') and i in ring_masks:
            rg, thick = ring_masks[i]; mk = thick.copy()
        elif f.get('near'):
            nm = ndi.binary_dilation(bigcomps(fl == f['near']), iterations=f.get('near_d', 28))
            mk = (mk.astype(bool) & nm).astype(np.uint8)
        if f.get('close_k'):
            mk = cv2.morphologyEx(mk.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((f['close_k'], f['close_k']), np.uint8))
        if f.get('open_k'):
            mk = cv2.morphologyEx(mk.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (f['open_k'], f['open_k'])))
        if f.get('cut_white'):
            dw_ = ndi.distance_transform_edt(fl != 0)
            mk = (mk.astype(bool) & (dw_ >= f['cut_white'])).astype(np.uint8)
        if f.get('grow_under'):
            under = np.zeros(mk.shape, bool)
            for rg_, th_ in ring_masks.values(): under |= rg_
            mk = (mk.astype(bool) | (ndi.binary_dilation(mk.astype(bool), iterations=f['grow_under']) & under)).astype(np.uint8)
        if f.get('ring') and i in ring_masks:
            rp = ring_paths(rg, f.get('spur', 6), f.get('eps_l', 1.6), f.get('sm_l', 4), f.get('minlen_l', 6))
            gr = {}
            for pts, wd in rp:
                wq = round(min(max(wd * f.get('wscale', 1.0), 0.3), 5) / 0.15) * 0.15
                gr.setdefault(round(wq, 2), []).append(smooth_path(pts))
            for wq, ds in sorted(gr.items()):
                parts.append('<path fill="none" stroke="%s" stroke-width="%.2f" stroke-linecap="round" stroke-linejoin="round" d="%s"/>' % (hexc(f.get('ring_rgb', f['rgb'])), wq, ' '.join(ds)))
            mk = thick
        mk = cv2.morphologyEx(mk, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) if f.get('open', True) else mk
        cs, hier = cv2.findContours(mk, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
        d = []
        for c in cs:
            if cv2.contourArea(c) < f.get('minarea', 40): continue
            x_, y_, w_, h_ = cv2.boundingRect(c)
            if any(x_ >= (t_['box'][0] - 1) * K and y_ >= (t_['box'][1] - 1) * K and x_ + w_ <= (t_['box'][2] + 1) * K and y_ + h_ <= (t_['box'][3] + 1) * K for t_ in items): continue
            pts_ = c.reshape(-1, 2).astype(float); sm_ = f.get('sm', 2)
            if sm_ and len(pts_) > 4 * sm_ + 4:
                ker = np.ones(2 * sm_ + 1) / (2 * sm_ + 1)
                pp = np.concatenate([pts_[-sm_:], pts_, pts_[:sm_]])
                pts_ = np.stack([np.convolve(pp[:, i], ker, 'valid') for i in range(2)], 1)
            ap = cv2.approxPolyDP(pts_.astype(np.float32).reshape(-1, 1, 2), f.get('eps', 1.6), True).reshape(-1, 2).astype(float)
            d.append(smooth_path(ap / K + 0.0) + ' Z')   # centro pixel gestito sotto
        if d:
            col = hexc(f['rgb'])
            parts.append('<path fill="%s" stroke="%s" stroke-width="0.4" stroke-linejoin="round" fill-rule="evenodd" d="%s"/>' % (col, col, ' '.join(d)))
    # linee
    bases_rgb = [WHITE] + [np.array(f['rgb'], float) for f in fills]
    lstat = []
    for j, ln in enumerate(lines):
        mk = (lline == j)
        if ln.get('minpix', 0) and mk.sum() < ln['minpix']: continue
        mku = mk.astype(np.uint8)
        mku = cv2.morphologyEx(mku, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
        # componenti
        nlab, cc, stats, cent = cv2.connectedComponentsWithStats(mku, connectivity=8)
        paths = []; tot_len = 0.0; tot_cov = 0.0; ncomp_cc = 0
        d_all = []
        for k in range(1, nlab):
            area = stats[k, cv2.CC_STAT_AREA]
            if area < ln.get('mincomp', 14): continue
            bx_, by_, bw_, bh_ = (stats[k, cv2.CC_STAT_LEFT], stats[k, cv2.CC_STAT_TOP], stats[k, cv2.CC_STAT_WIDTH], stats[k, cv2.CC_STAT_HEIGHT])
            if any(bx_ >= (t_['box'][0] - 1) * K and by_ >= (t_['box'][1] - 1) * K and bx_ + bw_ <= (t_['box'][2] + 1) * K and by_ + bh_ <= (t_['box'][3] + 1) * K for t_ in items):
                continue   # residuo di una scritta cancellata
            comp = cc == k
            ncomp_cc += 1
            if ln.get('fillholes', 40):
                fh_ = ndi.binary_fill_holes(comp) & ~comp
                if fh_.any():
                    lh_, nh_ = ndi.label(fh_)
                    for q_ in range(1, nh_ + 1):
                        if (lh_ == q_).sum() <= ln.get('fillholes', 40): comp = comp | (lh_ == q_)
            sk = skeletonize(comp)
            if bw_ <= ln.get('dotmax', 7) * K and bh_ <= ln.get('dotmax', 7) * K and area / float(bw_ * bh_) > 0.55 and ln.get('dots', True):
                cy, cx = cent[k][1], cent[k][0]
                d_all.append(('dot', cx / K, cy / K, math.sqrt(area / math.pi) / K)); continue
            if sk.sum() < 3:
                cy, cx = cent[k][1], cent[k][0]
                d_all.append(('dot', cx / K, cy / K, math.sqrt(area / math.pi) / K)); continue
            for pa in trace(sk, ln.get('spur', 8)):
                pts = simplify(pa, ln.get('eps', 1.4), ln.get('sm', 3))
                if len(pts) < 2: continue
                L = float(np.sum(np.hypot(*np.diff(pts, axis=0).T)))
                if L < ln.get('minlen', 5): continue
                d_all.append(('p', pts / K + 0.0)); tot_len += L / K
        if tot_len <= 0 and not any(it[0] == 'dot' for it in d_all): continue
        if tot_len <= 0: tot_len = 1e-6
        reg = ndi.binary_dilation(mk, iterations=7) & (lline < 0) | mk
        bl = lab[reg]; tt = np.zeros(bl.shape)
        pix = imgU[reg]
        okh = np.ones(bl.shape, bool)
        if 'sat' in ln:
            sat_ = pix.max(-1) - pix.min(-1); okh &= (sat_ >= ln['sat'][0]) & (sat_ <= ln['sat'][1])
        if 'hue' in ln:
            a_, b_, m_ = ln['hue']; okh &= (pix[:, a_] - pix[:, b_] >= m_ * 0.5)
        if 'gb' in ln: okh &= (np.abs(pix[:, 1] - pix[:, 2]) <= ln['gb'])
        for bi in np.unique(bl):
            sel = bl == bi
            t_, r_ = blend_t(pix[sel], bases_rgb[bi], np.array(ln['rgb'], float))
            tt[sel] = np.where((r_ < ln.get('tol', 38)) & okh[sel], np.clip(t_, 0, 1), 0)
        tot_cov = float(tt.sum()) / (K * K)
        ncomp = max(1, sum(1 for it in d_all if it[0] == 'p') - 0)
        # stadio: cov = w*L + n*pi*w^2/4 con n = numero di tratti isolati (componenti)
        ncc = max(1, ncomp_cc)
        qa = ncc * math.pi / 4
        w = ln.get('width') or max(0.25, (-tot_len + math.sqrt(tot_len ** 2 + 4 * qa * tot_cov)) / (2 * qa))
        ln['_w'] = w
        d = []
        dots = []
        # larghezza per ogni tratto: copertura assegnata al tratto piu' vicino
        pl = [it for it in d_all if it[0] == 'p']
        wgroups = {}
        if pl and not ln.get('width') and ln.get('perpath', True):
            idm = np.zeros((H, W), np.int32)
            for ii, it in enumerate(pl):
                cv2.polylines(idm, [np.round(it[1] * K - 0.5).astype(np.int32).reshape(-1, 1, 2)], False, ii + 1, 1)
            idx = ndi.distance_transform_edt(idm == 0, return_distances=False, return_indices=True)
            ids = idm[idx[0][reg], idx[1][reg]]
            covs = np.bincount(ids, weights=tt, minlength=len(pl) + 1) / (K * K)
            for ii, it in enumerate(pl):
                Lp = float(np.sum(np.hypot(*np.diff(it[1], axis=0).T)))
                wp = covs[ii + 1] / Lp if Lp >= ln.get('perpath_minlen', 10) else w
                wp = min(max(wp, 0.3), 5.0)
                wq = round(wp / ln.get('wstep', 0.15)) * ln.get('wstep', 0.15)
                wgroups.setdefault(round(wq, 2), []).append(smooth_path(it[1]))
        else:
            wgroups[round(w, 2)] = [smooth_path(it[1]) for it in pl]
        for it in d_all:
            if it[0] == 'p': pass
            else: dots.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (it[1], it[2], max(it[3], 0.35), hexc(ln['rgb'])))
        if ln.get('blobs'):
            strong = (mk & (lt > 0.62))
            dt = ndi.distance_transform_edt(strong)
            mx = (dt == ndi.maximum_filter(dt, size=9)) & (dt >= ln['blobs'])
            lb, nb_ = ndi.label(mx)
            for kk in range(1, nb_ + 1):
                yy, xx = np.nonzero(lb == kk)
                cy_, cx_ = yy.mean(), xx.mean()
                rr = dt[yy, xx].max()
                dots.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % ((cx_ + 0.5) / K - 0.125 + 0.125 * 0, (cy_ + 0.5) / K - 0.125, rr / K + 0.05, hexc(ln['rgb'])))
        for wq, ds in sorted(wgroups.items()):
            parts.append('<path fill="none" stroke="%s" stroke-width="%.2f" stroke-linecap="round" stroke-linejoin="round" d="%s"/>' % (hexc(ln['rgb']), wq, ' '.join(ds)))
        parts += dots
        lstat.append((ln.get('name', j), round(w, 2), round(tot_len, 1), sorted(wgroups)))
    # testi
    tx = []
    for it, fd in zip(items, found):
        tx += text_svg(it, fd, used_chars, it.get('min_size', cfg.get('min_size', 0)))
    # font incorporati (sottoinsieme)
    style = ''
    try:
        from fontTools import subset
        from fontTools.ttLib import TTFont
        for wt, chars in used_chars.items():
            opt = subset.Options(); opt.flavor = 'woff2'; opt.layout_features = ['kern']
            ft = TTFont(os.path.join(FONTS, FONTFILE[wt]))
            sub = subset.Subsetter(opt); sub.populate(text=''.join(sorted(chars))); sub.subset(ft)
            bio = io.BytesIO(); ft.flavor = 'woff2'; ft.save(bio)
            b64 = base64.b64encode(bio.getvalue()).decode()
            style += "@font-face{font-family:'Figtree';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2');}" % (wt, b64)
    except Exception as e:
        print('font non incorporato:', e)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Figtree, sans-serif">' % (W0, H0, W0, H0)]
    if style: svg.append('<style>%s</style>' % style)
    svg.append('<rect width="%d" height="%d" fill="#ffffff"/>' % (W0, H0))
    # il pixel (i,j) a 4x ha centro (i+.5)/K: spostamento -0.5/K non necessario dopo +0.5 -> applicato qui
    svg.append('<g transform="translate(0.125 0.125)">' + ''.join(parts) + '</g>')
    svg += tx
    svg.append('</svg>')
    out = cfg['out']
    open(out, 'w').write('\n'.join(svg))
    os.makedirs(BOXD, exist_ok=True); json.dump([it['box'] for it in items], open(os.path.join(BOXD, os.path.basename(out).replace('.svg', '_boxes.json')), 'w'))
    print(n, 'ok', W0, H0, 'linee:', lstat, 'testi:', len(tx), 'KB', os.path.getsize(out) // 1024)
    return lstat

if __name__ == '__main__':
    import importlib.util
    spec = importlib.util.spec_from_file_location('cfg', sys.argv[1])
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for c in m.CFGS if len(sys.argv) < 3 else [c for c in m.CFGS if str(c['n']) in sys.argv[2:]]:
        build(c)
