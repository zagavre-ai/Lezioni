"""Mappa del docente (Espressionismo) ridisegnata in vettoriale-nitido: stessa struttura, stesse parole.
Colori BES: pesca centrale, celeste date, paglierino parole chiave, menta esempi/opere, lilla conseguenze."""
import math, sys
sys.path.insert(0, '/tmp/w')
from lib import *

COL = {  # riempimento, bordo
    'pesca': ((255, 217, 184), (226, 133, 61)),
    'celeste': ((207, 232, 251), (60, 140, 205)),
    'paglia': ((255, 243, 176), (200, 170, 20)),
    'menta': ((205, 239, 217), (50, 160, 100)),
    'lilla': ((227, 212, 245), (140, 100, 200)),
}
FS = 34
LH = 40

def wrapw(d, t, f, w):
    return wrap(d, t, f, w - 28)

# ogni nodo: id, testo(o lista), colore, x, y, w, tipo  ('box','pill','lista','centro')
N = {}
def nodo(i, testo, col, x, y, w, tipo='box', padre=None, ancora=None):
    N[i] = dict(id=i, testo=testo, col=col, x=x, y=y, w=w, tipo=tipo, padre=padre, ancora=ancora)

TITOLO = "Che cos'è l'Espressionismo?"
nodo('centro', "ESPRESSIONISMO", 'pesca', 760, 232, 460, 'centro')
nodo('cose_p', "cos'è", 'paglia', 20, 118, 130, 'pill', 'centro')
nodo('cose', "un movimento artistico europeo nato in Germania nel 1905", 'celeste', 70, 180, 560, 'box', 'cose_p')
nodo('prec_p', "precursori", 'paglia', 20, 296, 200, 'pill', 'centro')
nodo('vg', "Vincent Van Gogh", 'menta', 70, 358, 330, 'box', 'prec_p')
nodo('mu', "Edvard Munch", 'menta', 70, 0, 330, 'box', 'prec_p')
nodo('ga', "Paul Gauguin", 'menta', 70, 0, 330, 'box', 'prec_p')
nodo('stile_p', "stile", 'paglia', 1280, 118, 120, 'pill', 'centro')
nodo('st1', "deformazioni di volti, figure violente", 'paglia', 1328, 180, 580, 'box', 'stile_p')
nodo('st2', "colori forti e contrastati; marcata linea di contorno", 'paglia', 1328, 0, 580, 'box', 'stile_p')
nodo('art_p', "gli artisti rappresentano", 'paglia', 1280, 0, 400, 'pill', 'centro')
nodo('ar1', "il proprio stato d'animo", 'lilla', 1328, 0, 420, 'box', 'art_p')
nodo('ar2', "il dramma esistenziale", 'lilla', 1328, 0, 420, 'box', 'art_p')
nodo('mov_p', "movimenti", 'paglia', 840, 458, 240, 'pill', 'centro')
nodo('bru', "Die Brücke (Il Ponte)", 'celeste', 300, 562, 420, 'box', 'mov_p')
nodo('b_dat', "1905, a Dresda", 'celeste', 40, 694, 290, 'box', 'bru')
nodo('b_art', ["Kirchner", "Schmidt-Rottluff", "Heckel"], 'menta', 40, 0, 326, 'lista', 'bru')
nodo('b_pon', "un ponte simbolico tra l'artista e il mondo", 'paglia', 385, 694, 290, 'box', 'bru')
nodo('b_new', "l'arte verso nuovi mondi espressivi", 'paglia', 385, 0, 290, 'box', 'b_pon')
nodo('man_p', "manifesto", 'paglia', 750, 572, 190, 'pill', 'bru')
nodo('man', ["rifiuto dell'arte elegante", "rappresentazione libera di idee, stati d'animo", "immagini aggressive",
             "figure deformate", "rifiuto della prospettiva e del chiaroscuro", "colori forti", "linee spigolose"],
     'paglia', 690, 646, 560, 'numlista', 'man_p')
nodo('cav', "Il Cavaliere Azzurro (1911)", 'celeste', 1290, 562, 320, 'box', 'mov_p')
nodo('c_des', "ricercano una espressione spirituale attraverso il colore e la forma", 'paglia', 1290, 0, 320, 'box', 'cav')
nodo('c_art', ["Kandinskij", "Marc", "Klee", "Macke"], 'menta', 1290, 0, 320, 'lista', 'cav')
nodo('nuo', "Nuova Oggettività (1920)", 'celeste', 1655, 562, 245, 'box', 'mov_p')
nodo('n_des', "rappresentano la miseria sociale e morale", 'lilla', 1655, 0, 245, 'box', 'nuo')
nodo('n_art', ["Grosz", "Otto Dix"], 'menta', 1655, 0, 245, 'lista', 'nuo')

def misura(i):
    n = N[i]
    tmp = Image.new('RGB', (10, 10)); d = ImageDraw.Draw(tmp)
    f = font('figm', FS)
    t, w = n['testo'], n['w']
    if n['tipo'] == 'centro':
        n['h'] = 96; return
    if n['tipo'] == 'pill':
        n['h'] = 50; return
    if n['tipo'] == 'box':
        righe = wrapw(d, t, f, w)
        n['righe'] = righe; n['h'] = len(righe) * LH + 14
    elif n['tipo'] == 'lista':
        righe = []
        for it in t: righe += wrap(d, it, f, w - 28 - 36)
        n['h'] = sum(len(wrap(d, it, f, w - 28 - 36)) for it in t) * LH + 14
    elif n['tipo'] == 'numlista':
        n['h'] = sum(len(wrap(d, f'{k}. ' + it, f, w - 28 - 6)) for k, it in enumerate(t, 1)) * LH + 14
for i in N: misura(i)

def sotto(a, b, gap=8): N[b]['y'] = N[a]['y'] + N[a]['h'] + gap
sotto('vg', 'mu'); sotto('mu', 'ga')
sotto('st1', 'st2', 6); sotto('st2', 'art_p', 12); sotto('art_p', 'ar1', 8); sotto('ar1', 'ar2', 6)
N['cav']['h'] = max(N['cav']['h'], 94)
for a, b in (('cav', 'c_des'), ('nuo', 'n_des')): sotto(a, b, 14)
sotto('c_des', 'c_art', 10); sotto('n_des', 'n_art', 10)
sotto('b_dat', 'b_art', 10); sotto('b_pon', 'b_new', 12)

def rect(i):
    n = N[i]; return (n['x'], n['y'], n['x'] + n['w'], n['y'] + n['h'])

def bordo(i, lato):
    x0, y0, x1, y1 = rect(i)
    return {'t': ((x0 + x1) / 2, y0), 'b': ((x0 + x1) / 2, y1), 'l': (x0, (y0 + y1) / 2), 'r': (x1, (y0 + y1) / 2)}[lato]

def cx(i): return (rect(i)[0] + rect(i)[2]) / 2
def cy(i): return (rect(i)[1] + rect(i)[3]) / 2

def punta(d, p, a, col=NOTTE, L=16):
    ax, ay = p
    d.polygon([(ax, ay), (ax - L * math.cos(a - 0.45), ay - L * math.sin(a - 0.45)), (ax - L * math.cos(a + 0.45), ay - L * math.sin(a + 0.45))], fill=col)

def curva(d, p0, l0, p1, l1, w=4, col=NOTTE, k=0.45):
    t = {'t': (0, -1), 'b': (0, 1), 'l': (-1, 0), 'r': (1, 0)}
    (x0, y0), (x1, y1) = p0, p1
    dist = math.hypot(x1 - x0, y1 - y0) * k
    c0 = (x0 + t[l0][0] * dist, y0 + t[l0][1] * dist); c1 = (x1 + t[l1][0] * dist, y1 + t[l1][1] * dist)
    pts = []
    for s in range(61):
        u = s / 60
        pts.append(((1 - u) ** 3 * x0 + 3 * (1 - u) ** 2 * u * c0[0] + 3 * (1 - u) * u ** 2 * c1[0] + u ** 3 * x1,
                    (1 - u) ** 3 * y0 + 3 * (1 - u) ** 2 * u * c0[1] + 3 * (1 - u) * u ** 2 * c1[1] + u ** 3 * y1))
    d.line(pts, fill=col, width=w, joint='curve')
    ax, ay = pts[-1]; bx, by = pts[-5]
    punta(d, (ax, ay), math.atan2(ay - by, ax - bx))

def retta(d, p0, p1, w=4, col=NOTTE, freccia=True):
    d.line([p0, p1], fill=col, width=w)
    if freccia: punta(d, p1, math.atan2(p1[1] - p0[1], p1[0] - p0[0]))

def bus(d, p0, bx, figli, w=4):
    """dal punto p0 (lato sinistro del genitore) a sinistra fino a bx, poi giu', poi frecce nei figli"""
    ymax = max(cy(f) for f in figli)
    d.line([p0, (bx, p0[1]), (bx, ymax)], fill=NOTTE, width=w)
    for f in figli: retta(d, (bx, cy(f)), (rect(f)[0], cy(f)), w)

# kind: (padre, figli) disegnabili solo se tutti visibili
def collegamenti(d, vis):
    def ok(*ids): return all(i in vis for i in ids)
    R = rect
    if ok('centro', 'cose_p'): curva(d, (cx('centro'), R('centro')[1]), 't', (R('cose_p')[2], cy('cose_p')), 'r', k=0.16)
    if ok('centro', 'prec_p'): curva(d, (R('centro')[0], cy('centro')), 'l', (R('prec_p')[2], cy('prec_p')), 'r')
    if ok('centro', 'stile_p'): curva(d, (cx('centro'), R('centro')[1]), 't', (R('stile_p')[0], cy('stile_p')), 'l', k=0.2)
    if ok('centro', 'art_p'): curva(d, (R('centro')[2], cy('centro')), 'r', (R('art_p')[0], cy('art_p')), 'l')
    if ok('centro', 'mov_p'): retta(d, (cx('centro'), R('centro')[3]), (cx('mov_p'), R('mov_p')[1]))
    for p, figli in (('cose_p', ['cose']), ('prec_p', ['vg', 'mu', 'ga']), ('stile_p', ['st1', 'st2']), ('art_p', ['ar1', 'ar2'])):
        fs = [f for f in figli if f in vis]
        if p in vis and fs:
            bx = R(p)[0] + 24
            ymax = max(cy(f) for f in fs)
            d.line([(bx, R(p)[3]), (bx, ymax)], fill=NOTTE, width=4)
            for f in fs: retta(d, (bx, cy(f)), (R(f)[0], cy(f)))
    fm = [f for f in ('bru', 'cav', 'nuo') if ok('mov_p', f)]
    if fm:
        yb = 538
        d.line([(cx('mov_p'), R('mov_p')[3]), (cx('mov_p'), yb)], fill=NOTTE, width=4)
        xs = [cx(f) for f in fm] + [cx('mov_p')]
        d.line([(min(xs), yb), (max(xs), yb)], fill=NOTTE, width=4)
        for f in fm: retta(d, (cx(f), yb), (cx(f), R(f)[1]))
    if ok('bru', 'b_pon'): retta(d, (cx('b_pon'), R('bru')[3]), (cx('b_pon'), R('b_pon')[1]))
    if ok('b_pon', 'b_new'): retta(d, (cx('b_pon'), R('b_pon')[3]), (cx('b_new'), R('b_new')[1]))
    fs = [f for f in ('b_dat', 'b_art') if f in vis]
    if ok('bru') and fs: bus(d, (R('bru')[0], cy('bru')), 22, fs)
    if ok('bru', 'man_p'): retta(d, (R('bru')[2], cy('bru')), (R('man_p')[0], cy('man_p')))
    if ok('man_p', 'man'): retta(d, (cx('man_p'), R('man_p')[3]), (cx('man_p'), R('man')[1]))
    fs = [f for f in ('c_des', 'c_art') if f in vis]
    if ok('cav') and fs: bus(d, (R('cav')[0], cy('cav')), 1272, fs)
    fs = [f for f in ('n_des', 'n_art') if f in vis]
    if ok('nuo') and fs: bus(d, (R('nuo')[0], cy('nuo')), 1636, fs)

def disegna_nodo(im, i, giallo=False):
    n = N[i]; d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = rect(i)
    fill, brd = COL[n['col']]
    if giallo: fill, brd = (255, 230, 0), (200, 160, 0)
    f = font('figm', FS); fb = font('figb', FS)
    if n['tipo'] == 'centro':
        d.rounded_rectangle((x0, y0, x1, y1), 48, fill=fill, outline=brd, width=5)
        t = n['testo']; f2 = font('brico', 46)
        d.text(((x0 + x1) / 2 - d.textlength(t, font=f2) / 2, y0 + 20), t, font=f2, fill=NOTTE); return
    if n['tipo'] == 'pill':
        d.rounded_rectangle((x0, y0, x1, y1), 25, fill=fill, outline=brd, width=4)
        t = n['testo']; d.text(((x0 + x1) / 2 - d.textlength(t, font=fb) / 2, y0 + 5), t, font=fb, fill=NOTTE); return
    d.rounded_rectangle((x0, y0, x1, y1), 14, fill=fill, outline=brd, width=4)
    if n['tipo'] == 'box':
        yy = y0 + 10
        for r in n['righe']:
            d.text((x0 + 14, yy), r, font=f, fill=NOTTE); yy += LH
    elif n['tipo'] == 'lista':
        yy = y0 + 10
        for it in n['testo']:
            ls = wrap(d, it, f, n['w'] - 28 - 36)
            d.ellipse((x0 + 16, yy + 14, x0 + 28, yy + 26), fill=NOTTE)
            for l in ls:
                d.text((x0 + 40, yy), l, font=f, fill=NOTTE); yy += LH
    elif n['tipo'] == 'numlista':
        yy = y0 + 10
        for k, it in enumerate(n['testo'], 1):
            ls = wrap(d, f'{k}. ' + it, f, n['w'] - 34)
            for l in ls:
                d.text((x0 + 14, yy), l, font=f, fill=NOTTE); yy += LH

def legenda(im):
    d = ImageDraw.Draw(im)
    voci = [('pesca', 'Concetto centrale'), ('celeste', 'Date e sequenze'), ('paglia', 'Parole chiave'), ('menta', 'Esempi e opere'), ('lilla', 'Conseguenze')]
    f = font('figs', 28)
    pos = [(960, 18), (1280, 18), (1600, 18), (960, 62), (1280, 62)]
    for (c, t), (x, y) in zip(voci, pos):
        fill, brd = COL[c]
        d.rounded_rectangle((x, y + 4, x + 34, y + 34), 8, fill=fill, outline=brd, width=3)
        d.text((x + 44, y), t, font=f, fill=NOTTE)

def disegna(visibili=None, giallo=None, titolo=True, size=(W, H)):
    """visibili: insieme di id da mostrare (None = tutti)"""
    im = Image.new('RGBA', (W, H), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    if titolo:
        d.text((20, 14), TITOLO, font=font('brico', 52), fill=BLU)
    legenda(im)
    vis = set(N) if visibili is None else set(visibili)
    collegamenti(d, vis)
    for i in N:
        if i in vis: disegna_nodo(im, i, giallo=(giallo is not None and i in (giallo if isinstance(giallo, (set, list, tuple)) else {giallo})))
    return im

# passi di costruzione (ramo per ramo) e voci
PASSI = [  # (voce, [(id nodi mostrati insieme)...])
    ('M_MAPPA_1', [['centro'], ['cose_p', 'cose'], ['prec_p', 'vg', 'mu', 'ga']]),
    ('M_MAPPA_2', [['stile_p', 'st1', 'st2'], ['art_p', 'ar1', 'ar2']]),
    ('M_MAPPA_3', [['mov_p', 'bru', 'b_dat', 'b_pon', 'b_new', 'b_art'], ['man_p', 'man']]),
    ('M_MAPPA_4', [['cav', 'c_des', 'c_art'], ['nuo', 'n_des', 'n_art']]),
]

if __name__ == '__main__':
    im = disegna()
    im.convert('RGB').save('/tmp/w/mappa_test.png')
    # controllo sovrapposizioni
    ids = list(N)
    for a in range(len(ids)):
        for b in range(a + 1, len(ids)):
            r1, r2 = rect(ids[a]), rect(ids[b])
            if r1[0] < r2[2] and r2[0] < r1[2] and r1[1] < r2[3] and r2[1] < r1[3]:
                print('SOVRAPPOSTI', ids[a], ids[b], r1, r2)
    print({i: (N[i]['y'] + N[i]['h']) for i in N if N[i]['y'] + N[i]['h'] > 1070})
