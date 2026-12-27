# Strumenti per ridisegnare in vettoriale i cartamodelli (centro linea + testi veri).
import numpy as np, cv2, math
from skimage.morphology import skeletonize
from PIL import Image, ImageFont
S = 4  # ingrandimento di lavoro
FONT = '/home/user/Lezioni/kit/caratteri/Figtree-Regular.ttf'
FONTB = '/home/user/Lezioni/kit/caratteri/Figtree-SemiBold.ttf'

def load(path):
    return np.array(Image.open(path).convert("RGB")).astype(np.int32)

def classes(im):
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    mx = im.max(2); mn = im.min(2); sat = mx - mn; lum = (r*299+g*587+b*114)//1000
    white = mn >= 238
    red = (r > 150) & (r - g > 55) & (r - b > 40) & (abs(g - b) < 70)
    green = (g - r > 30) & (g - b > 15)
    cyan = (b > 200) & (r < 130) & (b - r > 90)
    lblue = (b > 225) & (r >= 130) & (r < 215) & (b - r > 40)
    orange = (r > 200) & (g > 90) & (g < 175) & (b < 110)
    gray = (sat < 45) & ~white
    return dict(white=white, red=red, green=green, cyan=cyan, lblue=lblue, orange=orange, gray=gray, lum=lum, sat=sat)

def up(a, f=S, interp=cv2.INTER_CUBIC):
    return cv2.resize(a, None, fx=f, fy=f, interpolation=interp)

def trace(mask4):
    """scheletro -> lista di polilinee (coordinate in px dell'originale, centro pixel = +0.5)"""
    sk = skeletonize(mask4 > 0).astype(np.uint8)
    H, W = sk.shape
    pad = np.pad(sk, 1)
    nb = sum(np.roll(np.roll(pad, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy or dx))
    nb = nb[1:-1, 1:-1] * sk
    ys, xs = np.nonzero(sk)
    pts = set(zip(ys.tolist(), xs.tolist()))
    deg = {(y, x): int(nb[y, x]) for y, x in pts}
    def nbrs(p):
        y, x = p
        return [(y+dy, x+dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy or dx) and (y+dy, x+dx) in pts]
    visited_e = set()
    paths = []
    nodes = [p for p in pts if deg[p] != 2]
    def walk(start, nxt):
        path = [start, nxt]
        visited_e.add((start, nxt)); visited_e.add((nxt, start))
        prev, cur = start, nxt
        while deg[cur] == 2:
            cand = [q for q in nbrs(cur) if q != prev and (cur, q) not in visited_e]
            if not cand: break
            # preferisci vicini 4-connessi
            cand.sort(key=lambda q: abs(q[0]-cur[0]) + abs(q[1]-cur[1]))
            q = cand[0]
            visited_e.add((cur, q)); visited_e.add((q, cur))
            path.append(q); prev, cur = cur, q
        return path
    for n in nodes:
        for q in nbrs(n):
            if (n, q) not in visited_e:
                paths.append(walk(n, q))
    # anelli chiusi
    used = set(p for path in paths for p in path)
    for p in list(pts):
        if p not in used:
            for q in nbrs(p):
                if (p, q) not in visited_e:
                    paths.append(walk(p, q)); break
    return paths

def prune(paths, minlen):
    # elimina rametti corti attaccati (sporgenze dello scheletro) – solo se un capo è libero
    cnt = {}
    for p in paths:
        for e in (p[0], p[-1]): cnt[e] = cnt.get(e, 0) + 1
    out = []
    for p in paths:
        L = len(p)
        free = cnt[p[0]] == 1 or cnt[p[-1]] == 1
        if free and L < minlen and not (cnt[p[0]] == 1 and cnt[p[-1]] == 1):
            continue
        out.append(p)
    return out

def simplify(path, eps4):
    a = np.array([[x, y] for y, x in path], np.float32).reshape(-1, 1, 2)
    ap = cv2.approxPolyDP(a, eps4, False).reshape(-1, 2)
    return ap

def to_d(poly4, nd=2):
    pts = [((x + 0.5) / S, (y + 0.5) / S) for x, y in poly4]
    return 'M' + ' L'.join(f'{x:.{nd}f} {y:.{nd}f}' for x, y in pts)

def line_paths(wt4, thr=0.5, eps=0.9, minlen=8, minpts=0):
    m = (wt4 > thr).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    paths = prune(trace(m), minlen)
    ds = []
    tot = 0
    for p in paths:
        if len(p) < max(3, minpts): continue
        ap = simplify(p, eps)
        ds.append(to_d(ap)); tot += len(p)
    return ds, m, tot

def fill_polys(mask4, eps=1.2, minarea=30):
    cs, hier = cv2.findContours(mask4.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    ds = []
    # un solo path con fill-rule evenodd per includere i buchi
    for c in cs:
        if cv2.contourArea(c) < minarea: continue
        ap = cv2.approxPolyDP(c, eps, True).reshape(-1, 2)
        ds.append(to_d(ap) + ' Z')
    return ' '.join(ds)

def clusters(mask1, maxh=16, gapf=0.7, minw=1):
    """componenti piccoli -> parole (clusters). restituisce lista di (x0,y0,x1,y1, ncomp)"""
    n, lab, st, _ = cv2.connectedComponentsWithStats(mask1.astype(np.uint8), connectivity=8)
    comps = [tuple(st[i][:4]) for i in range(1, n) if st[i][3] <= maxh and st[i][2] <= 60]
    comps = [(x, y, x+w, y+h) for x, y, w, h in comps]
    comps.sort()
    used = [False]*len(comps); out = []
    for i, c in enumerate(comps):
        if used[i]: continue
        grp = [c]; used[i] = True; ch = True
        while ch:
            ch = False
            bx0 = min(g[0] for g in grp); bx1 = max(g[2] for g in grp); by0 = min(g[1] for g in grp); by1 = max(g[3] for g in grp)
            hh = max(by1 - by0, 6)
            for j, d in enumerate(comps):
                if used[j]: continue
                gap = max(d[0]-bx1, bx0-d[2])
                ov = min(by1, d[3]) - max(by0, d[1])
                if gap <= gapf*hh*0.6 + 1.5 and ov > -1 and (d[3]-d[1]) <= maxh:
                    grp.append(d); used[j] = True; ch = True
        out.append((min(g[0] for g in grp), min(g[1] for g in grp), max(g[2] for g in grp), max(g[3] for g in grp), len(grp)))
    return out

def fit_text(s, ink_box, bold=False, rot=0):
    """dimensione e baseline per far coincidere il testo con la scatola d'inchiostro"""
    x0, y0, x1, y1 = ink_box
    f = ImageFont.truetype(FONTB if bold else FONT, 200)
    bb = f.getbbox(s, anchor='ls')  # (l,t,r,b) relativi alla baseline, a 200px
    w200 = bb[2] - bb[0]
    size = (x1 - x0) / w200 * 200
    x = x0 - bb[0] * size / 200
    y = y1 - bb[3] * size / 200
    return size, x, y

def smooth_path(p, k=7):
    a = np.array([[x, y] for y, x in p], np.float64)
    if len(a) < k+2: return a
    closed = np.hypot(*(a[0]-a[-1])) < 1.5
    pad = k//2
    ker = np.ones(k)/k
    if closed:
        ext = np.vstack([a[-pad:], a, a[:pad]])
    else:
        ext = np.vstack([np.repeat(a[:1], pad, 0), a, np.repeat(a[-1:], pad, 0)])
    out = np.stack([np.convolve(ext[:, i], ker, 'valid') for i in range(2)], 1)
    if not closed:
        out[0] = a[0]; out[-1] = a[-1]
    return out

def simplify_f(a, eps4):
    ap = cv2.approxPolyDP(a.astype(np.float32).reshape(-1, 1, 2), eps4, False).reshape(-1, 2)
    return ap

def extend_ends(polys, maxd=14):
    """chiude i vuoti: porta i capi liberi sul tracciato vicino lungo la loro direzione"""
    segs = []
    for pi, p in enumerate(polys):
        for i in range(len(p)-1): segs.append((pi, p[i], p[i+1]))
    def hit(pt, dirv, pi):
        best = None
        for qi, a, b in segs:
            if qi == pi: continue
            e = b - a
            M = np.array([[dirv[0], -e[0]], [dirv[1], -e[1]]])
            if abs(np.linalg.det(M)) < 1e-9: continue
            t, u = np.linalg.solve(M, a - pt)
            if 0 <= t <= maxd and -0.02 <= u <= 1.02:
                if best is None or t < best: best = t
        return best
    for pi, p in enumerate(polys):
        if len(p) < 2: continue
        for end in (0, -1):
            pt = p[end]; nxt = p[1] if end == 0 else p[-2]
            d = pt - nxt; n = np.hypot(*d)
            if n < 1e-6: continue
            d = d / n
            # solo se il capo e' libero (non gia' sul tracciato di un altro)
            t = hit(pt, d, pi)
            if t is not None and t > 0.3:
                p[end] = pt + d * t
    return polys

def line_paths2(wt4, thr, sigma=2.5, eps=2.0, minlen=10, k=7, ext=14):
    w = cv2.GaussianBlur(wt4, (0, 0), sigma)
    m = (w > thr).astype(np.uint8)
    paths = prune(trace(m), minlen)
    paths = prune(paths, minlen)
    polys = []; tot = 0
    for p in paths:
        if len(p) < 3: continue
        tot += len(p)
        a = smooth_path(p, k)
        polys.append(simplify_f(a, eps).astype(np.float64))
    polys = extend_ends(polys, ext)
    ds = [to_d(p) for p in polys]
    return ds, polys, tot

# ---------- costruzione per livelli ----------
def dist_to(im, col):
    return np.sqrt(((im - np.array(col)) ** 2).sum(2))

def fill_region(im, col, tol=60, closek=5, hole=500):
    m = (dist_to(im, col) < tol).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((closek, closek), np.uint8))
    # riempi buchi piccoli (scritte, linee bianche)
    inv = (1 - m).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(inv, connectivity=4)
    for i in range(1, n):
        if st[i][4] < hole and not (st[i][0] == 0 or st[i][1] == 0 or st[i][0]+st[i][2] == m.shape[1] or st[i][1]+st[i][3] == m.shape[0]):
            m[lab == i] = 1
    return m.astype(bool)

def overlay(im, boxes, path, f=3):
    from PIL import ImageDraw
    img = Image.fromarray(im.astype(np.uint8)).resize((im.shape[1]*f, im.shape[0]*f), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    for i, b in enumerate(boxes):
        d.rectangle([b[0]*f, b[1]*f, (b[2]+1)*f, (b[3]+1)*f], outline=(255, 0, 255))
        d.text((b[0]*f, b[1]*f-11), str(i), fill=(255, 0, 255))
    img.save(path)

def layer_poly(wt, thr, eps=1.0, minarea=6, sigma=3.0):
    """maschera sub-pixel -> path di riempimento (evenodd)"""
    w4 = up(wt.astype(np.float32))
    if sigma: w4 = cv2.GaussianBlur(w4, (0, 0), sigma)
    m = (w4 > thr).astype(np.uint8)
    cs, h = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    ds = []
    for c in cs:
        if cv2.contourArea(c) < minarea: continue
        ap = cv2.approxPolyDP(c, eps, True).reshape(-1, 2)
        if len(ap) < 3: continue
        ds.append(to_d(ap, 2) + 'Z')
    return ' '.join(ds), int(m.sum())

# ---------- v3: centro linea con giunzioni rifatte ----------
def trace2(m):
    """come trace ma restituisce anche il grado dei capi"""
    sk = skeletonize(m > 0).astype(np.uint8)
    pad = np.pad(sk, 1)
    nb = sum(np.roll(np.roll(pad, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy or dx))[1:-1, 1:-1] * sk
    ys, xs = np.nonzero(sk)
    pts = set(zip(ys.tolist(), xs.tolist()))
    deg = {(y, x): int(nb[y, x]) for y, x in pts}
    # i pixel con 3+ vicini ma a distanza 1 tra loro formano un unico nodo: usiamo grado grezzo
    def nbrs(p):
        y, x = p
        return [(y+dy, x+dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy or dx) and (y+dy, x+dx) in pts]
    ve = set(); paths = []
    def walk(a, b):
        path = [a, b]; ve.add((a, b)); ve.add((b, a)); prev, cur = a, b
        while deg[cur] == 2:
            cand = [q for q in nbrs(cur) if q != prev and (cur, q) not in ve]
            if not cand: break
            cand.sort(key=lambda q: abs(q[0]-cur[0]) + abs(q[1]-cur[1]))
            q = cand[0]; ve.add((cur, q)); ve.add((q, cur)); path.append(q); prev, cur = cur, q
        return path
    for n in [p for p in pts if deg[p] != 2]:
        for q in nbrs(n):
            if (n, q) not in ve: paths.append(walk(n, q))
    used = set(p for pa in paths for p in pa)
    for p in list(pts):
        if p not in used:
            for q in nbrs(p):
                if (p, q) not in ve: paths.append(walk(p, q)); break
    return [(pa, deg[pa[0]], deg[pa[-1]]) for pa in paths]

def seg_hit(pt, d, polys, skip, maxd):
    best = None
    for qi, q in enumerate(polys):
        if qi == skip: continue
        for i in range(len(q)-1):
            a, b = q[i], q[i+1]; e = b - a
            M = np.array([[d[0], -e[0]], [d[1], -e[1]]])
            if abs(np.linalg.det(M)) < 1e-9: continue
            t, u = np.linalg.solve(M, a - pt)
            if -2 <= t <= maxd and -0.05 <= u <= 1.05:
                if best is None or t < best: best = t
    return best

def line_paths3(wt4, thr, trim=7, k=9, eps=1.2, minlen=12, maxext=18, tanlen=14, bridge=40):
    m = (wt4 > thr).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    raw = trace2(m)
    # spurs: capo libero (grado 1) corto attaccato a giunzione
    out = []
    for pa, d0, d1 in raw:
        L = len(pa)
        if (d0 == 1) != (d1 == 1) and L < minlen: continue
        out.append((pa, d0, d1))
    polys = []; info = []
    for pa, d0, d1 in out:
        a = smooth_path(pa, k)
        n = len(a)
        t0 = trim if d0 != 1 else 0; t1 = trim if d1 != 1 else 0
        if n < 2 * trim + 4 and d0 != 1 and d1 != 1:
            t0 = t1 = 0   # tratto corto fra due incroci: si tiene intero
        if n - t0 - t1 < 3: continue
        a = a[t0:n - t1]
        polys.append(simplify_f(a, eps).astype(np.float64) if len(a) > 2 else a.astype(np.float64)); info.append((t0 > 0, t1 > 0))
    # capi tagliati: direzione uscente
    ends = []
    for pi, p in enumerate(polys):
        for end, tr in ((0, info[pi][0]), (-1, info[pi][1])):
            if not tr or len(p) < 2: continue
            pt = p[end]; j = 1
            while j < len(p)-1 and np.hypot(*(p[end] - p[end + j if end == 0 else end - j])) < 6: j += 1
            q = p[j] if end == 0 else p[-1 - j]
            dv = pt - q; nn = np.hypot(*dv)
            if nn < 1e-6: continue
            ends.append([pi, end, pt.copy(), dv / nn, False])
    bridges = []
    cand = []
    for i in range(len(ends)):
        for j in range(i+1, len(ends)):
            a, b = ends[i], ends[j]
            if a[0] == b[0] and False: continue
            c = b[2] - a[2]; dist = np.hypot(*c)
            if dist < 1e-6 or dist > bridge: continue
            c = c / dist
            if np.dot(a[3], c) > 0.95 and np.dot(b[3], -c) > 0.95:
                # scarto laterale
                lat = abs(a[3][0]*(b[2]-a[2])[1] - a[3][1]*(b[2]-a[2])[0])
                if lat < 3.5: cand.append((dist, i, j))
    for dist, i, j in sorted(cand):
        if ends[i][4] or ends[j][4]: continue
        ends[i][4] = ends[j][4] = True
        bridges.append(np.array([ends[i][2], ends[j][2]]))
    for pi, end, pt, dv, done in ends:
        if done: continue
        t = seg_hit(pt, dv, polys, pi, maxext)
        if t is None: t = trim + 0.5
        polys[pi][end] = pt + dv * max(t, 0)
    polys += bridges
    return polys, m

def calib_stroke(wt, polys, m4, bg=(255, 255, 255), base=(0, 0, 0)):
    L = sum(np.hypot(*np.diff(p, axis=0).T).sum() for p in polys) / S
    ink = wt.sum()
    area = m4.sum() / (S * S)
    w = area / L
    a = min(1.0, ink / area)
    return L, w, a

def stroke_mask(polys, shape4, w_px):
    img = np.zeros(shape4, np.uint8)
    th = max(1, int(round(w_px * S)))
    for p in polys:
        pts = np.round(p).astype(np.int32).reshape(-1, 1, 2)
        cv2.polylines(img, [pts], False, 1, th, cv2.LINE_8)
    return img

def residual_patches(m4, smask, minarea=10, grow=1):
    near = cv2.dilate(smask, np.ones((3, 3), np.uint8))
    res = (m4 > 0) & (near == 0)
    res = res.astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(res, connectivity=8)
    keep = np.zeros_like(res)
    for i in range(1, n):
        if st[i][4] >= minarea: keep[lab == i] = 1
    keep = cv2.dilate(keep, np.ones((3, 3), np.uint8), iterations=grow)
    keep &= (m4 > 0).astype(np.uint8)  # non fuori dall'inchiostro
    cs, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    ds = []
    for c in cs:
        ap = cv2.approxPolyDP(c, 0.8, True).reshape(-1, 2)
        if len(ap) >= 3: ds.append(to_d(ap) + 'Z')
        elif len(ap) == 2: ds.append(to_d(ap))
    return ' '.join(ds), int(res.sum())

# ---------- v4: contorni sub-pixel con peso normalizzato e contorno lisciato ----------
def norm_weight(w, floor=0.12, k=5):
    mx = cv2.dilate(w.astype(np.float32), np.ones((k, k), np.uint8))
    out = np.where(mx > floor, w / np.maximum(mx, 1e-3), 0)
    return np.clip(out, 0, 1).astype(np.float32)

def smooth_closed(pts, k=5):
    n = len(pts)
    if n < k + 2: return pts
    pad = k // 2
    ext = np.vstack([pts[-pad:], pts, pts[:pad]])
    ker = np.ones(k) / k
    return np.stack([np.convolve(ext[:, i], ker, 'valid') for i in range(2)], 1)

def outline_paths(wn, thr=0.5, k=5, eps=0.6, minarea=8):
    w4 = cv2.GaussianBlur(up(wn.astype(np.float32)), (0, 0), 1.2)
    m = (w4 > thr).astype(np.uint8)
    cs, h = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    ds = []
    for c in cs:
        if cv2.contourArea(c) < minarea: continue
        pts = c.reshape(-1, 2).astype(np.float64)
        sm = smooth_closed(pts, k)
        ap = cv2.approxPolyDP(sm.astype(np.float32).reshape(-1, 1, 2), eps, True).reshape(-1, 2)
        if len(ap) >= 3: ds.append(to_d(ap, 2) + 'Z')
    return ' '.join(ds), m

def detect_text(im, fillcols=(), tol=70, maxh=16):
    """scatole delle scritte: componenti piccoli su bianco e (se ci sono riempimenti) piccoli buchi nel riempimento"""
    c = classes(im)
    redish = ((im[..., 0] - im[..., 1]) > 22) & ((im[..., 0] - im[..., 2]) > 15)
    redish = cv2.dilate(redish.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & ((im[..., 0] - im[..., 1]) > 8)
    nonwhite = ~c['white'] & ~redish & ~c['green']
    for fc in fillcols:
        reg = fill_region(im, fc, tol=tol)
        # sul riempimento: cio' che non e' colore di riempimento
        nonfill = reg & (dist_to(im, fc) > 55)
        nonwhite = np.where(reg, nonfill, nonwhite & ~reg)
    # nei riempimenti, escludi il bordo (erodi la regione) -> gia' dentro reg
    cl = clusters(nonwhite, maxh=maxh)
    return [q for q in cl if (q[3]-q[1] <= maxh) and (q[2]-q[0] <= 260) and q[4] <= 40 and not (q[4] == 1 and q[2]-q[0] <= 5 and q[3]-q[1] <= 5)]
