# -*- coding: utf-8 -*-
# Grafica Telesio (modello Spagnolo / Mazzotti): ogni funzione restituisce l'HTML di un fotogramma 1920x1080.
import html as H, os, subprocess, json, hashlib
QUI = os.path.dirname(os.path.abspath(__file__))
LOGO = 'file://' + QUI + '/logo.svg'
MATERIA = 'SCIENZE UMANE'
NOME = 'Giorgio Mazzotti'
RUOLO = 'PROF. DI SCIENZE UMANE'
e = H.escape

CSS = '''
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1920px;height:1080px;overflow:hidden;background:#fff;font-family:'Figtree',sans-serif;color:#0B1530}
.pg{position:absolute;inset:0;background:#fff}
.logo{position:absolute;left:80px;top:48px;height:56px}
.rule{position:absolute;left:80px;right:80px;top:124px;height:1px;background:#E3E8F0}
.lab{position:absolute;left:80px;top:146px;font-weight:700;font-size:25px;letter-spacing:3.5px;color:#2060AF;text-transform:uppercase}
.tit{position:absolute;left:80px;top:186px;width:1305px;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:60px;line-height:1.06;color:#0B1530}
.bar{position:absolute;left:80px;width:84px;height:7px;border-radius:4px;background:#2060AF}
.foot{position:absolute;left:80px;right:80px;top:980px;height:1px;background:#E3E8F0}
.fl{position:absolute;left:80px;top:1000px;font-weight:700;font-size:23px;letter-spacing:4px;color:#2060AF}
.fr{position:absolute;right:80px;top:1000px;font-weight:700;font-size:23px;letter-spacing:3px;color:#2060AF}
.cards{position:absolute;left:80px;width:1305px;display:flex;flex-direction:column;gap:22px}
.card{border-radius:20px;padding:22px 34px;font-size:40px;line-height:1.27;background:#fff;border:2px solid #E3E8F0;color:#4A5468;position:relative;box-shadow:0 8px 24px rgba(40,60,100,.07)}
.card b{font-weight:800;color:#2D3750}
.card.on{border:5px solid #FFE600;padding:20px 32px 20px 74px;color:#0B1530;box-shadow:0 12px 34px rgba(40,60,100,.16)}
.card.on b{color:#0B1530}
.card.on:before{content:'';position:absolute;left:30px;top:34px;width:20px;height:20px;border-radius:50%;background:#FFE600;border:3px solid #0B1530}
.cam{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:18px;background:#C9D2E3;box-shadow:0 18px 40px rgba(60,70,90,.28)}
.tag{position:absolute;left:1428px;top:472px;width:416px;height:104px;background:#FFE600;border-radius:8px;transform:rotate(-2deg);box-shadow:0 10px 24px rgba(60,70,90,.22);padding:18px 24px}
.tag .n{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:34px;line-height:1.1;color:#0B1530}
.tag .r{font-weight:700;font-size:20px;letter-spacing:1.5px;color:#0B1530;margin-top:6px}
.pk{position:absolute;left:1428px;top:640px;width:412px}
.pk .h{font-weight:700;font-size:21px;letter-spacing:3px;color:#2060AF;margin-bottom:12px}
.pk span{display:inline-block;margin:0 10px 10px 0;padding:6px 16px;border-radius:999px;background:#EEF3FB;border:2px solid #C9D8EF;font-weight:700;font-size:26px;color:#0B1530}
/* schede blu */
.blu{position:absolute;inset:0;background:radial-gradient(1200px 700px at 78% 18%,#1B3F94 0%,#0B1530 62%),#0B1530;color:#fff}
.blu .logo{filter:brightness(0) invert(1)}
.blu .k{position:absolute;left:120px;top:330px;font-weight:700;font-size:30px;letter-spacing:5px;color:#FFE600;text-transform:uppercase}
.blu .t{position:absolute;left:120px;top:395px;width:1500px;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:88px;line-height:1.05;color:#fff}
.blu .s{position:absolute;left:120px;top:700px;font-weight:600;font-size:38px;color:#C9D8EF}
.blu .fl,.blu .fr{color:#9FB8E6}
.blu .foot{background:#2a427f}
'''

def page(body, extra_css=''):
    return '<!DOCTYPE html><html><head><meta charset="utf-8"><style>%s%s</style></head><body>%s</body></html>' % (CSS, extra_css, body)

def chrome(label, titolo, pagina, cam=True, pk=None, titolo_top=None):
    s = '<div class="pg"><img class="logo" src="%s"><div class="rule"></div>' % LOGO
    if label: s += '<div class="lab">%s</div>' % e(label)
    if titolo: s += '<div class="tit">%s</div>' % e(titolo)
    s += '<div class="foot"></div><div class="fl">%s</div>' % MATERIA
    if pagina: s += '<div class="fr">Pagina %s</div>' % pagina
    if cam:
        s += '<div class="cam"></div><div class="tag"><div class="n">%s</div><div class="r">%s</div></div>' % (NOME, RUOLO)
        if pk: s += '<div class="pk"><div class="h">PAROLE CHIAVE</div>%s</div>' % ''.join('<span>%s</span>' % e(x) for x in pk[:5])
    return s

def titolo_righe(t):
    return 1 if len(t) <= 40 else 2

def slide(label, titolo, cards, lit, pagina, pk=None, cam=True):
    """cards: [(lead, testo)]; lit: indice acceso o None"""
    righe = titolo_righe(titolo)
    top = 186 + (64 * righe) + 30
    s = chrome(label, titolo, pagina, cam, pk)
    s += '<div class="bar" style="top:%dpx"></div>' % (top - 14)
    s += '<div class="cards" data-fit="965" data-id="cards" style="top:%dpx;max-height:%dpx">' % (top + 20, 965 - top - 20)
    for i, (lead, t) in enumerate(cards):
        cl = 'card on' if i == lit else 'card'
        s += '<div class="%s">%s%s</div>' % (cl, ('<b>%s</b> ' % e(lead)) if lead else '', e(t))
    s += '</div></div>'
    return page(s)

def blu(kicker, titolo, sub=None, pagina=None, size=None):
    st = ''
    if size: st = '.blu .t{font-size:%dpx}' % size
    s = '<div class="blu"><img class="logo" src="%s"><div class="k">%s</div><div class="t">%s</div>' % (LOGO, e(kicker), e(titolo))
    if sub: s += '<div class="s">%s</div>' % e(sub)
    s += '<div class="foot"></div><div class="fl">%s</div>' % MATERIA
    if pagina: s += '<div class="fr">Pagina %s</div>' % pagina
    s += '</div>'
    return page(s, st)

def copertina(titolo, argomenti, cam=False, pagina=1, mappe=False):
    s = '<div class="pg"><img class="logo" src="%s"><div class="rule"></div>' % LOGO
    s += '<div class="lab">%s</div>' % ('MAPPE · SCIENZE UMANE' if mappe else 'SCIENZE UMANE · VIDEOLEZIONE')
    s += '<div class="tit" style="top:240px;font-size:92px;width:1250px;line-height:1.04;text-transform:uppercase">%s</div>' % e(titolo)
    s += '<div class="bar" style="top:560px;width:120px"></div>'
    if argomenti:
        s += '<div style="position:absolute;left:80px;top:610px;width:1250px;padding:26px 36px;border-radius:20px;background:#fff;box-shadow:0 10px 30px rgba(40,60,100,.12);border:2px solid #E3E8F0">'
        s += '<div style="font-weight:700;font-size:24px;letter-spacing:3.5px;color:#2060AF;margin-bottom:12px">ARGOMENTI</div>'
        for i, a in enumerate(argomenti):
            s += '<div style="font-size:34px;line-height:1.3;font-weight:600;color:#0B1530">%d · %s</div>' % (i + 1, e(a))
        s += '</div>'
    s += '<div class="foot"></div><div class="fl">%s</div>' % MATERIA
    if pagina: s += '<div class="fr">Pagina %s</div>' % pagina
    if cam: s += '<div class="cam"></div><div class="tag"><div class="n">%s</div><div class="r">%s</div></div>' % (NOME, RUOLO)
    s += '</div>'
    return page(s)

def argomenti_scheda(argomenti, pagina, lit=None):
    s = chrome('SCIENZE UMANE · GLI ARGOMENTI', 'Gli argomenti di oggi', pagina, cam=False)
    s += '<div class="bar" style="top:262px"></div><div class="cards" style="top:300px;width:1500px;gap:20px">'
    for i, a in enumerate(argomenti):
        cl = 'card on' if i == lit else 'card'
        s += '<div class="%s" style="%s">%s</div>' % (cl, 'font-size:44px;color:#0B1530' if i == lit else 'font-size:44px;color:#2D3750', '<b>%d ·</b> %s' % (i + 1, e(a)))
    s += '</div></div>'
    return page(s)

# ---------- pillola / ripasso / glossario (blu) ----------
def pillola(kicker, titolo, righe, lit, pagina=None, size=40):
    s = '<div class="blu"><img class="logo" src="%s"><div class="k" style="top:160px">%s</div>' % (LOGO, e(kicker))
    s += '<div class="t" style="top:215px;font-size:64px;width:1680px">%s</div>' % e(titolo)
    s += '<div style="position:absolute;left:120px;top:370px;width:1680px;display:flex;flex-direction:column;gap:22px" data-fit="960" data-id="pillola">'
    for i, r in enumerate(righe):
        on = (i == lit)
        col = '#FFE600' if on else ('#9FB8E6' if (lit is not None and i < lit) else '#6F85B8')
        w = '800' if on else '600'
        dot = '<span style="display:inline-block;width:22px;height:22px;border-radius:50%%;background:%s;margin-right:24px;flex:none;margin-top:12px"></span>' % col
        s += '<div style="display:flex;align-items:flex-start;font-size:%dpx;line-height:1.28;font-weight:%s;color:%s">%s<div>%s</div></div>' % (size, w, '#fff' if on else col, dot, e(r))
    s += '</div><div class="foot"></div><div class="fl">%s</div>' % MATERIA
    if pagina: s += '<div class="fr">Pagina %s</div>' % pagina
    s += '</div>'
    return page(s)

def glossario(vis, pagina=None):
    """vis [(termine, def)] della pagina; l'ultimo è acceso."""
    s = '<div class="pg"><img class="logo" src="%s"><div class="rule"></div><div class="lab">GLOSSARIO</div><div class="tit">Le parole della lezione</div><div class="bar" style="top:262px"></div>' % LOGO
    s += '<div style="position:absolute;left:80px;top:300px;width:1760px;display:flex;flex-direction:column;gap:18px" data-fit="965" data-id="glos">'
    for i, (t, d) in enumerate(vis):
        on = (i == len(vis) - 1)
        cl = 'card on' if on else 'card'
        s += '<div class="%s" style="font-size:38px;padding-top:14px;padding-bottom:14px"><b>%s</b> · %s</div>' % (cl, e(t), e(d))
    s += '</div><div class="foot"></div><div class="fl">%s</div>' % MATERIA
    if pagina: s += '<div class="fr">Pagina %s</div>' % pagina
    s += '</div>'
    return page(s)

def riepilogo(titolo, voci, lit, pagina=None):
    """voci [(argomento, sintesi)]"""
    s = '<div class="blu"><img class="logo" src="%s"><div class="k" style="top:150px">RIPASSO FINALE</div><div class="t" style="top:205px;font-size:62px">%s</div>' % (LOGO, e(titolo))
    s += '<div style="position:absolute;left:120px;top:340px;width:1680px;display:flex;flex-direction:column;gap:24px" data-fit="960" data-id="ripasso">'
    for i, (a, t) in enumerate(voci):
        on = (i == lit)
        col = '#fff' if on else '#8FA7D8'
        dot = '#FFE600' if on else '#4C639C'
        s += '<div style="display:flex;align-items:flex-start;font-size:38px;line-height:1.26;color:%s"><span style="display:inline-block;width:22px;height:22px;border-radius:50%%;background:%s;margin-right:24px;flex:none;margin-top:12px"></span><div><b style="font-weight:800;color:%s">%s</b> — %s</div></div>' % (col, dot, '#FFE600' if on else col, e(a), e(t))
    s += '</div><div class="foot"></div><div class="fl">%s</div>' % MATERIA
    if pagina: s += '<div class="fr">Pagina %s</div>' % pagina
    s += '</div>'
    return page(s)

# ---------- approfondimento animato ----------
def approf(titolo, kicker, tiles, shown, banner=None, banner_on=False, cols=None):
    """tiles [(grande, titolo, testo)]; shown = quante visibili (l'ultima accesa)"""
    n = len(tiles)
    cols = cols or (2 if n <= 4 else 3)
    s = '<div class="pg"><img class="logo" src="%s"><div class="rule"></div>' % LOGO
    s += '<div class="lab" style="color:#C98A00">APPROFONDIMENTO · %s</div><div class="tit" style="width:1760px">%s</div><div class="bar" style="top:262px;background:#FFE600"></div>' % (e(kicker), e(titolo))
    rows = (n + cols - 1) // cols
    top = 300; avail = 935 - top - (130 if banner else 0)
    gap = 26; w = (1760 - gap * (cols - 1)) // cols; h = (avail - gap * (rows - 1)) // rows
    for i, (g, t, tx) in enumerate(tiles):
        if i >= shown: continue
        r, c = divmod(i, cols); on = (i == shown - 1 and not banner_on)
        x = 80 + c * (w + gap); y = top + r * (h + gap)
        bd = '5px solid #FFE600' if on else '2px solid #D7E1F2'
        s += '<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;border:%s;border-radius:22px;padding:22px 28px;background:%s;box-shadow:0 12px 30px rgba(40,60,100,.12);overflow:hidden" data-fit="%d" data-id="t%d">' % (x, y, w, h, bd, '#fff', y + h + 1, i)
        s += '<div style="display:flex;align-items:center;gap:20px;margin-bottom:10px"><div style="font-family:Bricolage Grotesque;font-weight:800;font-size:%dpx;line-height:1;color:#2060AF;background:#EEF3FB;border-radius:16px;min-width:84px;text-align:center;padding:8px 14px">%s</div><div style="font-family:Bricolage Grotesque;font-weight:800;font-size:34px;line-height:1.05;color:#0B1530">%s</div></div>' % (60 if len(g) <= 2 else 38, e(g), e(t))
        s += '<div style="font-size:32px;line-height:1.22;color:#2D3750">%s</div></div>' % e(tx)
    if banner and shown >= n:
        bd = '5px solid #FFE600' if banner_on else '2px solid #D7E1F2'
        s += '<div style="position:absolute;left:80px;top:%dpx;width:1760px;height:112px;border:%s;border-radius:22px;background:#0B1530;color:#fff;font-size:38px;font-weight:700;display:flex;align-items:center;padding:0 36px;line-height:1.2" data-fit="1060" data-id="banner">%s</div>' % (935 - 112, bd, e(banner))
    s += '<div class="foot"></div><div class="fl">%s</div></div>' % MATERIA
    return page(s)

# ---------- mappa BES ----------
COL = {'c': ('#FFD9C2', '#E8743B'), 'd': ('#CFE6FA', '#3B8BD4'), 'k': ('#FFF3B8', '#D9B400'), 'm': ('#CDEFD9', '#3AA66B'), 'q': ('#E3D6F5', '#8A5CC8')}
LEG = [('c', 'concetto centrale'), ('d', 'date e sequenze'), ('k', 'parole chiave'), ('m', 'esempi e opere'), ('q', 'conseguenze')]

def mappa(domanda, nodi, archi, shown, lit=None, fine=False):
    """nodi: id -> dict(x,y,w,h,t,k) (x,y = centro alto), archi: [(da,a,etichetta)], shown: n nodi visibili (ordine di nodi)"""
    ids = list(nodi.keys())
    vis = set(ids[:shown])
    s = '<div class="pg"><div style="position:absolute;left:60px;top:34px;font-family:Bricolage Grotesque;font-weight:800;font-size:46px;color:#2060AF"><span style="color:#E8743B">&#9654;</span> %s</div>' % e(domanda)
    # legenda
    s += '<div style="position:absolute;right:50px;top:96px;display:flex;gap:16px;font-weight:700;font-size:22px;color:#0B1530">'
    for k, nm in LEG:
        s += '<span style="display:flex;align-items:center;gap:8px"><i style="display:inline-block;width:26px;height:20px;border-radius:5px;background:%s;border:3px solid %s"></i>%s</span>' % (COL[k][0], COL[k][1], nm)
    s += '</div>'
    svg = '<svg style="position:absolute;left:0;top:0" width="1920" height="1080"><defs><marker id="ah" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0,1 L10,5 L0,9 Z" fill="#0B1530"/></marker></defs>'
    lab = ''
    for da, a, et in archi:
        if a not in vis or da not in vis: continue
        A, B = nodi[da], nodi[a]
        x1, y1 = A['x'], A['y'] + A['h']; x2, y2 = B['x'], B['y']
        ym = y1 + (y2 - y1) * 0.5
        col = '#0B1530'
        if x1 == x2: svg += '<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="3" fill="none" marker-end="url(#ah)"/>' % (x1, y1, x2, y2 - 2, col)
        else: svg += '<path d="M%d,%d L%d,%d L%d,%d L%d,%d" stroke="%s" stroke-width="3" fill="none" marker-end="url(#ah)"/>' % (x1, y1, x1, ym, x2, ym, x2, y2 - 2, col)
        if et:
            lx = x1 if x1 == x2 else x2
            ly = (y1 + y2) / 2 if x1 == x2 else (y1 + ym) / 2
            if x1 != x2 and abs(x1 - x2) > 0 : lx = x1; ly = (y1 + ym) / 2 - 2
            lab += '<div style="position:absolute;left:%dpx;top:%dpx;transform:translate(-50%%,-50%%);background:#fff;padding:0 12px;font-size:34px;color:#0B1530;font-weight:500;white-space:nowrap">%s</div>' % (lx, ly, e(et))
    svg += '</svg>'
    s += svg + lab
    for i, (nid, nd) in enumerate(nodi.items()):
        if nid not in vis: continue
        fill, bd = COL[nd['k']]
        on = (nid == lit)
        st = 'left:%dpx;top:%dpx;width:%dpx;min-height:%dpx;' % (nd['x'] - nd['w'] // 2, nd['y'], nd['w'], nd['h'])
        if on: st += 'background:#FFE600;border:6px solid #0B1530;'
        else: st += 'background:%s;border:5px solid %s;' % (fill, bd)
        s += '<div style="position:absolute;%sborder-radius:20px;display:flex;align-items:center;justify-content:center;text-align:center;padding:8px 16px;font-size:34px;line-height:1.2;font-weight:%s;color:#0B1530;%s" data-fit="1075" data-id="%s">%s</div>' % (st, '800' if nd['k'] == 'c' else '600', 'letter-spacing:1px;' if nd['k'] == 'c' else '', nid, e(nd['t']))
    s += '</div>'
    return page(s)

# ---------- compiti ----------
def compiti(items, lit, pagina=None):
    s = '<div class="pg"><img class="logo" src="%s"><div class="rule"></div><div class="lab">COMPITI</div><div class="tit">I compiti della lezione</div><div class="bar" style="top:262px"></div>' % LOGO
    s += '<div class="cards" data-fit="965" data-id="comp" style="top:300px;width:1760px;gap:18px">'
    for i, t in enumerate(items):
        cl = 'card on' if i == lit else 'card'
        s += '<div class="%s" style="font-size:31px;line-height:1.24;padding-top:14px;padding-bottom:14px"><b>%d)</b> %s</div>' % (cl, i + 1, e(t))
    s += '</div><div class="foot"></div><div class="fl">%s</div>' % MATERIA
    if pagina: s += '<div class="fr">Pagina %s</div>' % pagina
    s += '</div>'
    return page(s)

# ---------- renderer ----------
def render_all(jobs):
    """jobs: [(html, pngpath)] -> renderizza quelli mancanti; ritorna elenco overflow"""
    todo = []
    for h, p in jobs:
        if os.path.exists(os.path.abspath(p)): continue
        p = os.path.abspath(p); hp = p[:-4] + '.html'
        open(hp, 'w').write(h)
        todo.append({'html': hp, 'png': p})
    if not todo: return []
    lj = os.path.join(QUI, '_lista.json'); json.dump(todo, open(lj, 'w'))
    r = subprocess.run(['node', os.path.join(QUI, 'render.js'), lj], capture_output=True, text=True, cwd=QUI)
    if r.returncode: raise SystemExit(r.stderr[-800:])
    return json.loads(r.stdout.strip().splitlines()[-1])

def key(*a):
    return hashlib.md5(json.dumps(a, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:10]
