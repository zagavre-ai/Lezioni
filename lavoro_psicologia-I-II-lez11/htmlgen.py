# -*- coding: utf-8 -*-
import html, json
LOGO="file:///home/user/Lezioni/kit/docenti/Telesio_logo_blu.svg"
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1920px;height:1080px;overflow:hidden}
body{font-family:'Figtree',sans-serif;color:#0B1530;position:relative}
.logo{position:absolute;left:60px;top:34px;height:62px}
.lab{font-family:'Figtree';font-weight:700;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:#2060AF}
.foot{position:absolute;bottom:26px;font-weight:700;font-size:24px;color:#5B6B8C}
h1{font-family:'Bricolage Grotesque';font-weight:800;color:#2060AF}
b{font-weight:800}
"""
def esc(s): return html.escape(s, quote=False)

def page(body, css="", bg="#fff"):
    return f"<!doctype html><meta charset=utf-8><style>{CSS}body{{background:{bg}}}{css}</style><body>{body}</body>"

def band():
    return ("<div style='position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:6px;background:#E9EDF5;box-shadow:0 14px 34px rgba(60,72,100,.35)'></div>"
            "<div style='position:absolute;left:1428px;top:457px;width:412px;height:84px;background:#FFE600;padding:12px 16px;box-shadow:0 14px 28px rgba(60,72,100,.25)'>"
            "<div style='font-weight:800;font-size:30px;line-height:1.15'>Giorgio Mazzotti</div>"
            "<div style='font-weight:700;font-size:21px;letter-spacing:.06em;text-transform:uppercase;margin-top:4px'>Prof. di Psicologia</div></div>")

def slide(titolo, cards, lit, pagina, kw, sotto="", arg=0, box=True):
    cs = []
    for i, c in enumerate(cards):
        on = (lit == i); dim = (lit is not None and not on)
        st = ("border:5px solid #FFE600;background:#FFFCE0;box-shadow:0 10px 26px rgba(60,72,100,.28)" if on else
              ("border:2px solid #DDE3EF;background:#fff;opacity:.5;box-shadow:0 6px 16px rgba(60,72,100,.12)" if dim else
               "border:2px solid #DDE3EF;background:#fff;box-shadow:0 8px 20px rgba(60,72,100,.18)"))
        dot = "<span style='position:absolute;left:22px;top:30px;width:24px;height:24px;border-radius:50%;background:#FFE600;box-shadow:0 0 0 3px #0B1530 inset'></span>" if on else ""
        cs.append(f"<div class=card style='{st}'>{dot}{c}</div>")
    kws = "".join(f"<span class=kw>{esc(k)}</span>" for k in kw[:5])
    sub = f"<div class=sub>{esc(sotto)}</div>" if sotto else ""
    body = (f"<img class=logo src='{LOGO}'>"
      f"<div class=lab style='position:absolute;left:60px;top:112px'>Argomento {arg}</div>"
      f"<h1 style='position:absolute;left:60px;top:146px;width:1320px;font-size:54px;line-height:1.08'>{titolo}</h1>"
      f"<div id=cards style='position:absolute;left:60px;top:{300 if len(titolo)>46 else 262}px;width:1320px;display:flex;flex-direction:column;gap:22px'>{sub}{''.join(cs)}</div>"
      + (band() if box else "") +
      "<div style='position:absolute;left:1428px;top:575px;width:412px'><div class=lab style='font-size:22px;margin-bottom:12px'>Parole chiave</div>"
      f"<div style='display:flex;flex-wrap:wrap;gap:10px'>{kws}</div></div>"
      f"<div class=foot style='left:60px'>Psicologia</div><div class=foot style='right:80px'>Pagina {pagina}</div>")
    css = (".card{position:relative;border-radius:22px;padding:24px 32px 24px 74px;font-size:40px;line-height:1.3;font-weight:500}"
           ".sub{font-weight:700;font-size:30px;color:#2060AF;margin-bottom:-4px}"
           ".kw{background:#EAF1FB;color:#0B1530;border-radius:14px;padding:8px 16px;font-weight:700;font-size:28px}")
    return page(body, css)

def cover(box=True, lit=None):
    args = "".join(f"<li style='{'background:#FFF3B0;border-radius:10px;font-weight:800' if lit==i else ''}'>{esc(a)}</li>" for i,a in enumerate(__import__('dati').ARGOMENTI))
    body = (f"<img class=logo src='{LOGO}'>"
      "<div class=lab style='position:absolute;left:60px;top:150px'>Psicologia · Videolezione</div>"
      "<h1 style='position:absolute;left:60px;top:200px;width:1340px;font-size:118px;line-height:1;color:#0B1530;white-space:nowrap'>La comunicazione</h1>"
      "<div style='position:absolute;left:60px;top:470px;width:1180px;background:#fff;border-radius:26px;padding:34px 44px;box-shadow:0 16px 40px rgba(60,72,100,.25)'>"
      "<div class=lab style='margin-bottom:18px'>Argomenti</div>"
      f"<ol style='font-size:42px;line-height:1.45;font-weight:600;padding-left:50px'>{args}</ol></div>"
      + (band() if box else "") +
      "<div class=foot style='left:60px'>Psicologia</div><div class=foot style='right:80px'>Pagina 1</div>")
    return page(body)

# ---------- schede blu (overlay trasparente su sfondo animato)
BCSS = (".w{color:#fff} .gold{color:#FFC93C}"
 ".item{display:flex;align-items:center;gap:26px;border-radius:24px;padding:22px 34px;font-size:42px;line-height:1.28;font-weight:600;background:rgba(255,255,255,.10);border:3px solid rgba(255,255,255,.18);color:#fff}"
 ".item.on{background:rgba(255,255,255,.2);border:4px solid #FFE600;box-shadow:0 0 36px rgba(255,230,0,.35)}"
 ".num{flex:none;width:58px;height:58px;border-radius:50%;background:#FFE600;color:#0B1530;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:32px}"
 ".lg{position:absolute;left:60px;top:34px;height:62px;filter:brightness(0) invert(1)}")
def blue(body, css=""):
    return page(f"<img class=lg src='{LOGO}'>"+body, BCSS+css, bg="transparent")

def titolo(n, tit):
    segs = "".join(f"<div style='flex:1;height:8px;border-radius:4px;background:{'#FFC93C' if i<n else 'rgba(255,255,255,.2)'}'></div>" for i in range(4))
    return blue(f"<div style='position:absolute;right:60px;top:80px;font-family:Bricolage Grotesque;font-weight:800;font-size:760px;line-height:1;color:transparent;-webkit-text-stroke:3px rgba(255,255,255,.18)'>0{n}</div>"
      f"<div class='lab gold' style='position:absolute;left:150px;top:380px;color:#FFC93C;font-size:30px'>Argomento {n} / 4</div>"
      f"<h1 class=w style='position:absolute;left:150px;top:430px;width:1250px;color:#fff;font-size:104px;line-height:1.05'>{esc(tit)}</h1>"
      f"<div style='position:absolute;left:150px;top:900px;width:900px;display:flex;gap:10px'>{segs}</div>")

def approf(n, tit, items, k):
    its = "".join(f"<div class='item{' on' if i==k-1 else ''}'><span class=num>{i+1}</span><span>{x}</span></div>" for i,x in enumerate(items[:k]))
    return blue(f"<div class=lab style='position:absolute;left:150px;top:150px;color:#FFC93C;font-size:30px'>Approfondimento</div>"
      f"<h1 style='position:absolute;left:150px;top:196px;width:1650px;color:#fff;font-size:62px;line-height:1.05'>{esc(tit)}</h1>"
      f"<div style='position:absolute;left:150px;top:330px;width:1620px;display:flex;flex-direction:column;gap:22px'>{its}</div>")

def pill(tit, lines, k):
    its = "".join(f"<div class='item{' on' if i==k-1 else ''}'><span class=num>{i+1}</span><span>{x}</span></div>" for i,x in enumerate(lines[:k]))
    return blue(f"<div class=lab style='position:absolute;left:150px;top:150px;color:#FFC93C;font-size:30px'>Pillola di ripasso</div>"
      f"<h1 style='position:absolute;left:150px;top:194px;width:1600px;color:#fff;font-size:92px;line-height:1.02'>RIPASSO</h1>"
      f"<div style='position:absolute;left:150px;top:312px;font-size:44px;font-weight:700;color:#FFC93C'>{esc(tit.split(' · ',1)[1])}</div>"
      f"<div style='position:absolute;left:150px;top:400px;width:1620px;display:flex;flex-direction:column;gap:20px'>{its}</div>")

def quiz(n, tit):
    return blue(f"<div class=lab style='position:absolute;left:150px;top:330px;color:#FFC93C;font-size:30px'>Pausa del video · Quiz</div>"
      f"<h1 style='position:absolute;left:150px;top:380px;color:#fff;font-size:150px;line-height:1'>Quiz {n}</h1>"
      f"<div style='position:absolute;left:150px;top:560px;width:1300px;font-size:56px;font-weight:700;color:#FFC93C;line-height:1.15'>{esc(tit)}</div>"
      "<div style='position:absolute;left:150px;top:790px;background:rgba(255,255,255,.12);border-radius:18px;padding:18px 30px;font-size:36px;font-weight:600;color:#fff'>5 domande · serve almeno l’80% per continuare</div>"
      "<div style='position:absolute;right:190px;top:400px;width:260px;height:260px;border:8px solid #FFC93C;border-radius:50%;display:flex;align-items:center;justify-content:center'><div style='width:0;height:0;border-left:90px solid #FFC93C;border-top:55px solid transparent;border-bottom:55px solid transparent;margin-left:24px'></div></div>")

def verifica(k=0):
    return blue("<div class=lab style='position:absolute;left:150px;top:330px;color:#FFC93C;font-size:30px'>Pausa del video · Verifica</div>"
      "<h1 style='position:absolute;left:150px;top:380px;color:#fff;font-size:130px;line-height:1'>Verifica finale</h1>"
      "<div style='position:absolute;left:150px;top:600px;width:1300px;font-size:54px;font-weight:700;color:#FFC93C;line-height:1.15'>La comunicazione</div>"
      "<div style='position:absolute;left:150px;top:790px;background:rgba(255,255,255,.12);border-radius:18px;padding:18px 30px;font-size:36px;font-weight:600;color:#fff'>10 domande · serve almeno l’80% per continuare</div>")

def gloss(G, k):
    its = "".join(f"<div class='item{' on' if i==k-1 else ''}' style='flex-direction:column;align-items:flex-start;gap:4px;padding:16px 28px'><span style='font-family:Bricolage Grotesque;font-weight:800;font-size:44px;color:#FFC93C'>{esc(t)}</span><span style='font-size:34px;line-height:1.2'>{esc(d)}</span></div>" for i,(t,d,_) in enumerate(G[:k]))
    return blue("<div class=lab style='position:absolute;left:150px;top:130px;color:#FFC93C;font-size:30px'>Parole da ricordare</div>"
      "<h1 style='position:absolute;left:150px;top:170px;color:#fff;font-size:84px'>Glossario</h1>"
      f"<div style='position:absolute;left:150px;top:300px;width:1620px;display:grid;grid-template-columns:1fr 1fr;gap:16px 24px'>{its}</div>")

def riep(k):
    from dati2 import RIEP
    its = "".join(f"<div class='item{' on' if i==k-1 else ''}'><span class=num>{n}</span><span><b>{esc(t)}</b><br><span style='font-size:34px;font-weight:500'>{esc(s)}</span></span></div>" for i,(n,t,s,_) in enumerate(RIEP[:k]))
    return blue("<div class=lab style='position:absolute;left:150px;top:150px;color:#FFC93C;font-size:30px'>La comunicazione</div>"
      "<h1 style='position:absolute;left:150px;top:196px;color:#fff;font-size:100px;line-height:1'>RIPASSO <span class=gold>FINALE</span></h1>"
      f"<div style='position:absolute;left:150px;top:420px;width:1620px;display:flex;flex-direction:column;gap:22px'>{its}</div>")

def compiti_intro():
    return blue("<h1 style='position:absolute;left:0;width:1920px;text-align:center;top:400px;color:#fff;font-size:240px'>Compiti</h1>"
      "<div style='position:absolute;left:0;width:1920px;text-align:center;top:690px;font-size:46px;font-weight:700;color:#FFC93C'>Da svolgere dopo la lezione</div>")

def compiti(k, ult=False):
    x = COMP_TXT[k] if k is not None else ""
    cs = ""
    if k is not None:
        cs = (f"<div class='item on' style='align-items:flex-start;font-size:40px;line-height:1.3'><span class=num>{k+1}</span><span>{esc(x)}</span></div>")
    fin = ("<div style='position:absolute;left:150px;top:830px;width:1620px;font-size:46px;font-weight:800;color:#FFC93C;line-height:1.2'>Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.</div>" if ult else "")
    return blue("<div class=lab style='position:absolute;left:150px;top:150px;color:#FFC93C;font-size:30px'>Compiti</div>"
      f"<div style='position:absolute;left:150px;top:230px;width:1620px'>{cs}</div>"+fin)
from dati2 import COMPITI as COMP_TXT

# ---------- mappe
MC = {"pesca":("#FFD9C2","#F28B50"),"celeste":("#D3E8FA","#4D9AE0"),"giallo":("#FFF3B0","#E5B800"),"menta":("#CFF1E0","#2FAA78"),"lilla":("#E6DAF7","#8A63D2")}
def mappa(m, k, lit, leg=("pesca","giallo","menta")):
    from dati2 import LEG
    nodes = m["N"][:k]
    nd = []
    for i,(id,x,y,w,t,c,par,_) in enumerate(nodes):
        bg,bd = MC[c]
        if lit == i: bg,bd = "#FFE600","#0B1530"
        nd.append(f"<div class=n id='{id}' style='left:{x-w//2}px;top:{y}px;width:{w}px;background:{bg};border:5px solid {bd}'>{esc(t)}</div>")
    ed = [(par,id,m["E"].get(id,"")) for (id,x,y,w,t,c,par,_) in nodes if par]
    lg = "".join(f"<div style='display:flex;align-items:center;gap:10px;margin-bottom:8px'><span style='width:30px;height:22px;border-radius:6px;background:{MC[c][0]};border:4px solid {MC[c][1]}'></span><span style='font-size:26px;font-weight:700'>{LEG[c]}</span></div>" for c in leg)
    js = """<script>
const E=%s;const svg=document.getElementById('s');
function R(id){const r=document.getElementById(id).getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom,cx:(r.left+r.right)/2,cy:(r.top+r.bottom)/2}}
let out='<defs><marker id=a markerWidth=14 markerHeight=14 refX=11 refY=7 orient=auto markerUnits=userSpaceOnUse><path d="M1,1 L13,7 L1,13 z" fill="#0B1530"/></marker></defs>';
for(const [p,c,l] of E){const P=R(p),C=R(c);let d,lx,ly;
 if(Math.abs(P.cy-C.cy)<60){const dir=C.cx>P.cx?1:-1;const x1=dir>0?P.r:P.l,x2=dir>0?C.l:C.r;d=`M${x1},${P.cy} L${x2-dir*2},${C.cy}`;lx=(x1+x2)/2;ly=P.cy-34}
 else{const ym=P.b+(C.t-P.b)*0.42;d=`M${P.cx},${P.b} L${P.cx},${ym} L${C.cx},${ym} L${C.cx},${C.t-2}`;lx=(P.cx+C.cx)/2;ly=ym-14; if(Math.abs(P.cx-C.cx)<5){lx=P.cx;ly=ym}}
 out+=`<path d="${d}" fill="none" stroke="#0B1530" stroke-width="4" marker-end="url(#a)"/>`;
 if(l){out+=`<text x="${lx+ (Math.abs(P.cx-C.cx)<5?60:0)}" y="${ly}" text-anchor="middle" font-family="Figtree" font-weight="600" font-size="34" fill="#0B1530" stroke="#fff" stroke-width="8" paint-order="stroke">${l}</text>`}}
svg.innerHTML=out;
</script>""" % json.dumps(ed, ensure_ascii=False)
    body = (f"<img class=logo src='{LOGO}'>"
      f"<h1 style='position:absolute;left:60px;top:112px;width:1300px;font-size:50px;line-height:1.05'>{esc(m['t'])}</h1>"
      f"<div style='position:absolute;right:50px;top:40px;background:#fff;border-radius:16px;padding:14px 20px;box-shadow:0 6px 18px rgba(60,72,100,.2)'>{lg}</div>"
      f"<svg id=s width=1920 height=1080 style='position:absolute;left:0;top:0'></svg>{''.join(nd)}"
      "<div class=foot style='left:60px'>Psicologia</div>" + js)
    css = ".n{position:absolute;border-radius:20px;padding:16px 20px;font-size:38px;line-height:1.2;font-weight:700;text-align:center;box-shadow:0 8px 18px rgba(60,72,100,.2)}"
    return page(body, css)
