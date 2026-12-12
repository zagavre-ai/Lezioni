"""Mappa del docente in 3 schermate leggibili (testo 40 px) + mappa intera ridotta."""
import sys
sys.path.insert(0, '/tmp/w')
import mappa_lez8 as M
from lib import *
INTERA_ORIG = M.disegna().convert('RGB')          # layout originale a 34 px, prima di cambiare i corpi
M.FS = 40; M.LH = 48
for i in M.N: M.misura(i)
for i, n in M.N.items():
    if n['tipo'] == 'pill': n['h'] = 60
    if n['tipo'] == 'centro': n['h'] = 104
def P(i, x, y, w=None):
    n = M.N[i]; n['x'] = x; n['y'] = y
    if w is not None and w != n['w']: n['w'] = w; M.misura(i)
    if n['tipo'] == 'pill': n['h'] = 60
    if n['tipo'] == 'centro': n['h'] = 104
VIEWS = {'A': ['centro', 'cose_p', 'cose', 'prec_p', 'vg', 'mu', 'ga', 'stile_p', 'st1', 'st2', 'art_p', 'ar1', 'ar2'],
         'B': ['mov_p', 'bru', 'b_dat', 'b_art', 'b_pon', 'b_new', 'man_p', 'man'],
         'C': ['mov_p', 'cav', 'c_des', 'c_art', 'nuo', 'n_des', 'n_art']}
def layout(v):
    if v == 'A':
        P('centro', 730, 470, 460)
        P('cose_p', 70, 190, 160); P('cose', 120, 262, 720)
        P('prec_p', 70, 600, 230); P('vg', 120, 672, 420); P('mu', 120, 744, 420); P('ga', 120, 816, 420)
        P('stile_p', 1290, 190, 150); P('st1', 1340, 262, 520); P('st2', 1340, 0, 520)
        M.N['st2']['y'] = M.N['st1']['y'] + M.N['st1']['h'] + 10
        P('art_p', 1290, 600, 470); P('ar1', 1340, 672, 520); P('ar2', 1340, 744, 520)
    elif v == 'B':
        P('mov_p', 830, 150, 280)
        P('bru', 330, 280, 560)
        P('b_dat', 90, 410, 380); P('b_art', 90, 492, 380)
        P('b_pon', 520, 410, 420); P('b_new', 520, 0, 420)
        M.N['b_new']['y'] = M.N['b_pon']['y'] + M.N['b_pon']['h'] + 28
        P('man_p', 1010, 291, 240); P('man', 990, 380, 860)
    else:
        P('mov_p', 830, 150, 280)
        P('cav', 140, 280, 680); P('c_des', 140, 0, 680)
        M.N['c_des']['y'] = M.N['cav']['y'] + M.N['cav']['h'] + 14
        P('c_art', 140, 0, 680); M.N['c_art']['y'] = M.N['c_des']['y'] + M.N['c_des']['h'] + 12
        P('nuo', 1030, 280, 760); P('n_des', 1030, 0, 760)
        M.N['n_des']['y'] = M.N['nuo']['y'] + M.N['nuo']['h'] + 14
        P('n_art', 1030, 0, 760); M.N['n_art']['y'] = M.N['n_des']['y'] + M.N['n_des']['h'] + 12
def conn(d, vis, v):
    R, cx, cy, retta, curva = M.rect, M.cx, M.cy, M.retta, M.curva
    ok = lambda *ids: all(i in vis for i in ids)
    NO = M.NOTTE
    if v == 'A':
        if ok('centro', 'cose_p'): curva(d, (cx('centro'), R('centro')[1]), 't', (R('cose_p')[2], cy('cose_p')), 'r', k=0.2)
        if ok('centro', 'prec_p'): curva(d, (R('centro')[0], cy('centro')), 'l', (R('prec_p')[2], cy('prec_p')), 'r', k=0.3)
        if ok('centro', 'stile_p'): curva(d, (cx('centro'), R('centro')[1]), 't', (R('stile_p')[0], cy('stile_p')), 'l', k=0.2)
        if ok('centro', 'art_p'): curva(d, (R('centro')[2], cy('centro')), 'r', (R('art_p')[0], cy('art_p')), 'l', k=0.3)
        for p, figli in (('cose_p', ['cose']), ('prec_p', ['vg', 'mu', 'ga']), ('stile_p', ['st1', 'st2']), ('art_p', ['ar1', 'ar2'])):
            fs = [f for f in figli if f in vis]
            if p in vis and fs:
                bx = R(p)[0] + 26; ymax = max(cy(f) for f in fs)
                d.line([(bx, R(p)[3]), (bx, ymax)], fill=NO, width=4)
                for f in fs: retta(d, (bx, cy(f)), (R(f)[0], cy(f)))
    else:
        top = ['bru'] if v == 'B' else ['cav', 'nuo']
        fm = [f for f in top if ok('mov_p', f)]
        if fm:
            yb = R('mov_p')[3] + 38
            d.line([(cx('mov_p'), R('mov_p')[3]), (cx('mov_p'), yb)], fill=NO, width=4)
            xs = [cx(f) for f in fm] + [cx('mov_p')]
            d.line([(min(xs), yb), (max(xs), yb)], fill=NO, width=4)
            for f in fm: retta(d, (cx(f), yb), (cx(f), R(f)[1]))
        def bus(par, figli, bx):
            fs = [f for f in figli if f in vis]
            if par in vis and fs:
                p0 = (R(par)[0], cy(par)); ymax = max(cy(f) for f in fs)
                d.line([p0, (bx, p0[1]), (bx, ymax)], fill=NO, width=4)
                for f in fs: retta(d, (bx, cy(f)), (R(f)[0], cy(f)))
        if v == 'B':
            bus('bru', ['b_dat', 'b_art'], 52)
            if ok('bru', 'b_pon'): retta(d, (cx('b_pon'), R('bru')[3]), (cx('b_pon'), R('b_pon')[1]))
            if ok('b_pon', 'b_new'): retta(d, (cx('b_pon'), R('b_pon')[3]), (cx('b_new'), R('b_new')[1]))
            if ok('bru', 'man_p'): retta(d, (R('bru')[2], cy('bru')), (R('man_p')[0], cy('man_p')))
            if ok('man_p', 'man'): retta(d, (cx('man_p'), R('man_p')[3]), (cx('man_p'), R('man')[1]))
        else:
            bus('cav', ['c_des', 'c_art'], 100); bus('nuo', ['n_des', 'n_art'], 990)
def disegna_v(v, visibili=None, giallo=None):
    layout(v)
    vis = set(VIEWS[v]) if visibili is None else set(visibili) & set(VIEWS[v])
    im = Image.new('RGBA', (W, H), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((60, 34), M.TITOLO, font=font('brico', 56), fill=BLU)
    M.legenda(im)
    conn(d, vis, v)
    for i in VIEWS[v]:
        if i in vis: M.disegna_nodo(im, i, giallo=(giallo is not None and i == giallo))
    return im
def intera():
    s = 0.93; w, h = int(1920 * s), int(1080 * s)
    im = Image.new('RGB', (1920, 1080), (255, 255, 255))
    im.paste(INTERA_ORIG.resize((w, h), Image.LANCZOS), ((1920 - w) // 2, (1080 - h) // 2))
    return im
if __name__ == '__main__':
    for v in 'ABC':
        im = disegna_v(v).convert('RGB'); im.save(f'/tmp/w/vista_{v}.png')
        from PIL import ImageChops
        print(v, ImageChops.difference(im, Image.new('RGB', im.size, (255, 255, 255))).getbbox())
        ids = VIEWS[v]
        for a in range(len(ids)):
            for b in range(a + 1, len(ids)):
                r1, r2 = M.rect(ids[a]), M.rect(ids[b])
                if r1[0] < r2[2] and r2[0] < r1[2] and r1[1] < r2[3] and r2[1] < r1[3]: print('SOVRAPPOSTI', ids[a], ids[b])
    intera().save('/tmp/w/vista_intera.png')
