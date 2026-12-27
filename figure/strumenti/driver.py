"""Pilota: figura -> SVG a livelli (riempimenti, linee a centro-tratto, scritte vere)."""
import sys, json; sys.path.insert(0, '/home/user/Lezioni/figure/strumenti')
from build import *
from lib import *
SRC = '/tmp/claude-0/s/959506273160/scratchpad/l12/o%d.png'

def sample_base(im, sel, q=3):
    px = im[sel]; d = np.linalg.norm(px - 255, axis=1)
    k = d >= np.percentile(d, 100 - q)
    return px[k].mean(0)

def poly_from_mask(m, eps=0.45, k=5, minarea=40):
    m4 = cv2.resize(m.astype(np.uint8) * 255, None, fx=S, fy=S, interpolation=cv2.INTER_LINEAR)
    m4 = cv2.GaussianBlur(m4, (0, 0), 1.5)
    m4 = (m4 > 127).astype(np.uint8)
    cs, h = cv2.findContours(m4, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    ds = []
    for c in cs:
        if cv2.contourArea(c) < minarea: continue
        pts = smooth_closed(c.reshape(-1, 2).astype(np.float64), k)
        ap = cv2.approxPolyDP(pts.astype(np.float32).reshape(-1, 1, 2), eps * S, True).reshape(-1, 2)
        if len(ap) >= 3: ds.append(to_d(ap, 2) + 'Z')
    return ' '.join(ds)

def stroke_layer(w, color_base, name, thr_rel=0.5, bridge=40, trim=7, minlen=12, eps=1.2, k=9):
    pk = np.percentile(w[w > 0.05], 97) if (w > 0.05).any() else 1
    w4 = up(w.astype(np.float32))
    polys, m4 = line_paths3(w4, thr_rel * pk, trim=trim, bridge=bridge, minlen=minlen, eps=eps, k=k)
    L, wd, a = calib_stroke(w, polys, m4)
    sm = stroke_mask(polys, m4.shape, wd)
    patch, res = residual_patches(m4, sm)
    col = 255 - a * (255 - np.array(color_base, float))
    return dict(name=name, polys=polys, width=wd, a=a, color=rgbhex(col) if np.ndim(col)==0 else rgbhex(255 - a*(255-np.array(color_base,float))), patch=patch, L=L, res=res, m4=m4)

def svg_layer(Ld, bg=None):
    c = Ld['color']
    out = [f'<g id="{Ld["name"]}" fill="none" stroke="{c}" stroke-width="{Ld["width"]:.2f}" stroke-linecap="round" stroke-linejoin="round">']
    out += [f'<path d="{to_d(p)}"/>' for p in Ld['polys']]
    out.append('</g>')
    if Ld['patch']: out.append(f'<path fill="{c}" d="{Ld["patch"]}"/>')
    return '\n'.join(out)

def rot_text(s, box, rot, color, weight=500):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1 + 1) / 2, (y0 + y1 + 1) / 2
    ln = (y1 - y0 + 1) if abs(rot) == 90 else (x1 - x0 + 1)
    hh = (x1 - x0 + 1) if abs(rot) == 90 else (y1 - y0 + 1)
    size, x, y = fit_text(s, (-ln / 2, -hh / 2, ln / 2, hh / 2))
    return f'<text transform="translate({cx:.2f} {cy:.2f}) rotate({rot})" x="{x:.2f}" y="{y:.2f}" font-size="{size:.2f}" font-weight="{weight}" fill="{color}">{s}</text>'

def run(spec):
    n = spec['n']; im = load(SRC % n); H, W, _ = im.shape
    cl = classes(im)
    work = im.copy()
    fills = spec.get('fills', [])
    regs = []
    for fc in fills:
        regs.append(fill_region(im, fc, tol=spec.get('filltol', 60)))
    anyreg = np.zeros((H, W), bool)
    for r in regs: anyreg |= r
    clusters_ = json.load(open(SRC.replace('o%d.png', 'cl%d.json') % n)) if spec.get('use_clusters', True) else []
    texts = []   # (string, box, kind, opts)
    for it in spec['texts']:
        key, s = it[0], it[1]; o = it[2] if len(it) > 2 else {}
        if isinstance(key, int): box = clusters_[key][:4]
        else:
            rx0, ry0, rx1, ry1 = key
            sub = im[ry0:ry1+1, rx0:rx1+1]
            rd = ((sub[..., 0] - sub[..., 1]) > 12) & ((sub[..., 0] - sub[..., 2]) > 8)
            ink = (sub.min(2) < 200) & ~rd
            ys, xs = np.nonzero(ink)
            box = [rx0 + xs.min(), ry0 + ys.min(), rx0 + xs.max(), ry0 + ys.max()]
        texts.append((s, box, o))
    # cancella le scritte dal lavoro
    for s, (x0, y0, x1, y1), o in texts:
        pad = o.get('pad', 1)
        sub = work[max(0, y0 - pad):y1 + pad + 1, max(0, x0 - pad):x1 + pad + 1]
        inreg = None
        for fc, rg in zip(fills, regs):
            if rg[(y0 + y1) // 2, (x0 + x1) // 2]: inreg = fc
        sub[...] = inreg if inreg is not None else 255
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', f'<rect width="{W}" height="{H}" fill="#fff"/>']
    report = {}
    # riempimenti
    for fc, rg in zip(fills, regs):
        svg.append(f'<path id="riempimento" fill="{rgbhex(spec.get("fillcolor", fc))}" fill-rule="evenodd" d="{poly_from_mask(rg)}"/>')
        # linee dentro al riempimento
        wf = weight_for(work, spec.get('infill_base', (60, 70, 80)), bg=fc)
        sel = rg & cv2.erode(rg.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
        wf = np.where(sel, wf, 0)
        if (wf > 0.2).sum() > 20:
            Ld = stroke_layer(wf, spec.get('infill_base', (60, 70, 80)), 'linee_nel_pezzo')
            # il colore sul riempimento: miscela fra fc e base
            a = Ld['a']; Ld['color'] = rgbhex(np.array(fc, float) + a * (np.array(spec.get('infill_base', (60, 70, 80)), float) - np.array(fc, float)))
            svg.append(svg_layer(Ld)); report['linee_nel_pezzo'] = (Ld['L'], Ld['width'], Ld['a'], Ld['res'])
    # livelli di linea su bianco
    c = classes(work)
    redish = ((work[..., 0] - work[..., 1]) > 22) & ((work[..., 0] - work[..., 2]) > 15)
    for name, sel, base in spec.get('layers_auto', [('rosso', redish & ~anyreg, None), ('grigio', (c['sat'] < 45) & ~c['white'] & ~anyreg, None)]):
        if base is None: base = sample_base(work, sel)
        w = weight_for(work, base); w = np.where(sel, w, 0)
        if (w > 0.2).sum() < 10: continue
        Ld = stroke_layer(w, base, name)
        svg.append(svg_layer(Ld)); report[name] = (Ld['L'], Ld['width'], Ld['a'], Ld['res'], rgbhex(base))
    # scritte
    svg.append('<g font-family="Figtree, sans-serif">')
    for s, box, o in texts:
        x0, y0, x1, y1 = box
        inreg = any(rg[(y0 + y1) // 2, (x0 + x1) // 2] for rg in regs)
        col = o.get('color') or ('#ffffff' if inreg else text_color(im, box))
        wgt = o.get('weight', 400 if (y1 - y0) > 11 and not inreg and (x1 - x0) > 60 else 500)
        s2 = s.replace('&', '&amp;')
        if o.get('rot'):
            svg.append(rot_text(s2, box, o['rot'], col, wgt))
        else:
            size, x, y = fit_text(s, (x0, y0, x1 + 1, y1 + 1))
            svg.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size:.2f}" font-weight="{wgt}" fill="{col}">{s2}</text>')
    svg.append('</g></svg>')
    open(f'/tmp/claude-0/s/959506273160/scratchpad/l12/fig{n}.svg', 'w').write('\n'.join(svg))
    return report
