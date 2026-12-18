# -*- coding: utf-8 -*-
# Mappe del prof ridisegnate nitide (stessa struttura, stesse frecce, stesse parole), colori BES con legenda,
# costruite riquadro per riquadro con la voce; il riquadro è acceso in giallo finché la voce parla.
from PIL import Image, ImageDraw
import grafica as g
from grafica import W, H, BN, GIALLO, BIANCO, font, wrap

PAST = {  # (riempimento, bordo)
 'pesca': ((255, 223, 204), (232, 120, 64)), 'celeste': ((214, 236, 252), (45, 140, 214)),
 'paglia': ((255, 245, 196), (200, 160, 20)), 'menta': ((212, 242, 224), (40, 160, 100)), 'lilla': ((232, 222, 250), (140, 100, 210))}
LEG = {'pesca': 'concetto centrale', 'celeste': 'date e sequenze', 'paglia': 'parole chiave', 'menta': 'esempi e opere', 'lilla': 'conseguenze'}
FS = 36  # corpo del testo nelle mappe (minimo 34)

def N(i, kind, text, cx, y, w): return dict(id=i, kind=kind, text=text, cx=cx, y=y, w=w)

MAPPE = {}
# ------------------------------------------------------------------ M1 (mappa del prof: «Che cos'è il pensiero...»)
MAPPE['M1'] = dict(
 titolo="Che cos'è il pensiero e quali sono i suoi elementi di base?",
 nodi=[N('p', 'pesca', 'IL PENSIERO', 960, 250, 440), N('a', 'paglia', "l'attività cognitiva più importante", 960, 370, 800),
       N('c', 'paglia', 'concetti', 470, 515, 560), N('r', 'paglia', 'ragionamenti', 1450, 515, 560),
       N('c2', 'menta', 'rappresentazioni mentali riferite a una classe di oggetti', 470, 645, 700),
       N('r2', 'menta', 'operazioni mentali che partono da determinate premesse per arrivare a una conclusione', 1450, 645, 780),
       N('c3', 'menta', '• estensione (ampiezza)\n• intensione (precisione)', 470, 875, 700),
       N('r3', 'menta', '• induttivi (dal particolare al generale)\n• deduttivi (dal generale al particolare)', 1450, 875, 780)],
 archi=[('p', 'a', None), ('a', 'c', 'bus'), ('a', 'r', 'bus'), ('c', 'c2', None), ('r', 'r2', None), ('c2', 'c3', None), ('r2', 'r3', None)],
 etich=[('è', 960, 'p', 'a'), ('e si basa sui', 960, 'a', 'bus:c'), ('ossia', 470, 'c', 'c2'), ('ossia', 1450, 'r', 'r2'), ('dotate di', 470, 'c2', 'c3'), ('e che possono essere', 1450, 'r2', 'r3')],
 passi=[  # (indice frase, frammento d'inizio, [nodi], [archi], [etichette])
  (1, '', ['p'], [], []), (2, '', ['a'], [0], [0]), (3, '', ['c', 'r'], [1, 2], [1]),
  (4, '', ['c2'], [3], [2]), (5, '', ['c3'], [5], [4]), (6, '', ['r2'], [4], [3]), (7, '', ['r3'], [6], [5])])
# ------------------------------------------------------------------ M2 (problem solving)
MAPPE['M2'] = dict(
 titolo="In che modo risolviamo i problemi?",
 nodi=[N('p', 'pesca', 'IL PROBLEM SOLVING', 960, 230, 640), N('a', 'paglia', 'la ricerca della strategia migliore per risolvere un problema', 960, 410, 1100),
       N('w', 'menta', '• pensiero produttivo\n• pensiero riproduttivo', 340, 800, 560), N('gu', 'menta', '• pensiero divergente\n• pensiero convergente', 960, 800, 560),
       N('cr', 'menta', 'pensiero critico', 1580, 800, 560)],
 archi=[('p', 'a', None), ('a', 'w', 'bus'), ('a', 'gu', 'bus'), ('a', 'cr', 'bus')],
 etich=[('cioè', 960, 'p', 'a'), ('secondo Wertheimer\ncomporta', 340, 'bus', 'w'), ('secondo Guilford\ncomporta', 960, 'bus', 'gu'), ('può essere\nfavorito dal', 1580, 'bus', 'cr')],
 passi=[(1, '', ['p'], [], []), (2, '', ['a'], [0], [0]), (3, '', ['w'], [1], [1]), (4, '', ['gu'], [2], [2]), (5, '', ['cr'], [3], [3])])
# ------------------------------------------------------------------ M3 (test di intelligenza) — titolo scritto da noi con le parole del prof
MAPPE['M3'] = dict(
 titolo="Come si misura l'intelligenza?", titolo_nostro=True,
 nodi=[N('b', 'pesca', 'BINET', 330, 230, 400), N('t', 'pesca', 'TERMAN', 960, 230, 400), N('w', 'pesca', 'WECHSLER', 1590, 230, 400),
       N('b2', 'paglia', "il confronto tra l'età cronologica e l'età mentale del bambino", 330, 440, 560),
       N('t2', 'paglia', 'la valutazione del quoziente intellettivo (Q.I.) degli adulti', 960, 440, 560),
       N('w2', 'paglia', 'la somministrazione agli adulti di prove su 4 abilità', 1590, 440, 560),
       N('b3', 'menta', "primo test d'intelligenza", 330, 720, 560), N('t3', 'menta', 'scala Stanford-Binet', 960, 720, 560), N('w3', 'menta', 'scala Wechsler-Bellevue', 1590, 720, 560)],
 archi=[('b', 'b2', None), ('t', 't2', None), ('w', 'w2', None), ('b2', 'b3', None), ('t2', 't3', None), ('w2', 'w3', None)],
 etich=[('propone', 330, 'b', 'b2'), ('propone', 960, 't', 't2'), ('propone', 1590, 'w', 'w2')],
 passi=[(1, '', ['b'], [], []), (1, 'il confronto', ['b2'], [0], [0]), (1, 'è il primo', ['b3'], [3], []),
        (2, '', ['t'], [], []), (2, 'la valutazione', ['t2'], [1], [1]), (2, 'è la scala', ['t3'], [4], []),
        (3, '', ['w'], [], []), (3, 'la somministrazione', ['w2'], [2], [2]), (3, 'è la scala', ['w3'], [5], [])])
# ------------------------------------------------------------------ M4 (teorie sull'intelligenza) — titolo scritto da noi
MAPPE['M4'] = dict(
 titolo="Quali sono le teorie sull'intelligenza?", titolo_nostro=True,
 nodi=[N('th', 'pesca', 'THURSTONE', 200, 230, 360), N('ga', 'pesca', 'GARDNER', 585, 230, 360), N('st', 'pesca', 'STERNBERG', 970, 230, 360), N('go', 'pesca', 'GOLEMAN', 1500, 230, 360),
       N('th2', 'paglia', "l'intelligenza multifattoriale", 200, 410, 360), N('ga2', 'paglia', 'le intelligenze multiple', 585, 410, 360), N('st2', 'paglia', "l'intelligenza tripolare", 970, 410, 360),
       N('go2', 'paglia', "l'intelligenza emotiva", 1335, 410, 320), N('go3', 'paglia', "l'intelligenza sociale", 1680, 410, 300),
       N('th3', 'menta', "l'intelligenza è determinata da 7 fattori corrispondenti a 7 abilità", 200, 640, 360),
       N('ga3', 'menta', 'ogni essere umano ha 9 tipologie di intelligenza', 585, 640, 360),
       N('st3', 'menta', 'esistono 3 tipi di intelligenza', 970, 640, 360),
       N('go4', 'menta', "l'equilibrio tra razionalità e sensibilità", 1335, 640, 320), N('go5', 'menta', 'la capacità di costruire buone relazioni', 1680, 640, 300)],
 archi=[('th', 'th2', None), ('ga', 'ga2', None), ('st', 'st2', None), ('go', 'go2', 'bus'), ('go', 'go3', 'bus'),
        ('th2', 'th3', None), ('ga2', 'ga3', None), ('st2', 'st3', None), ('go2', 'go4', None), ('go3', 'go5', None)],
 etich=[('teorizza', 200, 'th', 'th2'), ('teorizza', 585, 'ga', 'ga2'), ('teorizza', 970, 'st', 'st2'), ('teorizza', 1500, 'go', 'bus:go2'),
        ('in base a cui', 200, 'th2', 'th3'), ('in base a cui', 585, 'ga2', 'ga3'), ('in base a cui', 970, 'st2', 'st3'), ('che si basa su', 1335, 'go2', 'go4'), ('che è', 1680, 'go3', 'go5')],
 passi=[(1, '', ['th'], [], []), (1, 'l\'intelligenza è determinata', ['th2'], [0], [0]), (1, 'l\'intelligenza è determinata', ['th3'], [5], [4]),
        (2, '', ['ga'], [], []), (2, 'ogni essere', ['ga2', 'ga3'], [1, 6], [1, 5]),
        (3, '', ['st'], [], []), (3, 'esistono', ['st2', 'st3'], [2, 7], [2, 6]),
        (4, '', ['go'], [], []), (4, 'che si basa', ['go2', 'go4'], [3, 8], [3, 7]), (5, 'e l\'intelligenza sociale', ['go3', 'go5'], [4, 9], [8])])
# ------------------------------------------------------------------ M5 (mappa finale: caratteristiche del pensiero umano)
MAPPE['M5'] = dict(
 titolo="Quali sono le caratteristiche del pensiero umano?", titolo_nostro=True,
 nodi=[N('p', 'pesca', 'IL PENSIERO', 960, 250, 440),
       N('c', 'paglia', 'concetti', 250, 470, 380), N('r', 'paglia', 'ragionamenti', 690, 470, 380), N('s', 'paglia', 'la risoluzione di problemi', 1160, 470, 400),
       N('l', 'paglia', '• produttivo\n  o riproduttivo\n• convergente o\n  divergente/creativo\n• critico', 1640, 470, 520),
       N('c2', 'menta', 'rappresentazioni mentali basate su categorie', 250, 720, 380), N('r2', 'menta', 'induttivi o deduttivi', 690, 720, 380), N('s2', 'menta', 'sviluppo del problem solving', 1160, 720, 400)],
 archi=[('p', 'c', 'bus'), ('p', 'r', 'bus'), ('p', 's', 'bus'), ('p', 'l', 'bus'), ('c', 'c2', None), ('r', 'r2', None), ('s', 's2', None)],
 etich=[('è costituito da', 470, 'bus', 'c'), ('favorisce', 1160, 'bus', 's'), ('può essere', 1640, 'bus', 'l'), ('che sono', 250, 'c', 'c2'), ('che possono essere', 690, 'r', 'r2'), ('anche grazie allo', 1160, 's', 's2')],
 passi=[(1, '', ['p'], [], []), (2, '', ['c', 'r'], [0, 1], [0]), (2, 'che sono', ['c2'], [4], [3]), (3, 'e da ragionamenti', ['r2'], [5], [4]),
        (4, '', ['s', 's2'], [2, 6], [1, 5]), (5, '', ['l'], [3], [2])])

def _box(d, n, fs=FS):
    f = font('figb', fs)
    lines = []
    for par in n['text'].split('\n'):
        ind = par.startswith('  ')
        lines += [('  ' if ind else '') + l for l in wrap(d, par.strip() if not ind else par.strip(), f, n['w'] - 50)]
    h = len(lines) * int(fs * 1.28) + 36
    n['lines'] = lines; n['h'] = h; n['x0'] = n['cx'] - n['w'] // 2; n['x1'] = n['cx'] + n['w'] // 2; n['y1'] = n['y'] + h

def prepara(m):
    d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    m['idx'] = {n['id']: n for n in m['nodi']}
    for n in m['nodi']: _box(d, n)

def _arrow(d, pts, col=BN, w=4):
    for a, b in zip(pts[:-1], pts[1:]): d.line((a, b), fill=col, width=w)
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    d.polygon([(x1, y1), (x1 - 11, y1 - 20), (x1 + 11, y1 - 20)], fill=col)

def _etich_pos(m, e):
    t, x, a, b = e
    A = m['idx'].get(a); B = m['idx'].get(b.replace('bus:', '')) if b != 'bus2' else None
    if a == 'bus':
        ya = m['bus'] if 'bus' in m else None
        return x, (m['busy'] + B['y']) // 2 if B else m['busy'] + 40
    if b.startswith('bus:') or b == 'bus':
        # etichetta sul tronco, sotto il genitore
        return x, A['y1'] + 38
    return x, (A['y1'] + B['y']) // 2

def disegna(m, vis_n, vis_e, vis_l, lit, titolo_font=56, legenda=True):
    im = Image.new('RGBA', (W, H), BIANCO + (255,)); d = ImageDraw.Draw(im)
    im.alpha_composite(g.logo('blu', 56), (80, 40))
    ft = font('bri', 50); y = 118
    for r in wrap(d, m['titolo'], ft, 1380): d.text((80, y), r, font=ft, fill=(32, 96, 175)); y += 58
    # legenda in alto a destra (solo i colori usati)
    usati = [k for k in ['pesca', 'celeste', 'paglia', 'menta', 'lilla'] if any(n['kind'] == k for n in m['nodi'])]
    fl = font('figb', 34); ly = 30
    for k in usati:
        d.rounded_rectangle((1510, ly + 4, 1550, ly + 40), 8, fill=PAST[k][0], outline=PAST[k][1], width=4)
        d.text((1566, ly), LEG[k], font=fl, fill=BN); ly += 46
    idx = m['idx']
    # archi
    for i, (a, b, kind) in enumerate(m['archi']):
        if i not in vis_e: continue
        A, B = idx[a], idx[b]; x0 = A['cx']; y0 = A['y1']; x1 = B['cx']; y1 = B['y']
        if kind == 'bus':
            yb = m['busy'] if 'busy' in m else (y0 + y1) // 2
            pts = [(x0, y0), (x0, yb), (x1, yb), (x1, y1 - 2)] if x0 != x1 else [(x0, y0), (x1, y1 - 2)]
        else:
            pts = [(x0, y0), (x1, y1 - 2)]
        _arrow(d, pts)
    # etichette
    fe = font('fig', FS)
    for i, e in enumerate(m['etich']):
        if i not in vis_l: continue
        t, x, a, b = e
        if a == 'bus' or b.startswith('bus'):
            A = idx.get(a); B = idx.get(b.replace('bus:', ''))
            ybus = m['busy']
            if a == 'bus': yy = (ybus + B['y']) // 2 + 0; xx = x
            else: yy = A['y1'] + 40; xx = x
        else:
            A, B = idx[a], idx[b]; yy = (A['y1'] + B['y']) // 2; xx = x
        ls = t.split('\n'); hh = len(ls) * 42
        tw = max(d.textlength(l, font=fe) for l in ls)
        d.rectangle((xx - tw / 2 - 8, yy - hh / 2, xx + tw / 2 + 8, yy + hh / 2), fill=BIANCO)
        for k, l in enumerate(ls): d.text((xx - d.textlength(l, font=fe) / 2, yy - hh / 2 + 42 * k), l, font=fe, fill=BN)
    # riquadri
    for n in m['nodi']:
        if n['id'] not in vis_n: continue
        fill, bor = PAST[n['kind']]; on = n['id'] in lit
        d.rounded_rectangle((n['x0'], n['y'], n['x1'], n['y1']), 16, fill=GIALLO if on else fill, outline=BN if on else bor, width=7 if on else 5)
        fb = font('figb', FS); ty = n['y'] + 18
        for l in n['lines']:
            if l.startswith('• '): pass
            if '\n' in n['text'] or l.startswith('•') or l.startswith('  '):
                d.text((n['x0'] + 26, ty), l, font=fb, fill=BN)
            else:
                d.text((n['cx'] - d.textlength(l, font=fb) / 2, ty), l, font=fb, fill=BN)
            ty += int(FS * 1.28)
    return im.convert('RGB')

def configura(nome):
    m = MAPPE[nome]; prepara(m)
    # bus: a metà tra il genitore e i figli del bus
    bus = [(a, b) for a, b, k in m['archi'] if k == 'bus']
    if bus:
        A = m['idx'][bus[0][0]]; B = m['idx'][bus[0][1]]
        m['busy'] = (A['y1'] + min(m['idx'][b]['y'] for a, b in bus)) // 2
    return m
