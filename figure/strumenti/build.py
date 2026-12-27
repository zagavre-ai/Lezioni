"""Costruisce l'SVG di una figura da una specifica (vedi figNN.py)."""
import sys, json; sys.path.insert(0, '/home/user/Lezioni/figure/strumenti')
from lib import *

WORK = '/tmp/claude-0/s/959506273160/scratchpad/l12/'
def rgbhex(c): return '#%02x%02x%02x' % tuple(int(round(v)) for v in c)

def ink_color_of(im, sel, q=3):
    px = im[sel]
    d = 255 - px.min(1)
    k = d >= np.percentile(d, 100 - q)
    return px[k].mean(0)

def weight_for(im, base, bg=(255, 255, 255)):
    """peso 0..1 di quanto un pixel si avvicina al colore 'base' partendo dallo sfondo"""
    bg = np.array(bg, float); base = np.array(base, float)
    v = base - bg
    t = ((im - bg) @ v) / (v @ v)
    perp = np.linalg.norm((im - bg) - t[..., None] * v, axis=2)
    t = np.clip(t, 0, 1)
    t[perp > 70] = 0
    return t

def line_layer(im, selmask, base, name, thr_rel=0.5, eps=1.0, peak_q=97, bg=(255, 255, 255)):
    w = weight_for(im, base, bg)
    w = np.where(selmask, w, 0)
    pk = np.percentile(w[w > 0.05], peak_q) if (w > 0.05).any() else 1
    ink = w.sum()
    sg = 3.0
    wb = cv2.GaussianBlur(up(w.astype(np.float32)), (0, 0), sg)
    pk = np.percentile(wb[wb > 0.03], peak_q)
    d, area = layer_poly(w, thr_rel * pk, eps, sigma=sg)
    cover = area / (S * S)
    # intensita' del riempimento per pareggiare l'inchiostro originale
    a = min(1.0, ink / max(cover, 1))
    col = np.array(bg, float) + a * (np.array(base, float) - np.array(bg, float))
    return dict(name=name, d=d, color=rgbhex(col), a=a, ink=ink, cover=cover, peak=pk)

def text_el(s, box, color, bold=False, extra=''):
    size, x, y = fit_text(s, box, bold)
    s2 = s.replace('&', '&amp;').replace('<', '&lt;')
    return f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size:.2f}" fill="{color}"{" font-weight=\"600\"" if bold else ""}{extra}>{s2}</text>'

def text_color(im, box, bg=(255, 255, 255)):
    x0, y0, x1, y1 = box
    p = im[y0:y1+1, x0:x1+1].reshape(-1, 3).astype(float)
    d = np.linalg.norm(p - np.array(bg), axis=1)
    k = d >= np.percentile(d, 90)
    return rgbhex(p[k].mean(0))
