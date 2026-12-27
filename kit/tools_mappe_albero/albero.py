#!/usr/bin/env python3
"""Mappe ad albero della prof (titolo, rami, riquadri con elenchi) -> HTML vettoriale 1920x1080 con colori BES.
uso: albero.py mappa.json out.html    (scrive anche out.layout.json con l'ordine dei passi)
Testo >= 34 px (Figtree), titoli Bricolage 800, legenda in alto a destra, nessun testo piu' piccolo di 34 px
salvo l'etichetta in alto a sinistra e la legenda (non fanno parte della mappa)."""
import json, sys, os, html
from PIL import ImageFont
QUI = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(QUI, '..', 'caratteri')
FS = 34          # corpo
FT = 34          # intestazioni rami (Bricolage)
FC = 52          # centro
LH = 1.28
COL = dict(
  pes=('#FFDCC6', '#C2410C'), cel=('#DCEEFB', '#1D4ED8'), pag=('#FFF3BF', '#A16207'),
  men=('#DDF3E4', '#15803D'), lil=('#EBDDF7', '#7E22CE'))
LEG = [('pes', 'concetto centrale'), ('cel', 'date e sequenze'), ('pag', 'parole chiave'), ('men', 'esempi e opere'), ('lil', 'conseguenze')]
_f = {}
def font(nome, sz):
    k = (nome, sz)
    if k not in _f: _f[k] = ImageFont.truetype(os.path.join(FD, nome), sz)
    return _f[k]
REG, BLD, BRI = 'Figtree-Regular.ttf', 'Figtree-Bold.ttf', 'BricolageGrotesque-ExtraBold.ttf'

def wrap(txt, fnt, w):
    righe, cur = [], ''
    for p in txt.split(' '):
        t = (cur + ' ' + p).strip()
        if fnt.getlength(t) <= w or not cur: cur = t
        else: righe.append(cur); cur = p
    righe.append(cur); return righe

# un riquadro: lista di "righe" {tipo: 'g' (titolo gruppo) | 'b' (puntino) | 'bb' (sotto-puntino), testo}
def box_items(b):
    out = []
    for g in b['gruppi']:
        if g.get('t'): out.append(('g', g['t']))
        for v in g.get('v', []):
            if isinstance(v, list):
                for s in v: out.append(('bb', s))
            elif v.startswith('§'): out.append(('p', v[1:]))
            else: out.append(('b', v))
    return out
INDENT = {'g': 0, 'b': 34, 'bb': 76, 'p': 34}
PADX, PADY = 26, 20
def misura(items, w):
    """altezza e righe spezzate per un riquadro largo w"""
    righe = []
    for tipo, t in items:
        f = font(BLD if tipo == 'g' else REG, FS)
        for i, r in enumerate(wrap(t, f, w - 2 * PADX - INDENT[tipo] - 26)):
            righe.append((tipo, r, i == 0))
    return righe, int(len(righe) * FS * LH + 2 * PADY)
def natural_w(items):
    m = 0
    for tipo, t in items:
        f = font(BLD if tipo == 'g' else REG, FS)
        m = max(m, f.getlength(t) + INDENT[tipo])
    return int(m + 2 * PADX + 6)

def layout(M):
    W, H, MARG, GAP = 1920, 1080, 44, 28
    rami = M['rami']
    cols = []   # (ramo_idx, box_idx)
    for i, r in enumerate(rami):
        for j, b in enumerate(r['box']): cols.append((i, j))
    nat = {c: natural_w(box_items(rami[c[0]]['box'][c[1]])) for c in cols}
    # larghezza: min 380 ; ripartisco finche' entrano
    disp = W - 2 * MARG - GAP * (len(cols) - 1)
    wid = {c: min(nat[c], 760) for c in cols}
    f0 = font(BRI, FT); mn = {c: 330 for c in cols}
    for i, r in enumerate(rami):
        cs = [c for c in cols if c[0] == i]
        need = int(max(f0.getlength(w_) for w_ in r['testo'].upper().split()) + 70)
        for c in cs: mn[c] = max(mn[c], int(need / len(cs)) if len(cs) > 1 else need)
    for c in cols: wid[c] = max(wid[c], mn[c])
    while sum(wid.values()) > disp:
        cand = [k for k in wid if wid[k] > mn[k]]
        if not cand: break
        c = max(cand, key=lambda k: wid[k] - mn[k]); wid[c] -= 8
    # se avanza spazio, distribuisco in modo proporzionale (riquadri piu' larghi = meno righe)
    extra = disp - sum(wid.values())
    if extra > 0:
        for c in cols: wid[c] += int(extra * nat[c] / sum(nat.values()))
    # bilanciamento: tolgo larghezza ai riquadri bassi e la do a quello piu' alto
    items = {c: box_items(rami[c[0]]['box'][c[1]]) for c in cols}
    for _ in range(400):
        hh = {c: misura(items[c], wid[c])[1] for c in cols}
        hi = max(cols, key=lambda c: hh[c])
        lo = [c for c in cols if c != hi and wid[c] > mn[c] + 8 and hh[c] < hh[hi] - 60]
        if not lo: break
        l = min(lo, key=lambda c: hh[c] * 1.0 - (wid[c] - mn[c]) * 0.2)
        wid[hi] += 8; wid[l] -= 8
    # posizioni x
    x = MARG; pos = {}
    for c in cols:
        pos[c] = [x, wid[c]]; x += wid[c] + GAP
    # intestazioni rami: centrate sulle loro colonne
    heads = []
    for i, r in enumerate(rami):
        cs = [c for c in cols if c[0] == i]
        x0 = pos[cs[0]][0]; x1 = pos[cs[-1]][0] + pos[cs[-1]][1]
        wc = x1 - x0
        hw = wc if len(cs) == 1 else min(wc, 700)
        cx = (x0 + x1) / 2
        f = font(BRI, FT)
        righe = wrap(r['testo'].upper(), f, hw - 2 * 22 - 22)
        hh = int(len(righe) * FT * 1.2 + 34)
        heads.append(dict(i=i, cx=cx, w=hw, righe=righe, h=hh))
    # centro
    cf = font(BRI, FC)
    cw = min(1180, max(700, int(cf.getlength(M['centro']['testo'].upper())) + 90))
    cr = wrap(M['centro']['testo'].upper(), cf, cw - 60)
    if len(cr) > 1: cw = 1040; cr = wrap(M['centro']['testo'].upper(), cf, cw - 60)
    ch = int(len(cr) * FC * 1.15 + 40)
    # verticale
    ytop = 96
    ycentro = ytop
    yhead = ycentro + ch + 54
    hmax = max(h['h'] for h in heads)
    ybox = yhead + hmax + 48
    boxes = []
    bottom = 0
    for c in cols:
        items = box_items(rami[c[0]]['box'][c[1]])
        righe, hgt = misura(items, pos[c][1])
        boxes.append(dict(c=c, x=pos[c][0], w=pos[c][1], y=ybox, h=hgt, righe=righe))
        bottom = max(bottom, ybox + hgt)
    return dict(W=W, H=H, centro=dict(x=(W - cw) / 2, y=ycentro, w=cw, h=ch, righe=cr), heads=heads, yhead=yhead, hmax=hmax,
                boxes=boxes, bottom=bottom, ybox=ybox)

def build(M, L):
    rami = M['rami']
    h = ['<!doctype html><html><head><meta charset="utf-8"><style>']
    F = '/root/.fonts/'
    h.append("@font-face{font-family:Fig;src:url(file://%sFigtree-Regular.ttf)}@font-face{font-family:FigB;src:url(file://%sFigtree-Bold.ttf)}@font-face{font-family:FigS;src:url(file://%sFigtree-SemiBold.ttf)}@font-face{font-family:Bri;src:url(file://%sBricolageGrotesque-ExtraBold.ttf)}" % (F, F, F, F))
    h.append("""html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530}
.k{position:absolute;left:44px;top:30px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
.leg{position:absolute;right:44px;top:22px;display:flex;flex-direction:column;gap:4px;font:600 22px/1.15 FigS;align-items:flex-start}
.leg span{display:flex;align-items:center;gap:10px}.leg i{display:inline-block;width:30px;height:20px;border-radius:5px;border:3px solid}
.n{position:absolute;box-sizing:border-box;border-radius:18px;opacity:0;color:#0B1530}
.n.on{box-shadow:0 0 0 9px #FFE600}
.h{display:flex;align-items:center;justify-content:center;text-align:center;font:400 %dpx/1.2 Bri;padding:6px 22px}
.c{display:flex;align-items:center;justify-content:center;text-align:center;font:400 %dpx/1.15 Bri;padding:10px 30px}
.t{padding:%dpx %dpx;font:400 %dpx/%s Fig}
.t div{position:relative}.t .g,.t .gx{font-family:FigB;font-weight:700}
.t .p{}
.t .b::before{content:"\\2022";position:absolute;left:-26px}.t .bb::before{content:"\\25E6";position:absolute;left:-26px}
svg{position:absolute;left:0;top:0}svg path{fill:none;stroke:#0B1530;stroke-width:5;stroke-linejoin:round;opacity:0}
""" % (FT, FC, PADY, PADX, FS, LH))
    h.append('</style></head><body>')
    h.append('<div class="k">%s</div>' % html.escape(M.get('etichetta', 'MAPPA')))
    h.append('<div class="leg">' + ''.join('<span><i style="background:%s;border-color:%s"></i>%s</span>' % (COL[k][0], COL[k][1], t) for k, t in LEG) + '</div>')
    cen = L['centro']; pas = []
    # linee
    paths = []
    ccx = cen['x'] + cen['w'] / 2; cyb = cen['y'] + cen['h']
    ybus = L['yhead'] - 26
    for hd in L['heads']:
        top = L['yhead']
        paths.append(('L_H%d' % hd['i'], 'M%.1f %.1f V%.1f H%.1f V%.1f' % (ccx, cyb, ybus, hd['cx'], top)))
    for b in L['boxes']:
        hd = L['heads'][b['c'][0]]
        yb = L['yhead'] + hd['h'] if False else L['yhead'] + L['hmax']
        bx = b['x'] + b['w'] / 2
        ymid = (yb + b['y']) / 2 + 4
        # dal fondo dell'intestazione al riquadro: se la colonna e' sola, retta; altrimenti sbarra
        hy = L['yhead'] + hd['h']
        n = len([q for q in L['boxes'] if q['c'][0] == b['c'][0]])
        if n == 1: p = 'M%.1f %.1f V%.1f' % (bx, hy, b['y'])
        else: p = 'M%.1f %.1f V%.1f H%.1f V%.1f' % (hd['cx'], hy, ymid, bx, b['y'])
        paths.append(('L_B%d_%d' % b['c'], p))
    h.append('<svg width="1920" height="1080">' + ''.join('<path id="%s" d="%s"/>' % (i, d) for i, d in paths) + '</svg>')
    col_c = M['centro'].get('colore', 'pes')
    h.append('<div class="n c" id="C" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;border:6px solid %s">%s</div>' % (
        cen['x'], cen['y'], cen['w'], cen['h'], COL[col_c][0], COL[col_c][1], '<br>'.join(html.escape(r) for r in cen['righe'])))
    for hd in L['heads']:
        r = rami[hd['i']]; col = r.get('colore', 'pag')
        h.append('<div class="n h" id="H%d" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;border:5px solid %s">%s</div>' % (
            hd['i'], hd['cx'] - hd['w'] / 2, L['yhead'], hd['w'], hd['h'], COL[col][0], COL[col][1], '<br>'.join(html.escape(x) for x in hd['righe'])))
    for b in L['boxes']:
        box = rami[b['c'][0]]['box'][b['c'][1]]; col = box.get('colore', 'men')
        inner = ''.join('<div class="%s" style="margin-left:%dpx">%s</div>' % (t, INDENT[t], html.escape(r)) if first else
                        '<div class="%s" style="margin-left:%dpx">%s</div>' % (t, INDENT[t], html.escape(r))
                        for t, r, first in b['righe'])
        # i puntini solo sulla prima riga di ogni voce
        inner = ''
        for t, r, first in b['righe']:
            cls = t if first else (t + 'x')
            inner += '<div class="%s" style="margin-left:%dpx">%s</div>' % (cls, INDENT[t], html.escape(r))
        h.append('<div class="n t" id="B%d_%d" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;border:5px solid %s">%s</div>' % (
            b['c'][0], b['c'][1], b['x'], b['y'], b['w'], b['h'], COL[col][0], COL[col][1], inner))
    h.append('''<script>
function stato(vis,att,pr,nuovi){
  document.querySelectorAll('.n,svg path').forEach(e=>{e.style.opacity=0;e.classList.remove('on')});
  vis.forEach(id=>{const e=document.getElementById(id);if(e)e.style.opacity=(pr!=null&&nuovi&&nuovi.indexOf(id)>=0)?pr:1});
  if(att){const e=document.getElementById(att);if(e)e.classList.add('on')}
}
</script></body></html>''')
    return '\n'.join(h)

def passi(M):
    """ordine di costruzione: centro, poi per ogni ramo: intestazione (con la sua freccia), poi i suoi riquadri (con la loro freccia)"""
    s = [dict(id='C', linee=[], testo=M['centro']['testo'])]
    for i, r in enumerate(M['rami']):
        s.append(dict(id='H%d' % i, linee=['L_H%d' % i], testo=r['testo']))
        for j, b in enumerate(r['box']):
            s.append(dict(id='B%d_%d' % (i, j), linee=['L_B%d_%d' % (i, j)], testo=' '.join((g.get('t') or '') + ' ' + ' '.join(x if isinstance(x, str) else ' '.join(x) for x in g.get('v', [])) for g in b['gruppi'])))
    return s

if __name__ == '__main__':
    M = json.load(open(sys.argv[1])); L = layout(M)
    open(sys.argv[2], 'w').write(build(M, L))
    P = passi(M)
    json.dump(dict(passi=P, bottom=L['bottom']), open(os.path.splitext(sys.argv[2])[0] + '.layout.json', 'w'), ensure_ascii=False, indent=1)
    print(M.get('id'), 'fondo', L['bottom'], 'OK' if L['bottom'] <= 1045 else 'TROPPO ALTO')
