# -*- coding: utf-8 -*-
# Scene con voce Kore (o segnaposto). Ogni funzione ritorna dict(html, dur, eventi, continuo, audio=[(t, wav, dB)], pag)
import json, os, sys, html as H, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voci
from dati import *
BASE = os.path.dirname(os.path.abspath(__file__)); W = voci.W; SU = f'{W}/suoni'; IMG = f'{W}/img'
MAT = MATERIA.upper()
LEAD = 2.1   # trans.wav dura 2,02 s: la voce parte dopo
J = lambda n: f'{SU}/{n}.wav'
COL = dict(pes=('#FFDCC6', '#C2410C'), cel=('#DCEEFB', '#1D4ED8'), pag=('#FFF3BF', '#A16207'), men=('#DDF3E4', '#15803D'), lil=('#EADCFB', '#7E22CE'))
JS0 = "const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};const E=(id)=>document.getElementById(id);function fadeIn(e,t0,t,d){const p=ease((t-t0)/(d||0.5));e.style.opacity=p;e.style.transform='translateY('+(18*(1-p))+'px)';return p}"
def pagina(nome, corpo, js, css='', scuro=False):
    s = f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../base.css"><style>{css}
{'html,body{background:#0B1530!important;color:#fff}' if scuro else ''}
.foot{{{'color:#9FB6E8' if scuro else ''}}}
</style></head><body>{('<div class="blob" id="b1" style="left:-200px;top:-150px;width:800px;height:800px;background:#2060AF"></div><div class="blob" id="b2" style="right:-250px;bottom:-250px;width:900px;height:900px;background:#5B3FD0"></div><div class="blob" id="b3" style="left:700px;top:300px;width:600px;height:600px;background:#0EA5A5;opacity:.28"></div>') if scuro else ''}
{corpo}<script>{JS0}{('function bg(t){for(let i=1;i<=3;i++){const b=E("b"+i);b.style.transform="translate("+(Math.sin(t*0.35+i*2)*140)+"px,"+(Math.cos(t*0.27+i*1.4)*100)+"px)"}}') if scuro else 'function bg(t){}'}
{js}</script></body></html>'''
    p = f'{BASE}/html/{nome}.html'; open(p, 'w', encoding='utf-8').write(s); return p
def piede(pag, scuro=False): return f'<div class="foot" id="foot">{H.escape(MAT)} · Pagina {pag}</div>'
def immagine(k):
    p = f'{IMG}/{k}.png'; return p if os.path.exists(p) else None
def cornice_img(k, titolo):
    """immagine ad acquerello (se arrivata) altrimenti riquadro segnaposto"""
    p = immagine(k)
    if p: return f'<img src="file://{p}" style="width:100%;height:100%;object-fit:contain;background:#fff">'
    return f'<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;background:#F4F6FA;font:700 34px FigB;color:#2060AF;text-align:center;padding:40px;box-sizing:border-box">[acquerello: {H.escape(k)}]</div>'

# ---------- TITOLO ARGOMENTO ----------
def titolo(nome, n, testo, pag):
    corpo = f'''<div id="lab" style="position:absolute;left:0;right:0;top:330px;text-align:center;font:700 34px FigB;letter-spacing:.3em;color:#FFE600;opacity:0">ARGOMENTO {n}</div>
<div id="tt" style="position:absolute;left:160px;right:160px;top:400px;text-align:center;font:800 104px/1.1 Bri;color:#fff;opacity:0">{H.escape(testo)}</div>
<div id="ln" style="position:absolute;left:760px;width:400px;top:700px;height:6px;background:#FFE600;border-radius:3px;transform:scaleX(0)"></div>{piede(pag, True)}'''
    js = "function render(t){bg(t);fadeIn(E('lab'),0.4,t);fadeIn(E('tt'),0.8,t,0.8);E('ln').style.transform='scaleX('+ease((t-1.4)/0.8)+')'}"
    return dict(html=pagina(nome, corpo, js, scuro=True), dur=4.8, eventi=None, continuo=True, audio=[(0.2, J('titolo'), 0)], pag=1)

# ---------- RITORNO ----------
def ritorno(nome, pag):
    d = voci.dur('RITORNO'); dur = LEAD + d + 1.0
    corpo = f'''<div id="a" style="position:absolute;left:0;right:0;top:420px;text-align:center;font:800 84px Bri;color:#2060AF;opacity:0">Ora torniamo dalla professoressa</div>{piede(pag)}'''
    js = f"function render(t){{fadeIn(E('a'),{LEAD-0.2},t,0.7)}}"
    return dict(html=pagina(nome, corpo, js), dur=dur, eventi=[LEAD - 0.2], continuo=False, audio=[(0, J('trans'), 0), (LEAD, voci.wav('RITORNO'), 0)], pag=1)

# ---------- COPERTINA / ARGOMENTI ----------
ARG_T = ["I micronutrienti: definizione, categorie e stati patologici", "Le vitamine", "I sali minerali", "L’acqua", "Biomolecole, fitocomposti e fattori antinutrizionali"]
def copertina(nome, pag):
    d = voci.dur('BENVENUTO'); dur = LEAD + d + 1.5
    li = ''.join(f'<div class="li" id="l{i}"><span class="n">{i+1}</span> {H.escape(t)}</div>' for i, t in enumerate(ARG_T))
    corpo = f'''<div id="k1">{H.escape(MAT)}</div><div id="t1">{H.escape(TITOLO)}</div><div id="s1">Gli argomenti di questa lezione</div>
<div id="li">{li}</div><div id="fig">{cornice_img('IMG_COPERTINA','')}</div>'''
    css = '''#k1{position:absolute;left:100px;top:150px;font:700 26px FigB;letter-spacing:.14em;color:#2060AF}
#t1{position:absolute;left:96px;top:200px;font:800 128px Bri;color:#2060AF;opacity:0}#s1{position:absolute;left:100px;top:395px;font:600 34px FigS;color:#0B1530;opacity:0}
#li{position:absolute;left:100px;top:470px;width:1000px}.li{font:400 40px/1.35 Fig;margin-bottom:18px;opacity:0}.li .n{display:inline-block;width:52px;height:52px;line-height:52px;text-align:center;border-radius:50%;background:#FFE600;font:700 30px FigB;margin-right:14px}
#fig{position:absolute;right:80px;top:110px;width:700px;height:860px;opacity:0;border-radius:24px;overflow:hidden;box-shadow:0 14px 36px rgba(100,116,139,.35)}'''
    js = f"function render(t){{fadeIn(E('t1'),0.3,t,0.9);fadeIn(E('s1'),0.9,t);E('fig').style.opacity=ease((t-0.5)/1.2);for(let i=0;i<5;i++)fadeIn(E('l'+i),{LEAD}+1.0+i*{max(0.6,(d-2)/6):.2f},t)}}"
    return dict(html=pagina(nome, corpo, js, css), dur=dur, eventi=None, continuo=True, audio=[(0, J('trans'), 0), (LEAD, voci.wav('BENVENUTO'), 0)], pag=1)
def argomenti(nome, pag):
    n = 'ARGOMENTI'; d = voci.dur(n); dur = LEAD + d + 1.5
    anc = ["Uno:", "Due:", "Tre:", "Quattro:", "Cinque:"]; tm = voci.tempi(n, anc)
    righe = ''.join(f'<div class="r" id="r{i}"><span class="n">{i+1}</span>{H.escape(t)}</div>' for i, t in enumerate(ARG_T))
    corpo = f'''<div class="k">GLI ARGOMENTI</div><div class="rule"></div><div id="tt">Che cosa vedremo</div><div id="rr">{righe}</div>{piede(pag)}'''
    css = '''#tt{position:absolute;left:60px;top:110px;font:800 70px Bri;color:#2060AF}#rr{position:absolute;left:100px;top:260px;width:1700px}
.r{font:400 48px/1.25 Fig;padding:20px 34px;margin-bottom:20px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;opacity:0}.r.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}
.n{display:inline-block;width:62px;height:62px;line-height:62px;text-align:center;border-radius:50%;background:#FFE600;font:700 38px FigB;margin-right:22px}'''
    T = [(LEAD + a, LEAD + b) for a, b in tm]
    js = f"const T={json.dumps(T)};function render(t){{for(let i=0;i<5;i++){{const e=E('r'+i);const p=ease((t-T[i][0]+0.2)/0.5);e.style.opacity=p;e.style.transform='translateY('+(18*(1-p))+'px)';e.classList.toggle('on',t>=T[i][0]&&t<T[i][1])}}}}"
    return dict(html=pagina(nome, corpo, js, css), dur=dur, eventi=[x[0] for x in T], continuo=False, audio=[(0, J('trans'), 0), (LEAD, voci.wav(n), 0)], pag=1)

# ---------- APPROFONDIMENTO ----------
def _frasi(testo):
    import re
    return [x.strip() for x in re.split(r'(?<=[.?!:])\s+', testo) if x.strip()]
def approf(nome, k, pag):
    A = APPROF[k]; d = voci.dur(k); dur = LEAD + d + 2.0
    fr = _frasi(A['testo']); tm = voci.tempi(k, fr)
    if A.get('tabella'):
        # tabella del bilancio idrico rifatta in vettoriale; righe accese a tempo
        rows_in = [("bevande", "1200 ml", "milleduecento"), ("alimenti", "900 ml", "novecento"), ("Acqua endogena o metabolica", "300 ml", "trecento")]
        rows_out = [("urine", "1400 ml", "millequattrocento"), ("sudore", "500 ml", "cinquecento"), ("respirazione", "400 ml", "quattrocento"), ("feci", "100 ml", "cento")]
        ta = voci.tempi(k, ["Entrano", "milleduecento", "novecento", "trecento", "in tutto", "Escono", "millequattrocento", "cinquecento", "quattrocento", "cento con le feci", "ancora duemilaquattrocento", "Per ogni chilocaloria"])
        T = [(LEAD + a, LEAD + b) for a, b in ta]
        tab = f'''<div id="tabw"><div id="tabt">ESEMPIO DI BILANCIO IDRICO GIORNALIERO</div><table id="tab"><tr class="th"><td colspan="2">Acqua introdotta</td><td colspan="2">Acqua eliminata</td></tr>
<tr><td class="g" colspan="2">Acqua esogena</td><td>urine</td><td class="v" id="v6">1400 ml</td></tr>
<tr id="r1"><td>bevande</td><td class="v">1200 ml</td><td>sudore</td><td class="v">500 ml</td></tr>
<tr id="r2"><td>alimenti</td><td class="v">900 ml</td><td>respirazione</td><td class="v">400 ml</td></tr>
<tr id="r3"><td class="g">Acqua endogena o metabolica</td><td class="v">300 ml</td><td>feci</td><td class="v">100 ml</td></tr>
<tr class="tot"><td>TOTALE</td><td class="v" id="tot1">2400 ml</td><td>TOTALE</td><td class="v" id="tot2">2400 ml</td></tr></table>
<div id="cap">ml = millilitri</div></div>'''
        corpo = f'<div class="k">APPROFONDIMENTO</div><div class="rule"></div><div id="tit">{H.escape(A["titolo"])}</div>{tab}{piede(pag)}'
        css = '''#tit{position:absolute;left:60px;top:100px;font:800 60px Bri;color:#2060AF}#tabw{position:absolute;left:210px;top:250px;width:1500px}
#tabt{background:#0B5A86;color:#fff;font:700 36px FigB;text-align:center;padding:16px;border-radius:12px 12px 0 0;opacity:0}
#tab{width:100%;border-collapse:collapse;font:400 44px/1.3 Fig;background:#fff;opacity:0}#tab td{padding:14px 26px;border:3px solid #7FB3CF}#tab .th td{background:#CFE3F0;font:700 40px FigB;text-align:center}
#tab .v{text-align:right;width:230px}#tab .g,#tab .tot td{font-family:FigB;font-weight:700}#tab .tot td{background:#F1F6FA}#tab td.hl{background:#FFE600!important}
#cap{font:600 30px FigS;color:#2060AF;margin-top:18px;opacity:0}'''
        js = f"const T={json.dumps(T)};function render(t){{fadeIn(E('tabt'),0.5,t);E('tab').style.opacity=ease((t-0.8)/0.6);E('cap').style.opacity=ease((t-1.4)/0.6);" \
             f"const rows=document.querySelectorAll('#tab tr');const Lc=(r,s)=>{{const c=[...rows[r].cells];return s=='l'?(r==1?[c[0]]:c.slice(0,2)):c.slice(-2)}};" \
             f"const lit=[null,Lc(2,'l'),Lc(3,'l'),Lc(4,'l'),Lc(5,'l'),null,Lc(1,'r'),Lc(2,'r'),Lc(3,'r'),Lc(4,'r'),Lc(5,'r'),null];" \
             f"document.querySelectorAll('#tab td').forEach(c=>c.classList.remove('hl'));for(let i=0;i<T.length;i++){{if(t>=T[i][0]&&t<T[i][1]&&lit[i])lit[i].forEach(c=>c.classList.add('hl'))}}}}"
        return dict(html=pagina(nome, corpo, js, css), dur=dur, eventi=[x[0] for x in T], continuo=False, audio=[(0, J('trans'), 0), (LEAD, voci.wav(k), 0)], pag=1)
    pts = A['punti']; n = len(pts)
    # ogni punto compare con la frase corrispondente (distribuzione uniforme sulle frasi)
    idx = [min(len(fr) - 1, int(i * len(fr) / n)) for i in range(n)]
    T = [(LEAD + tm[idx[i]][0], LEAD + (tm[idx[i+1]][0] if i + 1 < n else tm[-1][1])) for i in range(n)]
    cards = ''.join(f'<div class="p" id="p{i}"><span class="ck">✓</span>{H.escape(t)}</div>' for i, t in enumerate(pts))
    corpo = f'''<div class="k">APPROFONDIMENTO</div><div class="rule"></div>
<div id="fig">{cornice_img(A.get('img') or '', A['titolo'])}</div><div id="tit">{H.escape(A['titolo'])}</div><div id="pp">{cards}</div>{piede(pag)}'''
    css = '''#fig{position:absolute;left:60px;top:120px;width:720px;height:860px;border-radius:24px;overflow:hidden;box-shadow:0 14px 36px rgba(100,116,139,.35);opacity:0}#fig img,#fig div{transform-origin:50% 50%}
#tit{position:absolute;left:840px;top:120px;width:1020px;font:800 64px/1.1 Bri;color:#2060AF;opacity:0}#pp{position:absolute;left:840px;top:330px;width:1020px}
.p{font:400 38px/1.35 Fig;padding:20px 28px;margin-bottom:22px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;opacity:0}.p.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}
.ck{display:inline-block;width:46px;height:46px;line-height:46px;text-align:center;border-radius:50%;background:#15803D;color:#fff;font:700 28px FigB;margin-right:16px}'''
    js = f"const T={json.dumps(T)};function render(t){{const f=E('fig');f.style.opacity=ease((t-0.3)/1);const im=f.firstChild;im.style.transform='scale('+(1+0.05*t/{dur:.1f})+')';fadeIn(E('tit'),0.7,t,0.8);" \
         f"for(let i=0;i<T.length;i++){{const e=E('p'+i);const p=ease((t-T[i][0]+0.15)/0.5);e.style.opacity=p;e.style.transform='translateY('+(18*(1-p))+'px)';e.classList.toggle('on',t>=T[i][0]&&t<T[i][1])}}}}"
    return dict(html=pagina(nome, corpo, js, css), dur=dur, eventi=None, continuo=True, audio=[(0, J('trans'), 0), (LEAD, voci.wav(k), 0)], pag=1)

# ---------- MAPPA BES ramo per ramo ----------
# layout per mappa: root (x,w), rami [(x, w, colonne)]; y fissi
LAY = {
 'M1': dict(root=(560, 800), rami=[(60, 560, 1), (680, 560, 1), (1300, 560, 1)]),
 'M2': dict(root=(560, 800), rami=[(40, 460, 1), (530, 400, 1), (960, 920, 2)]),
 'M3': dict(root=(560, 800), rami=[(40, 480, 1), (560, 650, 1), (1240, 640, 1)]),
 'M4': dict(root=(560, 800), rami=[(40, 430, 1), (500, 440, 1), (980, 400, 1), (1420, 460, 1)]),
 'M5': dict(root=(560, 800), rami=[(40, 1040, 2), (1110, 270, 1), (1410, 470, 1)]),
}
def legenda():
    L = [('pes', 'concetto centrale'), ('cel', 'date e sequenze'), ('pag', 'parole chiave'), ('men', 'esempi e opere'), ('lil', 'conseguenze')]
    return '<div class="leg">' + ''.join(f'<span><i style="background:{COL[c][0]};border-color:{COL[c][1]}"></i>{t}</span>' for c, t in L) + '</div>'
def mappa(nome, mk, pag):
    M = MAPPE[mk]; nv = 'MAPPA_' + mk; d = voci.dur(nv); lay = LAY[mk]
    # ancore: titolo, poi per ogni ramo: intestazione + voci
    anc = [M['say_titolo']]; info = []
    for bi, (tit, items, col) in enumerate(M['rami']):
        anc.append(tit.capitalize().rstrip() + "."); info.append(('h', bi, None))
        for ii, (sc, say) in enumerate(items): anc.append(say); info.append(('i', bi, ii))
    tm = voci.tempi(nv, anc); T0 = LEAD
    tt = [(T0 + a, T0 + b) for a, b in tm]
    root_t = tt[0]; hd = {}; it = {}
    for (tp, bi, ii), (a, b) in zip(info, tt[1:]):
        if tp == 'h': hd[bi] = (a, b)
        else: it[(bi, ii)] = (a, b)
    bw = 4.0; dur = T0 + d + bw + 0.6
    rx, rw = lay['root']; RY, RH = 96, 104
    nodes = f'<div class="n root" id="root" style="left:{rx}px;top:{RY}px;width:{rw}px;height:{RH}px;background:{COL["pes"][0]};border-color:{COL["pes"][1]}"><span>{H.escape(M["titolo"])}</span></div>'
    lines = f'<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><g stroke="#0B1530" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round">'
    BUSY = 232; HY = 258; CY = 372
    cx = rx + rw / 2; lines += f'<path id="ln_root" d="M{cx},{RY+RH} L{cx},{BUSY}"/>'
    spec = []
    for bi, (tit, items, col) in enumerate(M['rami']):
        x, w, cols = lay['rami'][bi]; fill, brd = COL[col]; mid = x + w / 2
        lines += f'<path id="ln_h{bi}" d="M{cx},{BUSY} L{mid},{BUSY} L{mid},{HY}"/><path id="ln_c{bi}" d="M{mid},{HY+96} L{mid},{CY}"/>'
        nodes += f'<div class="n head" id="h{bi}" style="left:{x}px;top:{HY}px;width:{w}px;min-height:96px;background:{fill};border-color:{brd}"><span>{H.escape(tit.capitalize())}</span></div>'
        its = ''.join(f'<div class="it" id="i{bi}_{ii}">{H.escape(sc)}</div>' for ii, (sc, say) in enumerate(items))
        nodes += f'<div class="n box" id="c{bi}" style="left:{x}px;top:{CY}px;width:{w}px;background:{fill};border-color:{brd};column-count:{cols}">{its}</div>'
        spec.append(dict(h=hd[bi], items=[it[(bi, ii)] for ii in range(len(items))]))
    lines += '</g></svg>'
    sig = f'<div id="sig">{H.escape("Sigle: " + M["sigle"])}</div>' if M.get('sigle') else ''
    corpo = f'<div class="k">MAPPA</div><div class="rule"></div>{legenda()}{lines}{nodes}{sig}{piede(pag)}'
    css = '''.n{position:absolute;box-sizing:border-box;border:5px solid;border-radius:16px;opacity:0;color:#0B1530}
.root{display:flex;align-items:center;justify-content:center;text-align:center;font:800 44px/1.1 Bri;padding:6px 20px}.head{display:flex;align-items:center;justify-content:center;text-align:center;font:700 36px/1.15 FigB;padding:10px 16px}
.box{padding:16px 22px;font:400 34px/1.2 Fig;column-gap:30px}.it{margin-bottom:8px;opacity:0;break-inside:avoid;padding:2px 6px;border-radius:8px}.it.cur{background:#FFE600}
.n.hl{box-shadow:0 0 0 8px #FFE600}#sig{position:absolute;left:60px;bottom:62px;font:600 28px FigS;color:#0B1530}
svg path{stroke-dasharray:1;stroke-dashoffset:1}'''
    js = f'''const R={json.dumps(root_t)};const S={json.dumps(spec)};const N={len(M['rami'])};
const paths=document.querySelectorAll('svg path');paths.forEach(p=>{{p.setAttribute('pathLength',1)}});
function pl(id,t0,t){{const p=E(id);p.style.strokeDashoffset=1-ease((t-t0)/0.5)}}
function render(t){{const r=E('root');fadeIn(r,R[0]-0.2,t,0.6);r.classList.toggle('hl',t>=R[0]&&t<R[1]);pl('ln_root',R[0]+0.2,t);
 for(let b=0;b<N;b++){{const s=S[b];const h=E('h'+b),c=E('c'+b);fadeIn(h,s.h[0]-0.3,t,0.5);pl('ln_h'+b,s.h[0]-0.4,t);
  const last=s.items[s.items.length-1];const t_first=s.items[0][0];fadeIn(c,t_first-0.3,t,0.5);pl('ln_c'+b,t_first-0.4,t);
  h.classList.toggle('hl',t>=s.h[0]&&t<s.h[1]);let any=(t>=s.h[0]&&t<last[1]);
  s.items.forEach((x,i)=>{{const e=E('i'+b+'_'+i);const p=ease((t-x[0]+0.1)/0.4);e.style.opacity=p;const on=t>=x[0]&&t<x[1];e.classList.toggle('cur',on);}});
  c.classList.toggle('hl',any&&t>=t_first-0.1&&t<last[1]);}}}}'''
    # pause mute: letto di sottofondo nei 4 s finali
    aud = [(0, J('trans'), 0), (LEAD, voci.wav(nv), 0), (T0 + d + 0.2, J('bed'), 0)]
    return dict(html=pagina(nome, corpo, js, css), dur=dur, eventi=None, continuo=True, audio=aud, pag=1, finale_t=dur - 1.0)

# ---------- PILLOLA (blu scuro) ----------
def pillola(nome, pk, titolo_arg, pag):
    n = 'PILLOLA_' + pk; righe = PILLOLE[pk]; d = voci.dur(n); T0 = 3.5
    tm = voci.tempi(n, righe); T = [(T0 + a, T0 + b) for a, b in tm]; dur = T0 + d + 2.2
    rr = ''.join(f'<div class="r" id="r{i}"><span class="n">{i+1}</span>{H.escape(t)}</div>' for i, t in enumerate(righe))
    corpo = f'<div id="lab">RIPASSO</div><div id="tt">{H.escape(titolo_arg)}</div><div id="rr">{rr}</div>{piede(pag, True)}'
    css = '''#lab{position:absolute;left:100px;top:70px;font:700 28px FigB;letter-spacing:.3em;color:#FFE600}#tt{position:absolute;left:100px;top:115px;width:1700px;font:800 64px/1.1 Bri;color:#fff}
#rr{position:absolute;left:100px;top:260px;width:1720px}.r{font:400 40px/1.28 Fig;padding:16px 28px;margin-bottom:16px;border-radius:16px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.18);color:#fff;opacity:0}
.r.on{border-color:#FFE600;background:rgba(255,230,0,.14);box-shadow:0 0 0 6px rgba(255,230,0,.55)}.n{display:inline-block;width:46px;height:46px;line-height:46px;text-align:center;border-radius:50%;background:#FFE600;color:#0B1530;font:700 28px FigB;margin-right:18px}'''
    js = f"const T={json.dumps(T)};function render(t){{bg(t);for(let i=0;i<T.length;i++){{const e=E('r'+i);const p=ease((t-T[i][0]+0.2)/0.5);e.style.opacity=p;e.style.transform='translateY('+(18*(1-p))+'px)';e.classList.toggle('on',t>=T[i][0]&&t<T[i][1])}}}}"
    return dict(html=pagina(nome, corpo, js, css, scuro=True), dur=dur, eventi=None, continuo=True, audio=[(0.0, J('repaso'), 0), (T0, voci.wav(n), 0)], pag=1)

# ---------- QUIZ / VERIFICA (blu scuro) ----------
def _blocco_domande(dom, t0, BL, pensa, with_titolo):
    pass
def quiz(nome, arg, pag):
    Q = QUIZ[arg]; INTRO = 4.4; BL = 11.0; dur = INTRO + BL * len(Q) + 0.6
    blocchi = ''
    for qi, (q, ops, ok, sp) in enumerate(Q):
        o = ''.join(f'<div class="o" data-ok="{1 if i==ok else 0}">{H.escape(t)}</div>' for i, t in enumerate(ops))
        blocchi += f'<div class="qb" id="q{qi}"><div class="qn">DOMANDA {qi+1} DI {len(Q)}</div><div class="qq">{H.escape(q)}</div><div class="os">{o}</div><div class="sp">✓ {H.escape(sp)}</div></div>'
    corpo = f'<div class="foot" id="foot"></div><div id="lab">QUIZ</div><div id="sub">{len(Q)} domande · per continuare serve almeno l’80% (4 risposte esatte su 5)</div>{blocchi}'
    css = f'''#lab{{position:absolute;left:0;right:0;top:360px;text-align:center;font:800 150px Bri;color:#fff;opacity:0}}#sub{{position:absolute;left:0;right:0;top:580px;text-align:center;font:600 42px FigS;color:#FFE600;opacity:0}}
.qb{{position:absolute;left:0;top:0;width:1920px;height:1080px;opacity:0}}.qn{{position:absolute;left:120px;top:90px;font:700 28px FigB;letter-spacing:.2em;color:#FFE600}}
.qq{{position:absolute;left:120px;top:150px;width:1680px;font:800 64px/1.15 Bri;color:#fff}}.os{{position:absolute;left:120px;top:420px;width:1680px}}
.o{{font:600 46px/1.25 FigS;padding:22px 34px;margin-bottom:22px;border-radius:18px;background:rgba(255,255,255,.1);border:3px solid rgba(255,255,255,.25);color:#fff;opacity:0}}
.o.ok{{background:#15803D;border-color:#86EFAC}}.o.no{{opacity:.3!important}}.sp{{position:absolute;left:120px;top:880px;width:1680px;font:400 38px/1.3 Fig;color:#BBF7D0;opacity:0}}'''
    js = f'''const N={len(Q)},IN={INTRO},BL={BL};const pg0={pag};
function render(t){{bg(t);const lab=E('lab');lab.style.opacity=ease((t-0.4)/0.6)*(1-ease((t-IN+0.6)/0.5));E('sub').style.opacity=ease((t-1.0)/0.6)*(1-ease((t-IN+0.6)/0.5));
 for(let q=0;q<N;q++){{const e=E('q'+q);const t0=IN+q*BL;const lt=t-t0;const vis=lt>=0&&lt<BL;e.style.opacity=vis?ease(lt/0.4)*(1-ease((lt-BL+0.4)/0.4)):0;
  if(vis){{const os=e.querySelectorAll('.o');os.forEach((o,i)=>{{const p=ease((lt-1.0-i*0.45)/0.4);o.style.opacity=p;const rev=lt>=7.4;o.classList.toggle('ok',rev&&o.dataset.ok=='1');o.classList.toggle('no',rev&&o.dataset.ok!='1');if(rev&&o.dataset.ok!='1')o.style.opacity=0.3;}});
   e.querySelector('.sp').style.opacity=ease((lt-7.6)/0.5);}}}}
 let cur=t<IN?0:Math.min(N-1,Math.floor((t-IN)/BL));E('foot').textContent='{MAT} · Pagina '+(pg0+cur);}}'''
    aud = [(0.5, J('quiz'), 0)]
    for qi in range(len(Q)):
        t0 = INTRO + qi * BL
        for k in range(int(7.4 - 2.8)): aud.append((t0 + 2.8 + k, J('tic'), 0))
        aud.append((t0 + 7.4, J('ding'), 0))
    return dict(html=pagina(nome, corpo, js, css, scuro=True), dur=dur, eventi=None, continuo=True, audio=aud, pag=len(Q), pagine_t=[INTRO + qi * BL + 9.0 for qi in range(len(Q))], pag_base=pag)
def verifica(nome, pag):
    import openpyxl, random
    wb = openpyxl.load_workbook(f'{W}/L/Lezione 11/Lezione 11 - Micronutrienti.xlsx'); ws = wb.active; Q = []
    for r in list(ws.iter_rows(values_only=True))[1:]:
        if not r[0]: continue
        def f(x): return f'{round(x*100)}%' if isinstance(x, float) and x < 1.5 else str(x)
        ops = [f(x) for x in r[1:7]]; q = ' '.join(str(r[0]).split())
        rnd = random.Random(len(Q) * 7 + 3); idx = list(range(len(ops))); rnd.shuffle(idx)
        Q.append((q, [ops[i] for i in idx], idx.index(0)))
    d = voci.dur('VERIFICA'); VT = 4.0; INTRO = VT + d + 1.0; BL = 16.0; dur = INTRO + BL * len(Q) + 3.0
    blocchi = ''
    for qi, (q, ops, ok) in enumerate(Q):
        o = ''.join(f'<div class="o" data-ok="{1 if i==ok else 0}"><b>{"ABCDEF"[i]}</b>{H.escape(t)}</div>' for i, t in enumerate(ops))
        blocchi += f'<div class="qb" id="q{qi}"><div class="qn">DOMANDA {qi+1} DI {len(Q)}</div><div class="qq">{H.escape(q)}</div><div class="os">{o}</div></div>'
    corpo = f'<div class="foot" id="foot"></div><div id="lab">VERIFICA FINALE</div><div id="sub">{len(Q)} domande · per superarla serve almeno l’80% (5 risposte esatte su 6)</div>{blocchi}<div id="fin">Hai risposto bene ad almeno 5 domande su 6? Allora hai superato la verifica!</div>'
    css = '''#lab{position:absolute;left:0;right:0;top:340px;text-align:center;font:800 120px Bri;color:#fff;opacity:0}#sub{position:absolute;left:0;right:0;top:560px;text-align:center;font:600 42px FigS;color:#FFE600;opacity:0}
.qb{position:absolute;left:0;top:0;width:1920px;height:1080px;opacity:0}.qn{position:absolute;left:100px;top:70px;font:700 28px FigB;letter-spacing:.2em;color:#FFE600}
.qq{position:absolute;left:100px;top:120px;width:1720px;font:800 52px/1.15 Bri;color:#fff}.os{position:absolute;left:100px;top:360px;width:1720px;display:grid;grid-template-columns:1fr 1fr;gap:20px 30px}
.o{font:600 38px/1.2 FigS;padding:18px 24px;border-radius:16px;background:rgba(255,255,255,.1);border:3px solid rgba(255,255,255,.25);color:#fff;opacity:0}.o b{display:inline-block;width:46px;height:46px;line-height:46px;text-align:center;border-radius:50%;background:#FFE600;color:#0B1530;font:700 28px FigB;margin-right:16px}
.o.ok{background:#15803D;border-color:#86EFAC}#fin{position:absolute;left:100px;right:100px;top:440px;text-align:center;font:800 62px/1.25 Bri;color:#fff;opacity:0}'''
    js = f'''const N={len(Q)},IN={INTRO},BL={BL},END={INTRO+BL*len(Q)};
function render(t){{bg(t);E('lab').style.opacity=ease((t-0.4)/0.6)*(1-ease((t-IN+0.6)/0.5));E('sub').style.opacity=ease((t-1.0)/0.6)*(1-ease((t-IN+0.6)/0.5));
 for(let q=0;q<N;q++){{const e=E('q'+q);const lt=t-(IN+q*BL);const vis=lt>=0&&lt<BL;e.style.opacity=vis?ease(lt/0.4)*(1-ease((lt-BL+0.4)/0.4)):0;
  if(vis){{e.querySelectorAll('.o').forEach((o,i)=>{{const p=ease((lt-1.0-i*0.4)/0.4);o.style.opacity=p;const rev=lt>=11.0;o.classList.toggle('ok',rev&&o.dataset.ok=='1');if(rev&&o.dataset.ok!='1')o.style.opacity=0.3;}})}}}}
 E('fin').style.opacity=ease((t-END)/0.6);let cur=t<IN?0:Math.min(N-1,Math.floor((t-IN)/BL));E('foot').textContent='{MAT} · Pagina '+({pag}+cur);}}'''
    aud = [(0.5, J('quiz'), 0), (VT, voci.wav('VERIFICA'), 0)]
    for qi in range(len(Q)):
        t0 = INTRO + qi * BL
        for k in range(int(7.4 - 2.8)): aud.append((t0 + 2.8 + k, J('tic'), 0))
        aud.append((t0 + 7.4, J('ding'), 0))
    return dict(html=pagina(nome, corpo, js, css, scuro=True), dur=dur, eventi=None, continuo=True, audio=aud, pag=len(Q), pagine_t=[INTRO + qi * BL + 9.0 for qi in range(len(Q))], pag_base=pag)
def verifica(nome, pag):
    import openpyxl, random
    wb = openpyxl.load_workbook(f'{W}/L/Lezione 11/Lezione 11 - Micronutrienti.xlsx'); ws = wb.active; Q = []
    for r in list(ws.iter_rows(values_only=True))[1:]:
        if not r[0]: continue
        def f(x): return f'{round(x*100)}%' if isinstance(x, float) and x < 1.5 else str(x)
        ops = [f(x) for x in r[1:7]]; q = ' '.join(str(r[0]).split())
        rnd = random.Random(len(Q) * 7 + 3); idx = list(range(len(ops))); rnd.shuffle(idx)
        Q.append((q, [ops[i] for i in idx], idx.index(0)))
    d = voci.dur('VERIFICA'); VT = 4.0; INTRO = VT + d + 1.0; BL = 16.0; dur = INTRO + BL * len(Q) + 3.0
    blocchi = ''
    for qi, (q, ops, ok) in enumerate(Q):
        o = ''.join(f'<div class="o" data-ok="{1 if i==ok else 0}"><b>{"ABCDEF"[i]}</b>{H.escape(t)}</div>' for i, t in enumerate(ops))
        blocchi += f'<div class="qb" id="q{qi}"><div class="qn">DOMANDA {qi+1} DI {len(Q)}</div><div class="qq">{H.escape(q)}</div><div class="os">{o}</div></div>'
    corpo = f'<div class="foot" id="foot"></div><div id="lab">VERIFICA FINALE</div><div id="sub">{len(Q)} domande · per superarla serve almeno l’80% (5 risposte esatte su 6)</div>{blocchi}<div id="fin">Hai risposto bene ad almeno 5 domande su 6? Allora hai superato la verifica!</div>'
    css = '''#lab{position:absolute;left:0;right:0;top:340px;text-align:center;font:800 120px Bri;color:#fff;opacity:0}#sub{position:absolute;left:0;right:0;top:560px;text-align:center;font:600 42px FigS;color:#FFE600;opacity:0}
.qb{position:absolute;left:0;top:0;width:1920px;height:1080px;opacity:0}.qn{position:absolute;left:100px;top:70px;font:700 28px FigB;letter-spacing:.2em;color:#FFE600}
.qq{position:absolute;left:100px;top:120px;width:1720px;font:800 52px/1.15 Bri;color:#fff}.os{position:absolute;left:100px;top:360px;width:1720px;display:grid;grid-template-columns:1fr 1fr;gap:20px 30px}
.o{font:600 38px/1.2 FigS;padding:18px 24px;border-radius:16px;background:rgba(255,255,255,.1);border:3px solid rgba(255,255,255,.25);color:#fff;opacity:0}.o b{display:inline-block;width:46px;height:46px;line-height:46px;text-align:center;border-radius:50%;background:#FFE600;color:#0B1530;font:700 28px FigB;margin-right:16px}
.o.ok{background:#15803D;border-color:#86EFAC}#fin{position:absolute;left:100px;right:100px;top:440px;text-align:center;font:800 62px/1.25 Bri;color:#fff;opacity:0}'''
    js = f'''const N={len(Q)},IN={INTRO},BL={BL},END={INTRO+BL*len(Q)};
function render(t){{bg(t);E('lab').style.opacity=ease((t-0.4)/0.6)*(1-ease((t-IN+0.6)/0.5));E('sub').style.opacity=ease((t-1.0)/0.6)*(1-ease((t-IN+0.6)/0.5));
 for(let q=0;q<N;q++){{const e=E('q'+q);const lt=t-(IN+q*BL);const vis=lt>=0&&lt<BL;e.style.opacity=vis?ease(lt/0.4)*(1-ease((lt-BL+0.4)/0.4)):0;
  if(vis){{e.querySelectorAll('.o').forEach((o,i)=>{{const p=ease((lt-1.0-i*0.4)/0.4);o.style.opacity=p;const rev=lt>=11.0;o.classList.toggle('ok',rev&&o.dataset.ok=='1');if(rev&&o.dataset.ok!='1')o.style.opacity=0.3;}})}}}}
 E('fin').style.opacity=ease((t-END)/0.6);let cur=t<IN?0:Math.min(N-1,Math.floor((t-IN)/BL));E('foot').textContent='{MAT} · Pagina '+({pag}+cur);}}'''
    aud = [(LEAD, voci.wav('VERIFICA'), 0), (0, J('trans'), 0), (0.0, J('quiz'), -3) if False else (0, J('trans'), -99)]
    aud = [(0, J('trans'), 0), (LEAD, voci.wav('VERIFICA'), 0), (INTRO - 3.4, J('quiz'), 0)]
    for qi in range(len(Q)):
        t0 = INTRO + qi * BL
        for k in range(int(11.0 - 2.8)): aud.append((t0 + 2.8 + k, J('tic'), 0))
        aud.append((t0 + 11.0, J('ding'), 0))
    aud.append((INTRO + BL * len(Q) + 0.3, J('bed'), 0))
    return dict(html=pagina(nome, corpo, js, css, scuro=True), dur=dur, eventi=None, continuo=True, audio=aud, pag=len(Q), pagine_t=[INTRO + qi * BL + 12.5 for qi in range(len(Q))], pag_base=pag), Q

# ---------- GLOSSARIO / RIPASSO FINALE / MAPPA FINALE / COMPITI ----------
def glossario(nome, pag):
    n = 'GLOSSARIO'; d = voci.dur(n); T0 = LEAD
    anc = [f"{t}: {x}" if False else t for t, x in GLOSSARIO]
    # le ancore sono i termini come detti nel testo vocale
    anc = []
    for t, x in GLOSSARIO:
        anc.append("Avitaminosi, ipovitaminosi e ipervitaminosi:" if t.startswith("Avitaminosi") else t + ":")
    tm = voci.tempi(n, anc); T = [(T0 + a, T0 + b) for a, b in tm]; dur = T0 + d + 2.0
    cs = ''.join(f'<div class="g" id="g{i}"><div class="gt">{H.escape(t)}</div><div class="gd">{H.escape(x)}</div></div>' for i, (t, x) in enumerate(GLOSSARIO))
    corpo = f'<div id="lab">GLOSSARIO</div><div id="gg">{cs}</div>{piede(pag, True)}'
    css = '''#lab{position:absolute;left:60px;top:24px;font:800 56px Bri;color:#FFE600}#gg{position:absolute;left:60px;top:108px;width:1800px;display:grid;grid-template-columns:1fr 1fr;gap:12px 24px}
.g{padding:12px 24px;border-radius:14px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.18);opacity:0;box-sizing:border-box;min-height:128px}
.g.on{border-color:#FFE600;background:rgba(255,230,0,.14);box-shadow:0 0 0 6px rgba(255,230,0,.55)}.gt{font:700 32px/1.1 FigB;color:#FFE600}.gd{font:400 29px/1.2 Fig;color:#fff;margin-top:4px}'''
    js = f"const T={json.dumps(T)};function render(t){{bg(t);for(let i=0;i<T.length;i++){{const e=E('g'+i);const p=ease((t-T[i][0]+0.2)/0.5);e.style.opacity=p;e.style.transform='translateY('+(18*(1-p))+'px)';e.classList.toggle('on',t>=T[i][0]&&t<T[i][1])}}}}"
    return dict(html=pagina(nome, corpo, js, css, scuro=True), dur=dur, eventi=None, continuo=True, audio=[(0, J('repaso'), 0), (3.5, voci.wav(n), 0)], pag=1, dur_override=3.5 + d + 2.0, T0=3.5) if False else dict(html=pagina(nome, corpo, js.replace(json.dumps(T), json.dumps([(a + 1.4, b + 1.4) for a, b in T])), css, scuro=True), dur=dur + 1.4, eventi=None, continuo=True, audio=[(0, J('repaso'), 0), (T0 + 1.4, voci.wav(n), 0)], pag=1)
def ripasso_fin(nome, pag):
    n = 'RIPASSO_FINALE'; d = voci.dur(n); T0 = 3.5
    anc = [f"{('Primo','Secondo','Terzo','Quarto','Quinto')[i]} argomento," for i in range(5)]
    tm = voci.tempi(n, anc); T = [(T0 + a, T0 + b) for a, b in tm]; dur = T0 + d + 2.0
    rr = ''.join(f'<div class="r" id="r{i}"><span class="n">{i+1}</span><div><div class="rt">{H.escape(t)}</div><div class="rd">{H.escape(x)}</div></div></div>' for i, (nn, t, x) in enumerate(RIPASSO))
    corpo = f'<div id="lab">RIPASSO FINALE</div><div id="rr">{rr}</div>{piede(pag, True)}'
    css = '''#lab{position:absolute;left:100px;top:36px;font:800 60px Bri;color:#FFE600}#rr{position:absolute;left:100px;top:130px;width:1720px}
.r{display:flex;gap:24px;align-items:flex-start;padding:12px 28px;margin-bottom:12px;border-radius:16px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.18);opacity:0}.r.on{border-color:#FFE600;background:rgba(255,230,0,.14);box-shadow:0 0 0 6px rgba(255,230,0,.55)}
.n{flex:none;width:54px;height:54px;line-height:54px;text-align:center;border-radius:50%;background:#FFE600;color:#0B1530;font:700 32px FigB}.rt{font:700 36px/1.1 FigB;color:#FFE600}.rd{font:400 32px/1.2 Fig;color:#fff;margin-top:2px}'''
    js = f"const T={json.dumps(T)};function render(t){{bg(t);for(let i=0;i<T.length;i++){{const e=E('r'+i);const p=ease((t-T[i][0]+0.2)/0.5);e.style.opacity=p;e.style.transform='translateY('+(18*(1-p))+'px)';e.classList.toggle('on',t>=T[i][0]&&t<T[i][1])}}}}"
    return dict(html=pagina(nome, corpo, js, css, scuro=True), dur=dur, eventi=None, continuo=True, audio=[(0, J('repaso'), 0), (T0, voci.wav(n), 0)], pag=1)
def mappa_fin(nome, pag):
    n = 'MAPPA_FINALE'; d = voci.dur(n); T0 = LEAD
    anc = ["Al centro", "la definizione", "le vitamine liposolubili", "i sali minerali", "l'acqua", "infine"]
    tm = voci.tempi(n, anc); T = [(T0 + a, T0 + b) for a, b in tm]; dur = T0 + d + 4.0 + 0.6
    pos = [(60, 360), (640, 360), (60, 700), (640, 700), (1200, 520)]
    cols = ['pag', 'cel', 'men', 'lil', 'pag']
    pos = [(80, 330, 470, 150), (80, 640, 470, 150), (1370, 330, 470, 150), (1370, 640, 470, 150), (725, 760, 470, 190)]
    rx, ry, rw, rh = 660, 400, 600, 150
    nodes = f'<div class="n root" id="root" style="left:{rx}px;top:{ry}px;width:{rw}px;height:{rh}px;background:{COL["pes"][0]};border-color:{COL["pes"][1]}"><span>{H.escape(TITOLO)}</span></div>'
    lines = '<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><g stroke="#0B1530" stroke-width="5" fill="none" stroke-linecap="round">'
    cx, cy = rx + rw / 2, ry + rh / 2
    ends = [(550, 405), (550, 715), (1370, 405), (1370, 715), (960, 760)]
    starts = [(rx, ry + 40), (rx, ry + rh - 40), (rx + rw, ry + 40), (rx + rw, ry + rh - 40), (cx, ry + rh)]
    for i, (a, b) in enumerate(zip(starts, ends)):
        lines += f'<path id="l{i}" d="M{a[0]},{a[1]} L{b[0]},{b[1]}" pathLength="1" style="stroke-dasharray:1;stroke-dashoffset:1"/>'
    for i, (x, y, w, h) in enumerate(pos):
        fill, brd = COL[cols[i]]
        nodes += f'<div class="n head" id="h{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{fill};border-color:{brd}"><span>{H.escape(MAPPA_FIN["rami"][i])}</span></div>'
    lines += '</g></svg>'
    corpo = f'<div class="k">MAPPA DELLA LEZIONE</div><div class="rule"></div>{legenda()}{lines}{nodes}{piede(pag)}'
    css = '''.n{position:absolute;box-sizing:border-box;border:5px solid;border-radius:16px;opacity:0;color:#0B1530;display:flex;align-items:center;justify-content:center;text-align:center;padding:8px 18px}
.root{font:800 56px/1.1 Bri}.head{font:700 34px/1.2 FigB}.n.hl{box-shadow:0 0 0 8px #FFE600}'''
    js = f'''const T={json.dumps(T)};function render(t){{bg(t);const r=E('root');fadeIn(r,T[0][0]-0.2,t,0.6);r.classList.toggle('hl',t>=T[0][0]&&t<T[0][1]);
 for(let i=0;i<5;i++){{const h=E('h'+i),L=E('l'+i);const a=T[i+1][0];fadeIn(h,a-0.3,t,0.5);L.style.strokeDashoffset=1-ease((t-a+0.4)/0.5);h.classList.toggle('hl',t>=a&&t<T[i+1][1])}}}}'''
    return dict(html=pagina(nome, corpo, js, css), dur=dur, eventi=None, continuo=True, audio=[(0, J('trans'), 0), (T0, voci.wav(n), 0), (T0 + d + 0.2, J('bed'), 0)], pag=1, finale_t=dur - 1.0)
def compiti(nome, pag):
    n = 'COMPITI'; d = voci.dur(n); T0 = 3.6 + 0.4
    ordn = ("Primo", "Secondo", "Terzo", "Quarto", "Quinto")
    anc = [f"{o} compito." for o in ordn] + [COMPITI_CHIUSURA]
    tm = voci.tempi(n, anc); T = [(T0 + a, T0 + b) for a, b in tm]; dur = T0 + d + 2.0
    cs = ''.join(f'<div class="c" id="c{i}"><div class="cn">COMPITO {i+1}</div>{H.escape(t)}</div>' for i, t in enumerate(COMPITI))
    corpo = f'<div class="foot" id="foot"></div><div id="lab">COMPITI</div><div id="sub">Compiti</div>{cs}<div class="c" id="c5" style="font:700 52px/1.3 FigB;text-align:center">{H.escape(COMPITI_CHIUSURA)}</div>{piede(pag, True)}'
    css = '''#lab{position:absolute;left:0;right:0;top:400px;text-align:center;font:800 170px Bri;color:#fff;opacity:0}
.c{position:absolute;left:140px;top:200px;width:1640px;box-sizing:border-box;padding:34px 44px;border-radius:20px;background:rgba(255,255,255,.1);border:4px solid #FFE600;box-shadow:0 0 0 8px rgba(255,230,0,.55);font:500 44px/1.35 FigS;color:#fff;opacity:0}
.cn{font:700 30px FigB;letter-spacing:.2em;color:#FFE600;margin-bottom:14px}#c5{top:380px}'''
    js = f'''const T={json.dumps(T)},IN={T0};function render(t){{bg(t);E('lab').style.opacity=ease((t-0.2)/0.6)*(1-ease((t-IN+0.7)/0.5));
 let cur=0;for(let i=0;i<6;i++){{const e=E('c'+i);const a=T[i][0]-0.2,b=T[i][1]+0.1;const vis=t>=a&&t<b+0.4;e.style.opacity=vis?ease((t-a)/0.5)*(1-ease((t-b)/0.4)):0;if(t>=a)cur=i}}E('foot').textContent='{MAT} · Pagina '+({pag}+cur);}}'''
    return dict(html=pagina(nome, corpo.replace('<div id="sub">Compiti</div>', ''), js, css, scuro=True), dur=dur, eventi=None, continuo=True, audio=[(0.3, J('titolo'), 0), (T0, voci.wav(n), 0)], pag=1, pagine_t=[T[i][0] + 2.0 for i in range(6)])

def finalizza(sc, scuro=False):
    """aggiunge il velo di dissolvenza (0,35 s) in apertura e chiusura e i tempi di animazione"""
    h = open(sc['html'], encoding='utf-8').read(); dur = sc['dur']
    veil = f'<div id="veil" style="position:absolute;left:0;top:0;width:1920px;height:1080px;background:#0B1530;z-index:9999;opacity:1;pointer-events:none"></div><script>(function(){{const D={dur:.3f};const r=render;window.render=render=function(t){{r(t);const a=Math.max(0,1-t/0.35),b=Math.max(0,1-(D-t)/0.35);document.getElementById("veil").style.opacity=Math.max(a,b)}}}})();</script>'
    h = h.replace('</body>', veil + '</body>'); open(sc['html'], 'w', encoding='utf-8').write(h)
    if not sc.get('continuo'): sc['eventi'] = list(sc.get('eventi') or []) + [0.0, dur - 0.45]
    return sc
