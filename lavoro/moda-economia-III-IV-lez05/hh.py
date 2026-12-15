# -*- coding: utf-8 -*-
import json, html as H
MATERIA_UP = "ECONOMIA E MARKETING DELLE AZIENDE DELLA MODA"
CSS = """
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigM;src:url(file:///root/.fonts/Figtree-Medium.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
*{box-sizing:border-box}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Fig}
body.tr{background:transparent}
.k{position:absolute;left:60px;top:34px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF;white-space:nowrap}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:22px;font:600 20px FigS;color:#2060AF;letter-spacing:.05em}
.t{font-family:Bri;font-weight:800;color:#2060AF}
b{font-family:FigB;font-weight:700}
"""
def esc(t): return H.escape(t, quote=False)
def page(body, extra_css="", cls="", js=""):
    if 'tr' in cls: extra_css += "html{background:transparent!important}"
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{extra_css}</style></head><body class='{cls}'>{body}<script>{js}</script></body></html>"

# ---------------- slide con la prof ----------------
SL_CSS = """
.tt{position:absolute;left:60px;top:104px;width:1330px;font:800 56px/1.08 Bri;color:#2060AF}
.cards{position:absolute;left:60px;width:1330px;display:flex;flex-direction:column;gap:26px}
.card{border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;padding:20px 30px;font:400 40px/1.42 Fig;color:#0B1530;box-shadow:0 6px 18px rgba(80,90,110,.18);position:relative}
.card.on{border-color:#2060AF;background:#fff;box-shadow:0 0 0 7px #FFE600, 0 6px 18px rgba(80,90,110,.18)}
.card.off{opacity:.62}
.dot{position:absolute;left:-3px;top:-3px;width:26px;height:26px;border-radius:50%;background:#FFE600;border:3px solid #2060AF;transform:translate(-45%,-45%)}
.band{position:absolute;left:1470px;top:440px;width:420px;background:#FFE600;padding:12px 16px;text-align:center;border-radius:6px;box-shadow:0 5px 14px rgba(80,90,110,.3)}
.band .n{font:700 31px FigB;color:#0B1530}.band .m{font:600 21px/1.2 FigS;color:#0B1530;margin-top:4px}
.kw{position:absolute;left:1470px;top:600px;width:420px}
.kw h4{margin:0 0 12px;font:700 22px FigB;letter-spacing:.12em;color:#2060AF}
.kw div{font:600 30px/1.2 FigS;background:#E8F0FB;border-radius:10px;padding:8px 16px;margin-bottom:10px;color:#0B1530}
"""
def slide_html(arg_t, sl, nvis, act, alpha, pag, ncards=None):
    cards = ""
    for i, c in enumerate(sl["cards"]):
        if i > nvis - 1: continue
        on = (i == act)
        op = alpha if i == nvis - 1 and alpha < 1 else None
        st = f"opacity:{op}" if op is not None else ""
        cards += f"<div class='card {'on' if on else 'off'}' style='{st}'>{'<div class=dot></div>' if on else ''}{esc(c[2])}</div>"
    kw = "".join(f"<div>{esc(k)}</div>" for k in sl["kw"][:5])
    body = (f"<div class='k'>PRODOTTO · {esc(arg_t.upper())}</div><div class='rule'></div>"
            f"<div class='tt'>{esc(sl['titolo'])}</div><div class='cards' style='top:{250 if len(sl['titolo'])>34 else 190}px'>{cards}</div>"
            f"<div class='band'><div class='n'>Prof.ssa Piera Caputi</div><div class='m'>Economia e marketing delle aziende della moda</div></div>"
            f"<div class='kw'><h4>PAROLE CHIAVE</h4>{kw}</div>"
            f"<div class='foot'>ECONOMIA E MARKETING DELLE AZIENDE DELLA MODA · Pagina {pag}</div>")
    return page(body, SL_CSS)

# ---------------- mappa BES ----------------
COL = {"pesca": ("#FFDCC8", "#C2410C"), "celeste": ("#DBEAFE", "#1D4ED8"), "paglia": ("#FFF1BF", "#A16207"),
       "menta": ("#DDF3E4", "#15803D"), "lilla": ("#EBDDFB", "#7E22CE")}
MAP_CSS = """
.q{position:absolute;left:60px;top:92px;width:1800px;font:600 34px/1.25 FigS;color:#0B1530}
.leg{position:absolute;right:60px;top:26px;display:flex;gap:18px;font:600 20px FigS}
.leg span{display:flex;align-items:center;gap:7px}.leg i{display:inline-block;width:26px;height:18px;border-radius:5px;border:3px solid}
.nd{position:absolute;border-radius:18px;border:4px solid;padding:14px 20px;opacity:0;transition:none}
.nd.c{font:800 44px/1.15 Bri;text-align:center;display:flex;align-items:center;justify-content:center;color:#0B1530}
.nd.l{font:700 36px/1.2 FigB;text-align:center;display:flex;align-items:center;justify-content:center;color:#0B1530}
.nd.d{font:400 34px/1.3 Fig;color:#0B1530;text-align:left}
.nd.d p{margin:0 0 6px}
.nd.on{box-shadow:0 0 0 9px #FFE600;background:#FFF9C2 !important}
svg{position:absolute;left:0;top:0;width:1920px;height:1080px}
.nota{position:absolute;left:230px;top:30px;font:700 22px FigB;letter-spacing:.06em;color:#2060AF}
"""
LEG = "".join(f"<span><i style='background:{COL[c][0]};border-color:{COL[c][1]}'></i>{t}</span>" for c, t in
              [("pesca", "concetto centrale"), ("celeste", "date e sequenze"), ("paglia", "parole chiave"), ("menta", "esempi e opere"), ("lilla", "conseguenze")])
MAP_JS = """
const D=%s;
const NS='http://www.w3.org/2000/svg';
const svg=document.getElementById('sv');
const nodes=[];
function mk(cls,col,html){const e=document.createElement('div');e.className='nd '+cls;e.style.background=COLS[col][0];e.style.borderColor=COLS[col][1];e.innerHTML=html;document.body.appendChild(e);return e}
const COLS=%s;
const c=mk('c','pesca',D.centro);c.style.width='1500px';c.style.left='210px';c.style.top='200px';c.style.height='96px';
nodes.push({e:c,k:'c'});
const n=D.rami.length,gap=28;let W=Math.min(860,(1840-(n-1)*gap)/n);const tot=n*W+(n-1)*gap;let x0=(1920-tot)/2;
D.rami.forEach((r,i)=>{
 const x=x0+i*(W+gap);
 const l=mk('l',r.c,r.t);l.style.left=x+'px';l.style.top='372px';l.style.width=W+'px';l.style.height='100px';
 const d=mk('d',r.c,r.det.map(s=>'<p>'+s+'</p>').join(''));d.style.left=x+'px';d.style.top='526px';d.style.width=W+'px';
 nodes.push({e:l,k:'l',i:i});nodes.push({e:d,k:'d',i:i});
});
function ln(x1,y1,x2,y2){const l=document.createElementNS(NS,'line');l.setAttribute('x1',x1);l.setAttribute('y1',y1);l.setAttribute('x2',x2);l.setAttribute('y2',y2);l.setAttribute('stroke','#0B1530');l.setAttribute('stroke-width','5');l.setAttribute('stroke-linecap','round');svg.appendChild(l);return l}
function arrow(x,y1,y2){const g=document.createElementNS(NS,'g');const l=ln(x,y1,x,y2-14);g.appendChild(l);const p=document.createElementNS(NS,'polygon');p.setAttribute('points',(x-11)+','+(y2-16)+' '+(x+11)+','+(y2-16)+' '+x+','+y2);p.setAttribute('fill','#0B1530');g.appendChild(p);svg.appendChild(g);return g}
const cb=296,busY=334;
const lines=[];
nodes.forEach((o,idx)=>{
 const r=o.e.getBoundingClientRect();
 if(o.k==='l'){const cx=r.left+r.width/2;const g=document.createElementNS(NS,'g');
   const a=ln(960,cb,960,busY);g.appendChild(a);const b=ln(960,busY,cx,busY);g.appendChild(b);
   svg.removeChild(a);svg.removeChild(b);svg.appendChild(g);
   const ar=arrow(cx,busY,r.top);svg.removeChild(ar);g.appendChild(ar);
   lines[idx]=g;}
 if(o.k==='d'){const cx=r.left+r.width/2;const lr=nodes[idx-1].e.getBoundingClientRect();lines[idx]=arrow(cx,lr.bottom,r.top);}
});
lines.forEach(g=>{if(g)g.style.opacity=0});
function setState(nvis,act){
 nodes.forEach((o,i)=>{o.e.style.opacity=i<nvis?1:0;o.e.classList.toggle('on',i===act);if(lines[i])lines[i].style.opacity=i<nvis?1:0});
}
"""
def map_html(m):
    d = {"centro": m["centro"], "rami": [{"t": r["t"], "c": r["c"], "det": r["det"]} for r in m["rami"]]}
    body = (f"<div class='k'>MAPPA</div><div class='leg'>{LEG}</div><div class='rule'></div><div class='q'>{esc(m['domanda'])}</div><svg id='sv'></svg>"
            + (f"<div class='nota'>{esc(m['nota'])}</div>" if m.get("nota") else ""))
    return page(body, MAP_CSS, js=MAP_JS % (json.dumps(d, ensure_ascii=False), json.dumps(COL)))

# ---------------- schede (testo su sfondo blu animato, trasparente) ----------------
SC_CSS = """
body{background:transparent}
.sk{position:absolute;left:0;right:0;text-align:center;font:700 30px FigB;letter-spacing:.22em;color:#FFE600}
.sb{position:absolute;left:0;right:0;text-align:center;font:800 100px/1.1 Bri;color:#fff;padding:0 140px}
.sl{position:absolute;left:0;right:0;text-align:center;font:600 30px FigS;color:#BFD2F2;letter-spacing:.06em}
.li{position:absolute;left:180px;width:1560px;font:600 52px/1.3 FigS;color:#fff;display:flex;gap:26px;align-items:flex-start}
.li i{flex:none;margin-top:20px;width:22px;height:22px;border-radius:50%;background:#7C93C4}
.li.on{color:#fff}.li.on i{background:#FFE600;box-shadow:0 0 0 7px rgba(255,230,0,.35)}.li.off{opacity:.55}
.gl{position:absolute;left:180px;width:1560px;padding:22px 34px;border-radius:18px;background:rgba(255,255,255,.1);border:3px solid rgba(255,255,255,.25);font:400 44px/1.3 Fig;color:#fff}
.gl b{color:#FFE600;font:700 48px FigB;display:block;margin-bottom:6px}
.gl.on{border-color:#FFE600;box-shadow:0 0 0 7px rgba(255,230,0,.4);background:rgba(255,255,255,.18)}
.gl.off{opacity:.6}
.lw{position:absolute;left:60px;bottom:24px;font:600 20px FigS;color:#BFD2F2;letter-spacing:.05em}
"""
def scheda_titolo(arg_t):
    return page(f"<div class='sk' style='top:330px'>ARGOMENTO</div><div class='sb' style='top:390px'>{esc(arg_t)}</div>"
                f"<div class='lw'>{MATERIA_UP}</div>", SC_CSS, "tr")
def scheda_semplice(k, titolo, sub=None):
    return page(f"<div class='sk' style='top:360px'>{esc(k)}</div><div class='sb' style='top:420px'>{esc(titolo)}</div>"
                + (f"<div class='sl' style='top:640px'>{esc(sub)}</div>" if sub else "") + f"<div class='lw'>{MATERIA_UP}</div>", SC_CSS, "tr")
def scheda_lista(k, titolo, righe, att, nvis, top=250, alpha=1.0, size=None):
    st = f"font-size:{size}px;" if size else ""
    h = ""
    for i, r in enumerate(righe):
        on = i == att
        op = 0 if i >= nvis else (alpha if (i == nvis - 1 and alpha < 1) else 1)
        h += f"<div class='li {'on' if on else 'off'}' style='position:relative;{st}opacity:{op}'><i></i><span>{r}</span></div>"
    return page(f"<div class='sk' style='top:70px'>{esc(k)}</div><div class='sb' style='top:110px;font-size:64px'>{esc(titolo)}</div><div style='position:absolute;left:0;top:{top}px;width:1920px;display:flex;flex-direction:column;gap:30px'>{h}</div><div class='lw'>{MATERIA_UP}</div>", SC_CSS+".li{left:auto;margin-left:180px}", "tr")
def re_strip(t):
    import re
    return re.sub(r"<[^>]+>", "", t)
def scheda_glossario(pagine_voci, att, nvis, alpha=1.0):
    h = ""
    for i, (t, d) in enumerate(pagine_voci):
        on = i == att; op = 0 if i >= nvis else (alpha if (i == nvis - 1 and alpha < 1) else 1)
        h += f"<div class='gl {'on' if on else 'off'}' style='position:relative;margin-left:180px;opacity:{op}'><b>{esc(t)}</b>{esc(d)}</div>"
    return page(f"<div class='sk' style='top:70px'>GLOSSARIO</div><div class='sb' style='top:110px;font-size:64px'>Le parole della lezione</div><div style='position:absolute;left:0;top:230px;width:1920px;display:flex;flex-direction:column;gap:24px'>{h}</div><div class='lw'>{MATERIA_UP}</div>", SC_CSS, "tr")

# ---------------- approfondimento (strato trasparente a destra) ----------------
AP_CSS = """
body{background:transparent}
.ak{position:absolute;left:1000px;top:120px;font:700 26px FigB;letter-spacing:.16em;color:#C2410C}
.ah{position:absolute;left:1000px;top:166px;width:860px;font:800 52px/1.1 Bri;color:#2060AF}
.ac{position:absolute;left:1000px;width:860px;padding:20px 28px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:600 36px/1.32 FigS;color:#0B1530;box-shadow:0 6px 18px rgba(80,90,110,.18)}
.ac.on{border-color:#2060AF;background:#fff;box-shadow:0 0 0 7px #FFE600,0 6px 18px rgba(80,90,110,.18)}
.ac.off{opacity:.65}
.foot{position:absolute;left:60px;bottom:22px;font:600 20px FigS;color:#2060AF;letter-spacing:.05em}
"""
def approf_layer(titolo, chips, nvis, att, alpha=1.0):
    h = ""
    for i, c in enumerate(chips):
        on = i == att; op = 0 if i >= nvis else (alpha if (i == nvis - 1 and alpha < 1) else 1)
        h += f"<div class='ac {'on' if on else 'off'}' style='position:relative;left:auto;opacity:{op}'>{esc(c)}</div>"
    return page(f"<div class='ak'>APPROFONDIMENTO</div><div class='ah'>{esc(titolo)}</div><div style='position:absolute;left:1000px;top:{360 if len(titolo)>22 else 320}px;width:860px;display:flex;flex-direction:column;gap:26px'>{h}</div>", AP_CSS, "tr")

# ---------------- copertina (testo trasparente) ----------------
CV_CSS = """
body{background:transparent}
.ck{position:absolute;left:100px;top:100px;font:700 28px FigB;letter-spacing:.2em;color:#FFE600}
.ct{position:absolute;left:100px;top:160px;font:800 190px/1 Bri;color:#fff}
.cm{position:absolute;left:100px;top:380px;width:900px;font:600 36px/1.25 FigS;color:#BFD2F2}
.cl{position:absolute;left:100px;top:520px;width:1000px;font:600 36px/1.3 FigS;color:#fff}
.cl div{margin-bottom:14px;display:flex;gap:18px;opacity:0}.cl i{flex:none;margin-top:14px;width:16px;height:16px;border-radius:50%;background:#FFE600}
"""
def copertina(argomenti, nvis):
    l = "".join(f"<div style='opacity:{1 if i < nvis else 0}'><i></i>{esc(t)}</div>" for i, t in enumerate(argomenti))
    return page(f"<div class='ck'>VIDEOLEZIONE</div><div class='ct'>{esc('Prodotto')}</div><div class='cm'>Economia e marketing delle aziende della moda</div><div class='cl'>{l}</div>", CV_CSS, "tr")

# ---------------- mappa finale ----------------
MF_CSS = """
.q{position:absolute;left:60px;top:92px;font:600 34px FigS}
.leg{position:absolute;right:60px;top:26px;display:flex;gap:18px;font:600 20px FigS}
.leg span{display:flex;align-items:center;gap:7px}.leg i{display:inline-block;width:26px;height:18px;border-radius:5px;border:3px solid}
.nd{position:absolute;border-radius:18px;border:4px solid;display:flex;align-items:center;justify-content:center;text-align:center;padding:10px 18px;font:700 38px/1.2 FigB;color:#0B1530}
.nd.c{font:800 64px Bri}
.nd.on{box-shadow:0 0 0 9px #FFE600;background:#FFF9C2 !important}
svg{position:absolute;left:0;top:0;width:1920px;height:1080px}
"""
def mappa_finale(titoli, nvis, act):
    cols = ["celeste", "celeste", "paglia", "paglia", "menta", "menta", "lilla", "lilla"]
    nodes = ""; lines = ""
    cx0, cx1, cy0, cy1 = 700, 1220, 440, 640
    c = COL["pesca"]
    nodes += f"<div class='nd c' style='left:{cx0}px;top:{cy0}px;width:{cx1-cx0}px;height:{cy1-cy0}px;background:{c[0]};border-color:{c[1]}'>Prodotto</div>"
    for i, t in enumerate(titoli):
        left = i < 4; row = i % 4; y = 150 + row * 215; x = 60 if left else 1360
        vis = 1 if i < nvis - 1 else 0
        col = COL[cols[i]]; on = (i == act)
        nodes += f"<div class='nd{' on' if on else ''}' style='left:{x}px;top:{y}px;width:500px;height:150px;background:{col[0]};border-color:{col[1]};opacity:{vis}'>{esc(t)}</div>"
        if vis:
            x1, y1 = (cx0, 540) if left else (cx1, 540); x2 = x + 500 if left else x
            lines += f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y+75}' stroke='#0B1530' stroke-width='5' stroke-linecap='round'/>"
    leg = LEG
    return page(f"<div class='k'>MAPPA DELLA LEZIONE</div><div class='leg'>{leg}</div><div class='rule'></div><svg>{lines}</svg>{nodes}", MF_CSS)

# ---------------- compiti ----------------
CP_CSS = """
.tt{position:absolute;left:60px;top:104px;font:800 70px Bri;color:#2060AF}
.cards{position:absolute;left:60px;top:230px;width:1800px;display:flex;flex-direction:column;gap:28px}
.card{border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;padding:22px 34px;font:400 40px/1.42 Fig;color:#0B1530;box-shadow:0 6px 18px rgba(80,90,110,.18)}
.card.on{border-color:#2060AF;background:#fff;box-shadow:0 0 0 7px #FFE600,0 6px 18px rgba(80,90,110,.18)}
.card.off{opacity:.62}
.fin{position:absolute;left:120px;right:120px;top:360px;text-align:center;font:800 64px/1.2 Bri;color:#2060AF}
"""
def compiti_html(cards, att, nvis, alpha=1.0, final=None):
    if final:
        return page(f"<div class='k'>COMPITI</div><div class='rule'></div><div class='fin'>{esc(final)}</div><div class='foot'>{MATERIA_UP}</div>", CP_CSS)
    h = ""
    for i, c in enumerate(cards):
        on = i == att; op = 0 if i >= nvis else (alpha if (i == nvis - 1 and alpha < 1) else 1)
        h += f"<div class='card {'on' if on else 'off'}' style='opacity:{op}'>{esc(c)}</div>"
    return page(f"<div class='k'>COMPITI</div><div class='rule'></div><div class='tt'>Rispondi alle domande</div><div class='cards' style='top:230px'>{h}</div><div class='foot'>{MATERIA_UP}</div>", CP_CSS)
