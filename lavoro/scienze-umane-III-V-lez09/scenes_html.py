import sys; sys.path.insert(0, '/home/user/work/b')
from lib import *
from slides import *
import html as _h
def esc(s): return _h.escape(s, quote=False)

# ---------- schede blu scuro (trasparenti sopra lo sfondo animato) ----------
DCSS = '''
html,body{background:transparent}
.lg{position:absolute;left:80px;top:48px;height:56px;width:178px}.lg svg{height:56px;width:auto}
.kk{position:absolute;left:0;right:0;text-align:center;color:#FFE600;font:800 30px Fig;letter-spacing:.3em}
.tt{position:absolute;left:160px;right:160px;text-align:center;color:#fff;font:800 92px/1.05 Bri}
.sub{position:absolute;left:160px;right:160px;text-align:center;color:#C9D7EE;font:600 38px/1.3 Fig}
.ft{position:absolute;left:80px;top:1000px;font:700 24px Fig;letter-spacing:.12em;color:#9FB6DD}
.bar{position:absolute;left:880px;width:160px;height:8px;border-radius:4px;background:#FFE600}
.ln{position:relative;margin:0 200px;border-radius:20px;background:rgba(255,255,255,.07);border:3px solid rgba(255,255,255,.18);color:#fff;font:600 46px/1.25 Fig;padding:16px 36px 16px 86px}
.ln.on{background:rgba(255,255,255,.14);border:6px solid #FFE600;padding:13px 33px 13px 83px}
.ln .d{position:absolute;left:36px;top:50%;margin-top:-13px;width:26px;height:26px;border-radius:50%;background:#FFE600;opacity:.0}
.ln.on .d{opacity:1}.ln.dim{opacity:.6}
.ln.off{opacity:0}
'''
def dark_wrap(inner, foot=True):
    return f'<div class=lg>{LOGOB}</div>{inner}' + (f'<div class=ft>{MAT}</div>' if foot else '')


def card_titolo(r, path, n, titolo):
    r.shot(dark_wrap(f'<div class=kk style="top:330px">ARGOMENTO {n}</div><div class=tt style="top:390px">{esc(titolo)}</div><div class=bar style="top:640px"></div>'), DCSS, path, True)

def card_quiz(r, path, titolo, sub='5 domande · per continuare serve almeno l\'80%'):
    r.shot(dark_wrap(f'<div class=kk style="top:330px">QUIZ</div><div class=tt style="top:390px;font-size:84px">{esc(titolo)}</div><div class=bar style="top:620px"></div><div class=sub style="top:660px">{esc(sub)}</div>'), DCSS, path, True)

def card_lines(r, path, kicker, title, lines, on=None, shown=None, top=255, fs=40):
    shown = len(lines) if shown is None else shown
    items = ''
    for i, l in enumerate(lines):
        cls = 'ln' + (' on' if on == i else (' dim' if on is not None and i != on else '')) + (' off' if i >= shown else '')
        items += f'<div class="{cls}" style="font-size:{fs}px"><span class=d></span>{esc(l)}</div>'
    body = f'<div class=kk style="top:96px">{esc(kicker)}</div><div class=tt style="top:140px;font-size:58px">{esc(title)}</div><div style="position:absolute;left:0;right:0;top:{top}px;display:flex;flex-direction:column;gap:14px">{items}</div>'
    r.shot(dark_wrap(body), DCSS, path, True)

def card_text(r, path, kicker, title, sub=None, top=380):
    s = f'<div class=sub style="top:{top+250}px">{esc(sub)}</div>' if sub else ''
    r.shot(dark_wrap(f'<div class=kk style="top:{top-60}px">{esc(kicker)}</div><div class=tt style="top:{top}px">{esc(title)}</div><div class=bar style="top:{top+210}px"></div>{s}'), DCSS, path, True)

# ---------- copertina e argomenti (bianche, come il modello) ----------
CCSS = '''
.lg{position:absolute;left:80px;top:48px;height:56px;width:178px}.lg svg{height:56px;width:auto}
.hr{position:absolute;left:80px;right:80px;top:124px;height:1px;background:#DDE3EC}
.kk{position:absolute;left:80px;top:170px;font:700 26px Fig;letter-spacing:.16em;color:#2060AF}
.tt{position:absolute;left:80px;top:226px;width:1290px;font:800 84px/1.04 Bri;color:#0B1530}
.ul{position:absolute;left:80px;width:110px;height:8px;border-radius:4px;background:#2060AF}
.box{position:absolute;left:80px;top:560px;width:1240px;background:#F7FAFE;border:3px solid #DCE6F3;border-radius:22px;padding:26px 40px;box-shadow:0 14px 34px rgba(60,75,100,.13)}
.box .h{font:700 22px Fig;letter-spacing:.16em;color:#2060AF;margin-bottom:12px}
.box ol{margin:0;padding-left:44px;font:500 38px/1.32 Fig}.box li{margin:6px 0}.box li.o{opacity:.0}.box li.hl{font-weight:800}
#prof{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:14px;box-shadow:0 18px 40px rgba(60,75,100,.32);background:#e8ecf2}
#tag{position:absolute;left:1428px;top:470px;width:412px;background:#FFE600;border-radius:6px;padding:14px 22px 14px;transform:rotate(-1.6deg);box-shadow:0 10px 22px rgba(60,75,100,.22)}
#tag .n{font:800 32px/1.1 Bri;color:#0B1530}#tag .m{font:700 17px Fig;letter-spacing:.06em;margin-top:6px;color:#0B1530}
.fl{position:absolute;left:80px;right:80px;top:981px;height:1px;background:#DDE3EC}
.fm{position:absolute;left:80px;top:1000px;font:700 24px Fig;letter-spacing:.12em;color:#2060AF}
.fp{position:absolute;right:80px;top:1000px;font:700 24px Fig;letter-spacing:.08em;color:#2060AF}
'''
def cover(r, path, prof=False, vis=4, hl=None, title_vis=True, page=1):
    li = ''.join(f'<li class="{"o" if i >= vis else ""}{" hl" if hl == i else ""}">{esc(a)}</li>' for i, a in enumerate(ARGS))
    t = TITOLO.replace(': ', ':<br>') if title_vis else ''
    body = f'<div class=lg>{LOGO}</div><div class=hr></div><div class=kk>{MAT} · VIDEOLEZIONE</div><div class=tt>{t}</div><div class=ul style="top:470px"></div>'
    body += f'<div class=box><div class=h>ARGOMENTI</div><ol>{li}</ol></div>'
    if prof:
        body += '<div id=prof></div><div id=tag><div class=n>Giorgio Mazzotti</div><div class=m>PROF. DI SCIENZE UMANE</div></div>'
    body += f'<div class=fl></div><div class=fm>{MAT}</div><div class=fp>Pagina {page}</div>'
    r.shot(body, CCSS, path)

# ---------- mappe BES ----------
MCSS = '''
.k{position:absolute;left:60px;top:34px;font:700 22px Fig;letter-spacing:.14em;color:#2060AF}
.f{position:absolute;left:60px;bottom:22px;font:700 20px Fig;color:#2060AF;letter-spacing:.1em}
.fp{position:absolute;right:60px;bottom:22px;font:700 20px Fig;color:#2060AF;letter-spacing:.08em}
.line{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.q{position:absolute;left:60px;top:96px;width:1800px;font:800 46px/1.12 Bri;color:#0B1530}
.q:before{content:"";display:inline-block;width:14px;height:34px;border-radius:7px 0 0 7px;background:#E8751A;margin-right:16px;vertical-align:-4px}
#leg{position:absolute;right:60px;top:24px;display:flex;gap:14px;font:600 18px Fig;color:#0B1530}
#leg span{display:flex;align-items:center;gap:6px}#leg i{display:inline-block;width:22px;height:16px;border-radius:4px;border:3px solid}
.b{position:absolute;display:flex;align-items:center;justify-content:center;text-align:center;padding:8px 18px;border-radius:16px;font:600 35px/1.22 Fig;color:#0B1530}
.c0{background:#FFDCC6;border:5px solid #C2410C;font:800 44px Bri;border-radius:18px;letter-spacing:.02em}
.c1{background:#DCEEFB;border:4px solid #1D4ED8}
.c2{background:#FFF3BF;border:4px solid #A16207}
.c3{background:#DDF3E4;border:4px solid #15803D}
.c4{background:#EBE3F7;border:4px solid #6D28D9}
.hl{box-shadow:0 0 0 9px #FFE600,0 10px 24px rgba(11,21,48,.18)}
.lb{position:absolute;background:#fff;font:600 31px/1 Fig;color:#0B1530;padding:4px 12px;white-space:nowrap;transform:translate(-50%,-50%)}
svg{position:absolute;left:0;top:0}
'''
LEG = '<div id=leg><span><i style="background:#FFDCC6;border-color:#C2410C"></i>concetto centrale</span><span><i style="background:#DCEEFB;border-color:#1D4ED8"></i>date e sequenze</span><span><i style="background:#FFF3BF;border-color:#A16207"></i>parole chiave</span><span><i style="background:#DDF3E4;border-color:#15803D"></i>esempi e opere</span><span><i style="background:#EBE3F7;border-color:#6D28D9"></i>conseguenze</span></div>'

# nodi: id -> (cx, cy, w, h, testo, classe); archi: (da, [a...], etichetta_per_figlio | etichetta_gruppo)
MAPS = {
 1: dict(q='Che cosa studia la sociologia?', nodes={
    'R': (960, 235, 560, 100, 'LA SOCIOLOGIA', 'c0'),
    'L1': (520, 470, 660, 140, 'il «discorso scientifico sulla società»', 'c2'),
    'L2': (520, 720, 660, 140, "l'analisi della realtà sociale e dei suoi fenomeni", 'c3'),
    'R1': (1400, 470, 660, 140, 'la società', 'c2'),
    'R2': (1400, 690, 760, 170, 'la particolare organizzazione che caratterizza una certa collettività', 'c3'),
    'R3': (1400, 915, 760, 120, 'norme, strutture, modelli di comportamento', 'c3')},
    edges=[('R', ['L1'], 'è', 'c'), ('R', ['R1'], 'studia', 'c'), ('L1', ['L2'], 'cioè', 'c'), ('R1', ['R2'], 'cioè', 'c'), ('R2', ['R3'], 'la quale comprende', 'c')]),
 2: dict(q="In che cosa consiste l'immaginazione sociologica?", nodes={
    'R': (960, 235, 820, 100, "L'IMMAGINAZIONE SOCIOLOGICA", 'c0'),
    'L1': (400, 500, 640, 210, 'la capacità di valutare il contesto storico-sociale', 'c2'),
    'L2': (400, 800, 640, 170, 'le azioni degli individui acquistano significato', 'c3'),
    'R1': (1090, 500, 540, 230, 'capire che ogni affermazione sulla realtà è condizionata da una precisa struttura sociale', 'c4'),
    'R2': (1620, 500, 480, 230, 'interpretare le proprie esperienze individuali in relazione a temi e problemi sociali', 'c4')},
    edges=[('R', ['L1'], 'è', 'c'), ('R', ['R1', 'R2'], 'permette di', 'g'), ('L1', ['L2'], "all'interno del quale", 'c')]),
 3: dict(q='Quali sono le caratteristiche del metodo sociologico?', nodes={
    'R': (960, 235, 640, 100, 'IL METODO SOCIOLOGICO', 'c0'),
    'A1': (190, 500, 300, 170, 'quadri teorici di riferimento', 'c2'),
    'A2': (525, 500, 300, 170, 'strumenti empirici', 'c2'),
    'A3': (860, 500, 300, 170, 'carattere pubblico dei risultati', 'c2'),
    'B1': (1250, 500, 300, 170, 'gli esseri umani', 'c2'),
    'C1': (1710, 500, 290, 170, 'avalutatività', 'c2'),
    'B2': (1100, 800, 290, 210, 'non hanno comportamenti costanti e prevedibili', 'c3'),
    'B3': (1405, 800, 290, 210, 'conferiscono scopi e significati alle loro azioni', 'c3'),
    'C2': (1715, 800, 280, 260, 'la capacità di separare la descrizione dei fenomeni dalla loro valutazione', 'c3')},
    edges=[('R', ['A1', 'A2', 'A3'], 'si basa su', 'g'), ('R', ['B1'], 'indaga', 'c'), ('R', ['C1'], 'prevede', 'c'), ('B1', ['B2', 'B3'], 'i quali', 'g'), ('C1', ['C2'], 'cioè', 'c')]),
 4: dict(q='Qual è il rapporto della sociologia con le altre scienze umane e sociali?', nodes={
    'R': (960, 290, 560, 100, 'LA SOCIOLOGIA', 'c0'),
    'L1': (500, 540, 620, 170, 'le altre scienze umane e sociali', 'c2'),
    'R1': (1420, 540, 620, 170, 'altre discipline', 'c2'),
    'L2': (500, 810, 620, 170, "hanno come oggetto di studio l'essere umano", 'c3'),
    'R2': (1420, 810, 620, 170, "la storia, il diritto, l'economia", 'c3')},
    edges=[('R', ['L1', 'R1'], 'intrattiene rapporti con', 'g'), ('L1', ['L2'], 'le quali', 'c'), ('R1', ['R2'], 'in particolare', 'c')]),
}

def _edge_svg(nodes, e, prog):
    """disegna un arco (con la sua etichetta) con avanzamento prog 0..1; restituisce (svg, label_html)"""
    da, a_list, lab, kind = e
    cx, cy, w, h, *_ = nodes[da]
    x0, y0 = cx, cy + h / 2
    col = '#0B1530'; sw = 5
    parts = []; labs = ''
    op = max(0.0, min(1.0, prog))
    if kind == 'c':
        ax, ay, aw, ah, *_ = nodes[a_list[0]]
        x1, y1 = ax, ay - ah / 2
        if abs(x1 - x0) < 3:
            parts.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1-4}" stroke="{col}" stroke-width="{sw}" marker-end="url(#ah)"/>')
            ly = (y0 + y1) / 2; lx = x0
        else:
            ym = y0 + 30
            parts.append(f'<path d="M{x0},{y0} L{x0},{ym} L{x1},{ym} L{x1},{y1-4}" fill="none" stroke="{col}" stroke-width="{sw}" marker-end="url(#ah)"/>')
            ly = ym + (y1 - ym) / 2; lx = x1
        labs += f'<div class=lb style="left:{lx}px;top:{ly}px">{esc(lab)}</div>'
    else:
        ys = y0 + 32
        xs = [nodes[a][0] for a in a_list]
        parts.append(f'<path d="M{x0},{y0} L{x0},{ys}" fill="none" stroke="{col}" stroke-width="{sw}"/>')
        parts.append(f'<path d="M{min(xs+[x0])},{ys} L{max(xs+[x0])},{ys}" fill="none" stroke="{col}" stroke-width="{sw}"/>')
        for a in a_list:
            ax, ay, aw, ah, *_ = nodes[a]
            parts.append(f'<path d="M{ax},{ys} L{ax},{ay-ah/2-4}" fill="none" stroke="{col}" stroke-width="{sw}" marker-end="url(#ah)"/>')
        ly = ys + (nodes[a_list[0]][1] - nodes[a_list[0]][3] / 2 - ys) / 2
        lx = (min(xs) + max(xs)) / 2 if len(xs) > 1 else xs[0]
        labs += f'<div class=lb style="left:{lx}px;top:{ly}px">{esc(lab)}</div>'
    return f'<g opacity="{op:.2f}">{"".join(parts)}</g>', f'<div style="opacity:{op:.2f}">{labs}</div>'

def map_png(r, path, k, shown, hl=None, prog=None, page=None, kicker='MAPPA CONCETTUALE'):
    """shown: insieme di id nodo visibili; prog: dict id->avanzamento (0..1) del nodo e del suo arco"""
    M = MAPS[k]; nodes = M['nodes']; prog = prog or {}
    svg = ''; labs = ''
    for e in M['edges']:
        vis = [a for a in e[1] if a in shown or a in prog]
        if vis:
            p = min(prog.get(a, 1.0) for a in vis) if len(vis) == 1 else 1.0
            s, l = _edge_svg(nodes, (e[0], vis, e[2], e[3]), p)
            svg += s; labs += l
    bx = ''
    for i, (cx, cy, w, h, t, c) in nodes.items():
        if i in shown or i in prog:
            p = prog.get(i, 1.0)
            cls = f'b {c}' + (' hl' if hl == i else '')
            bx += f'<div class="{cls}" style="left:{cx-w/2}px;top:{cy-h/2}px;width:{w}px;height:{h}px;opacity:{p:.2f};transform:translateY({int(14*(1-p))}px)">{esc(t)}</div>'
    body = f'<div class=k>{kicker}</div>{LEG}<div class=line></div><div class=q>{esc(M["q"])}</div>'
    body += f'<svg width=1920 height=1080><defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="40" markerHeight="40" refX="20" refY="20" orient="auto"><path d="M2,6 L34,20 L2,34 z" fill="#0B1530"/></marker></defs>{svg}</svg>{labs}{bx}'
    body += f'<div class=f>{MAT}</div><div class=fp>{"Pagina %d" % page if page else ""}</div>'
    r.shot(body, MCSS, path)


# ---------- approfondimenti animati (bianchi, con elementi che compaiono con la voce) ----------
ICSS = '''
.lg{position:absolute;left:80px;top:48px;height:56px;width:178px}.lg svg{height:56px;width:auto}
.hr{position:absolute;left:80px;right:80px;top:124px;height:1px;background:#DDE3EC}
.kk{position:absolute;left:80px;top:146px;font:700 24px Fig;letter-spacing:.14em;color:#2060AF}
.tt{position:absolute;left:80px;top:184px;width:1760px;font:800 64px/1.05 Bri;color:#0B1530}
.fl{position:absolute;left:80px;right:80px;top:981px;height:1px;background:#DDE3EC}
.fm{position:absolute;left:80px;top:1000px;font:700 24px Fig;letter-spacing:.12em;color:#2060AF}
.it{position:absolute;border-radius:22px;padding:18px 26px;font:600 38px/1.22 Fig;color:#0B1530;background:#F7FAFE;border:3px solid #DCE6F3;box-shadow:0 14px 34px rgba(60,75,100,.13);display:flex;flex-direction:column;justify-content:center}
.it .h{font:800 24px Fig;letter-spacing:.12em;color:#2060AF;margin-bottom:8px}
.it b{font-weight:800}
.it.on{border:6px solid #FFE600;padding:15px 23px;background:#fff}
.it.p{background:#FFDCC6;border-color:#C2410C}.it.y{background:#FFF3BF;border-color:#A16207}.it.g{background:#DDF3E4;border-color:#15803D}.it.v{background:#EBE3F7;border-color:#6D28D9}.it.c{background:#DCEEFB;border-color:#1D4ED8}
.it.on.p,.it.on.y,.it.on.g,.it.on.v,.it.on.c{border-color:#FFE600}
.ar{position:absolute;font:800 64px/1 Fig;color:#0B1530;text-align:center}
svg{position:absolute;left:0;top:0}
'''
def info_png(r, path, kicker, title, items, shown, hl=None):
    """items: dict id -> dict(x,y,w,h,html,cls,kind). kind 'ar' = freccia di testo"""
    body = f'<div class=lg>{LOGO}</div><div class=hr></div><div class=kk>{esc(kicker)}</div><div class=tt>{esc(title)}</div>'
    for i, it in items.items():
        if i not in shown: continue
        if it.get('kind') == 'ar':
            body += f'<div class=ar style="left:{it["x"]}px;top:{it["y"]}px;width:{it["w"]}px">{it["html"]}</div>'
        else:
            body += f'<div class="it {it.get("cls","")}{" on" if hl==i else ""}" style="left:{it["x"]}px;top:{it["y"]}px;width:{it["w"]}px;height:{it["h"]}px">{it["html"]}</div>'
    body += f'<div class=fl></div><div class=fm>{MAT}</div>'
    r.shot(body, ICSS, path)

# ---------- glossario ----------
GCSS = '''
.gl{position:absolute;left:80px;top:150px;width:520px;display:flex;flex-direction:column;gap:6px}
.gl div{font:700 29px/1.15 Fig;color:#C9D7EE;padding:8px 18px;border-radius:12px;opacity:.75}
.gl div.on{background:#FFE600;color:#0B1530;opacity:1}
.gp{position:absolute;left:660px;top:190px;width:1190px;min-height:560px;border-radius:26px;background:rgba(255,255,255,.1);border:3px solid rgba(255,255,255,.2);padding:44px 54px}
.gp .t{font:800 76px/1.05 Bri;color:#fff}.gp .d{margin-top:28px;font:600 44px/1.3 Fig;color:#E8F0FF}
'''
def gloss_png(r, path, terms, k):
    lst = ''.join(f'<div class="{"on" if i == k else ""}">{esc(t)}</div>' for i, (t, d) in enumerate(terms))
    body = f'<div class=gl style="top:150px">{lst}</div>'
    if k is not None:
        t, d = terms[k]
        body += f'<div class=gp><div class=t>{esc(t)}</div><div class=d>{esc(d)}</div></div>'
    body += f'<div class=kk style="top:70px;left:0;right:0;text-align:center;color:#FFE600">GLOSSARIO</div>'
    r.shot(dark_wrap(body), DCSS + GCSS, path, True)

def single_card(r, path, kicker, text, sub=None, fs=44):
    body = f'<div class=kk style="top:150px">{esc(kicker)}</div><div class="ln on" style="position:absolute;left:160px;right:160px;top:240px;font-size:{fs}px;padding-left:100px"><span class=d></span>{esc(text)}</div>'
    if sub: body += f'<div class=sub style="top:900px">{esc(sub)}</div>'
    r.shot(dark_wrap(body), DCSS, path, True)
