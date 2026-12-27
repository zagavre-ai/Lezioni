"""Tracciatore: da raster a tratti e riempimenti vettoriali (coordinate = pixel della figura)."""
import cv2, numpy as np

def load(path):
    return cv2.imread(path)

def masks(im):
    b, g, r = [im[..., i].astype(int) for i in range(3)]
    lum = (r + g + b) // 3
    blue = (b - r > 70) & (b > 190) & (g > 150)           # riempimento azzurro
    red = (r - g > 7) & (r - b > 7) & (r > 170) & (lum < 243)                        # tratti rossi
    sat = np.max(im, 2).astype(int) - np.min(im, 2).astype(int)
    dark = (lum < 175) & (sat < 60) & ~blue                  # linee nere/grigie
    return dict(blue=blue, red=red, dark=dark, lum=lum, sat=sat)

def _neighbors(sk, y, x):
    h, w = sk.shape
    out = []
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy == 0 and dx == 0: continue
            yy, xx = y + dy, x + dx
            if 0 <= yy < h and 0 <= xx < w and sk[yy, xx]:
                out.append((yy, xx))
    return out

def skeleton_paths(mask, min_len=4):
    """Scheletro 1px -> lista di polilinee [(x,y),...] (grafo con archi marcati)."""
    S=3
    m = (mask.astype(np.uint8)) * 255
    m = cv2.resize(m, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
    m = (m > 110).astype(np.uint8) * 255
    sk = cv2.ximgproc.thinning(m, thinningType=cv2.ximgproc.THINNING_ZHANGSUEN) > 0
    ys, xs = np.nonzero(sk)
    pts = set(zip(ys.tolist(), xs.tolist()))
    def nb(p):
        y, x = p
        return [(y+dy, x+dx) for dy in (-1,0,1) for dx in (-1,0,1) if (dy or dx) and (y+dy, x+dx) in pts]
    # rimuovi pixel d'angolo ridondanti (2 vicini fra loro adiacenti)
    changed = True
    while changed:
        changed = False
        for p in list(pts):
            n = nb(p)
            if len(n) == 2 and max(abs(n[0][0]-n[1][0]), abs(n[0][1]-n[1][1])) <= 1:
                pts.discard(p); changed = True
    adj = {p: nb(p) for p in pts}
    junc = {p for p in pts if len(adj[p]) >= 3}
    # cluster di giunzioni (8-connessi)
    cid = {}; cents = []
    for p in junc:
        if p in cid: continue
        stack = [p]; cid[p] = len(cents); mem = [p]
        while stack:
            q = stack.pop()
            for r in adj[q]:
                if r in junc and r not in cid:
                    cid[r] = cid[p]; stack.append(r); mem.append(r)
        cents.append(np.mean(mem, axis=0))
    seen = set()
    def ek(a, b): return (a, b) if a < b else (b, a)
    out = []
    def walk(start, nxt):
        path = [start, nxt]; seen.add(ek(start, nxt)); prev, cur = start, nxt
        while cur not in junc and len(adj[cur]) == 2:
            nx = [q for q in adj[cur] if q != prev]
            n2 = nx[0]
            if ek(cur, n2) in seen: break
            seen.add(ek(cur, n2)); prev, cur = cur, n2; path.append(cur)
        return path
    starts = [p for p in pts if p in junc or len(adj[p]) == 1] + [p for p in pts if len(adj[p]) == 2]
    for p in starts:
        for q in adj[p]:
            if ek(p, q) in seen: continue
            if p in junc and q in junc and cid[p] == cid[q]:
                seen.add(ek(p, q)); continue
            path = walk(p, q)
            out.append(path)
    res = []
    for path in out:
        pa = [((x + 0.5) / S, (y + 0.5) / S) for y, x in path]
        e0, e1 = path[0], path[-1]
        for idx, e in ((0, e0), (-1, e1)):
            if e in junc:
                c = cents[cid[e]]; cp = ((c[1] + 0.5) / S, (c[0] + 0.5) / S)
                if np.hypot(cp[0] - pa[idx][0], cp[1] - pa[idx][1]) <= 2.0: pa[idx] = cp
        a = np.array(pa, np.float32)
        ends = (cid[e0] if e0 in junc else None, cid[e1] if e1 in junc else None)
        spur = (e0 not in junc and len(adj[e0]) == 1) or (e1 not in junc and len(adj[e1]) == 1)
        if len(a) / S >= min_len or not spur:
            if len(a) >= 2: res.append((a, ends))
    return merge_paths(res)

def merge_paths(res, cosmax=-0.80, k=6):
    items = [[a, e[0], e[1]] for a, e in res]
    def dirv(a, end):
        if end == 0: v = a[min(k, len(a)-1)] - a[0]
        else: v = a[max(len(a)-1-k, 0)] - a[-1]
        n = np.linalg.norm(v); return v / n if n else v
    changed = True
    while changed:
        changed = False
        by = {}
        for i, (a, c0, c1) in enumerate(items):
            if c0 is not None: by.setdefault(c0, []).append((i, 0))
            if c1 is not None: by.setdefault(c1, []).append((i, 1))
        for c, lst in by.items():
            best = None
            for x in range(len(lst)):
                for y in range(x+1, len(lst)):
                    (i, ei), (j, ej) = lst[x], lst[y]
                    if i == j: continue
                    pa_ = items[i][0][-1] if ei == 1 else items[i][0][0]; pb_ = items[j][0][-1] if ej == 1 else items[j][0][0]
                    if np.linalg.norm(pa_ - pb_) > 3.0: continue
                    cs = float(np.dot(dirv(items[i][0], ei), dirv(items[j][0], ej)))
                    if cs < cosmax and (best is None or cs < best[0]): best = (cs, i, ei, j, ej)
            if best:
                _, i, ei, j, ej = best
                A = items[i][0] if ei == 1 else items[i][0][::-1]; ca = items[i][2] if ei == 1 else items[i][1]
                B = items[j][0] if ej == 0 else items[j][0][::-1]; cb = items[j][1] if ej == 0 else items[j][2]
                new = [np.vstack([A, B[1:]]), ca, cb]
                items = [it for n, it in enumerate(items) if n not in (i, j)] + [new]
                changed = True; break
    return [it[0] for it in items]

def simplify(pts, eps):
    a = pts.reshape(-1, 1, 2)
    return cv2.approxPolyDP(a, eps, False).reshape(-1, 2)

def smooth_path(pts, closed=False):
    """Catmull-Rom -> cubiche; pts semplificati (vertici di controllo veri)."""
    n = len(pts)
    if n == 2:
        return f"M{pts[0][0]:.2f} {pts[0][1]:.2f}L{pts[1][0]:.2f} {pts[1][1]:.2f}"
    d = f"M{pts[0][0]:.2f} {pts[0][1]:.2f}"
    for i in range(n - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < n else pts[i + 1]
        c1 = p1 + (p2 - p0) / 6.0
        c2 = p2 - (p3 - p1) / 6.0
        d += f"C{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}"
    return d

def poly_path(pts, close=False):
    d = "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in pts)
    return d + ("Z" if close else "")

def stroke_width(mask, paths):
    tot = sum(float(np.sum(np.linalg.norm(np.diff(p, axis=0), axis=1))) for p in paths) or 1
    return float(mask.sum()) / tot

def fill_polys(mask, eps=0.9, min_area=40, close=3):
    m = (mask.astype(np.uint8)) * 255
    if close:
        k = cv2.getStructuringElement(cv2.MORPH_RECT, (close, close))
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k)
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    res = []
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1:  # buchi: ignorati (testi)
            continue
        if cv2.contourArea(c) < min_area: continue
        ap = cv2.approxPolyDP(c, eps, True).reshape(-1, 2)
        res.append(ap)
    return res

# ---------- larghezza per tratto, testi ----------
def path_width(dt, pts):
    v=[]
    for x,y in pts:
        xi=min(max(int(round(x)),0),dt.shape[1]-1); yi=min(max(int(round(y)),0),dt.shape[0]-1)
        v.append(dt[yi,xi])
    return max(0.6, 2*float(np.median(v)))

ASC=set("bdfhklt ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789àèéìòù°()'/")
DESC=set("gjpqy(),;")
def text_el(im, box, s, fixed=None, fs=None, inside=None, mode='dark', rot=0, weight=600, thr=None, color=None, anchor='start', dy=0.0, notl=False, base=None, family="Figtree, sans-serif", fsmul=1.0):
    """box=(x0,y0,x1,y1) in pixel nativi: trova l'inchiostro e posiziona <text> con textLength = larghezza reale.
    rot: 0 oppure 90/-90 (testo verticale)."""
    x0,y0,x1,y1=box; r=im[y0:y1,x0:x1].astype(int); lum=r.mean(2)
    sat=r.max(2)-r.min(2)
    if fixed:
        m=np.zeros(lum.shape,bool); fx0,fy0,fx1,fy1=fixed; m[fy0-y0:fy1-y0,fx0-x0:fx1-x0]=True
        mode='fixed'
    elif mode=='dark': m=lum<(thr or 190)
    elif mode=='cyan': m=(r[...,0]-r[...,2]>(thr or 60))&(lum>110)
    elif mode=='color': m=sat>(thr or 60)
    else:
        m=lum>(thr or 225)   # chiaro su fondo scuro/blu
        if inside is not None: m=m&inside[y0:y1,x0:x1]
    if mode=='fixed': color=color or '#8a8a8a'
    if m.sum()<3: raise SystemExit(f"nessun inchiostro in {box} per '{s}'")
    ys,xs=np.nonzero(m); ax0,ax1,ay0,ay1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    if color is None:
        px=r[m]; c=px[np.argsort(px.sum(1))[:max(1,len(px)//5)]].mean(0) if mode!='light' else np.array([255,255,255])
        c=c[::-1]
        if mode=='dark': g=float(np.sort(lum[m])[:max(1,int(m.sum())//8)].mean()*0.85); c=np.array([g,g,g+4])
        color='#%02x%02x%02x'%tuple(int(v) for v in c)
    asc=any(ch in ASC for ch in s); desc=any(ch in DESC for ch in s)
    if rot==0:
        L=ax1-ax0; h=ay1-ay0
    else:
        L=ay1-ay0; h=ax1-ax0
    fs=fs or h/((0.72 if asc else 0.5)+(0.21 if desc else 0))*fsmul
    return dict(s=s,x0=x0+ax0,x1=x0+ax1,y0=y0+ay0,y1=y0+ay1,L=float(L),fs=float(fs),desc=desc,asc=asc,rot=rot,color=color,weight=weight,anchor=anchor,dy=dy,family=family,notl=notl,base=base)

def text_svg(t):
    fs=t['fs']; esc=t['s'].replace('&','&amp;').replace('<','&lt;')
    TL = '' if t.get('notl') else f' textLength="{t["L"]:.1f}" lengthAdjust="spacingAndGlyphs"'
    if t['rot']==0:
        base=t['base'] if t.get('base') else t['y1']-(0.21*fs if t['desc'] else 0)+t['dy']
        return f'<text x="{t["x0"]:.1f}" y="{base:.1f}" font-size="{fs:.1f}" font-weight="{t["weight"]}" fill="{t["color"]}" {TL}>{esc}</text>'
    if t['rot']==-90:   # testo che sale: basso->alto
        bx=t['x1']-(0.21*fs if t['desc'] else 0)+t['dy']; by=t['y1']
        return f'<text transform="translate({bx:.1f} {by:.1f}) rotate(-90)" font-size="{fs:.1f}" font-weight="{t["weight"]}" fill="{t["color"]}" {TL}>{esc}</text>'
    bx=t['x0']+(0.21*fs if t['desc'] else 0)+t['dy']; by=t['y0']
    return f'<text transform="translate({bx:.1f} {by:.1f}) rotate(90)" font-size="{fs:.1f}" font-weight="{t["weight"]}" fill="{t["color"]}" {TL}>{esc}</text>'

def region(mask, boxes):
    m=mask.copy()
    for x0,y0,x1,y1 in boxes: m[y0:y1,x0:x1]=False
    return m

def density(im, kind):
    lum = im.mean(2)
    if kind == 'grain':
        bl = np.clip((im[...,0].astype(float)-im[...,2].astype(float))/151.0,0,1)
        return np.clip(1.0-bl,0,1)
    if kind == 'red':
        g = im[..., 1].astype(float)
        return np.clip((205 - g) / 175.0, 0, 1)
    return np.clip((235 - lum) / 215.0, 0, 1)

def corridor_width(dens, p, rad=3):
    h, w = dens.shape
    c = np.zeros((h, w), np.uint8)
    pts = np.round(p).astype(np.int32).reshape(-1, 1, 2)
    cv2.polylines(c, [pts], False, 1, thickness=2*rad+1)
    L = float(np.sum(np.linalg.norm(np.diff(p, axis=0), axis=1))) or 1.0
    return float(dens[c > 0].sum()) / L

def resample_path(p, step=4.0, sigma=1.0):
    p = p.astype(np.float64)
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    if d[-1] < 2 * step: return np.array([p[0], p[-1]], np.float32)
    # lisciatura gaussiana lungo il percorso (estremi fissi)
    n = len(p); k = max(1, int(sigma * 3 * 3))
    w = np.exp(-0.5 * (np.arange(-k, k + 1) / (sigma * 3)) ** 2); w /= w.sum()
    pp = np.pad(p, ((k, k), (0, 0)), mode='edge')
    sm = np.stack([np.convolve(pp[:, i], w, mode='valid') for i in range(2)], 1)
    sm[0], sm[-1] = p[0], p[-1]
    m = max(2, int(round(d[-1] / step)) + 1)
    t = np.linspace(0, d[-1], m)
    return np.stack([np.interp(t, d, sm[:, 0]), np.interp(t, d, sm[:, 1])], 1).astype(np.float32)

def stroke_layer(mask, color, im=None, kind='dark', eps=0.7, min_len=5, width=None, wmin=0.7, step=0.0, wscale=1.0, wmax=9.0):
    P = skeleton_paths(mask, min_len=min_len); els = []
    dens = density(im, kind) if im is not None else None
    dt = cv2.distanceTransform(mask.astype(np.uint8), cv2.DIST_L2, 3)
    for p in P:
        s = simplify(p, 0.45)
        if len(s) < 2: continue
        if len(s) > 2: s = resample_path(p, step=3.5)
        w = width or max(wmin, min(corridor_width(dens, p, rad=2), path_width(dt, p) + 0.4))
        w = min(wmax, w * wscale)
        if step: w = round(w / step) * step
        els.append(f'<path d="{smooth_path(s)}" stroke-width="{w:.2f}"/>')
    return f'<g fill="none" stroke="{color}" stroke-linecap="round" stroke-linejoin="round">' + ''.join(els) + '</g>', len(els)

def svg_doc(W,H,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Figtree, sans-serif">\n<rect width="{W}" height="{H}" fill="#ffffff"/>\n'+body+'\n</svg>\n'
