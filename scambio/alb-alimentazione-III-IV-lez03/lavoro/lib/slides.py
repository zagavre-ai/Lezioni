import html, re, os, json, math
CSS="""
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530}
.k{position:absolute;left:60px;top:34px;font:700 22px Figtree;letter-spacing:.14em;color:#2060AF}
.rule{position:absolute;left:60px;right:60px;top:76px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:22px;font:600 20px Figtree;color:#2060AF;letter-spacing:.05em}
.pg{position:absolute;right:60px;bottom:22px;font:600 20px Figtree;color:#2060AF;letter-spacing:.05em}
.tt{position:absolute;left:60px;top:98px;width:1330px;font:800 54px/1.1 "Bricolage Grotesque";color:#2060AF}
.card{position:relative;width:1300px;box-sizing:border-box;padding:20px 30px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;
  font:400 40px/1.5 Figtree;color:#0B1530;box-shadow:0 6px 18px rgba(80,90,110,.16)}
.card b{font-family:Figtree;font-weight:700}
.card.dim{opacity:.62}
.card.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600;background:#fff}
.card.on::before{content:"";position:absolute;left:-30px;top:50%;margin-top:-9px;width:18px;height:18px;border-radius:50%;background:#FFE600;border:3px solid #2060AF;box-sizing:border-box}
.band{position:absolute;left:1470px;width:360px;top:448px;padding:12px 10px 12px;text-align:center;background:#FFE600;color:#0B1530;transform:rotate(-2deg);border-radius:6px;box-shadow:0 6px 14px rgba(80,90,110,.25)}
.band .n{font:700 30px Figtree}.band .m{font:600 20px/1.25 Figtree;margin-top:4px}
.pk{position:absolute;left:1470px;width:380px;top:600px}
.pk h4{margin:0 0 10px;font:700 20px Figtree;letter-spacing:.14em;color:#2060AF}
.pk div{font:600 28px/1.35 Figtree;border-left:6px solid #FFE600;padding-left:12px;margin:6px 0}
table.t{position:absolute;left:60px;border-collapse:separate;border-spacing:0;font:600 34px Figtree;width:1330px;border-radius:12px;overflow:hidden;border:3px solid #2060AF}
table.t th{background:#2060AF;color:#fff;font:700 32px Figtree;padding:14px 12px;text-align:center}
table.t td{padding:12px 14px;text-align:center;border-top:2px solid #CBD5E1;border-left:2px solid #CBD5E1;background:#fff}
table.t tr:nth-child(even) td{background:#F4F6FA}
table.t td:first-child{font:700 32px Figtree;text-align:left;border-left:0}
table.t td.l{text-align:left;font:400 34px Figtree}
.rg{position:absolute;left:60px;top:200px;width:1330px;display:grid;grid-template-columns:1fr 1fr;gap:26px}
.rg div{background:#F4F6FA;border:3px solid #CBD5E1;border-radius:16px;text-align:center;padding:14px 10px;font:700 32px/1.25 Figtree;box-shadow:0 6px 18px rgba(80,90,110,.16)}
.rg img{height:230px;display:block;margin:0 auto 10px}
.rg span{font:400 30px/1.3 Figtree;display:block}
"""
MATERIA="Scienza e cultura dell'alimentazione"
def bold(t):
    t=html.escape(t)
    m=re.match(r'^([^:]{2,45}:)(\s.*|$)',t)
    if m and m.group(1).count('(')==m.group(1).count(')'): return f'<b>{m.group(1)}</b>{m.group(2)}'
    return t
def righe(t): return max(1,math.ceil(len(t)/54))
def layout(texts):
    y=200; ys=[]
    for t in texts:
        h=righe(t)*60+44; ys.append((y,h)); y+=h+22
    return ys
def band_html(chiavi):
    pk=''.join(f'<div>{html.escape(c)}</div>' for c in chiavi[:5])
    h=f'<div class="band"><div class="n">Prof.ssa Piera Caputi</div><div class="m">{MATERIA}</div></div>'
    if pk: h+=f'<div class="pk"><h4>PAROLE CHIAVE</h4>{pk}</div>'
    return h
def page(titolo,kick,body,chiavi,pag,prof=True):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
        f'<div class="k">{html.escape(kick.upper())}</div><div class="rule"></div>'
        f'<div class="tt">{html.escape(titolo)}</div>{body}{band_html(chiavi) if prof else ""}'
        f'<div class="foot">{MATERIA.upper()}</div><div class="pg">Pagina {pag}</div></body></html>')
def cards_html(texts, upto, active):
    out='<div style="position:absolute;left:60px;top:200px;width:1300px;display:flex;flex-direction:column;gap:22px">'
    for i,t in enumerate(texts):
        if i>upto: break
        cl='card on' if i==active else ('card dim' if (i<active or active<0) else 'card')
        out+=f'<div class="{cl}">{bold(t)}</div>'
    return out+'</div>'
TAB1=[("Nutriente","Pane (Tipo 0)","Pasta (Semola)","Riso (Brillato)","Mais (Chicco)"),
 ("Energia (kcal)","275","353","332","~350"),("Glucidi (g)","63,5","79,1","80,4","75% (amido)"),("Proteine (g)","8,1","10,9","6,7","10%"),
 ("Lipidi (g)","0,5","1,4","0,4","3,0"),("Fibra (g)","3,8","2,7","1,0","Presente"),("Sodio (mg)","293","4","5","Tracce")]
TAB2=[("Tipo di farina","Abburattamento","Caratteristiche"),("00","50%","La più raffinata, povera di minerali e fibre."),
 ("0","72%","Farina comune per panificazione."),("1 e 2","80% - 85%","Farine “bigie”, più ricche di parti cruscali."),
 ("Integrale","100%","Contiene tutto il chicco; massima ricchezza di fibre.")]
def tabella(rows,top,larga=False):
    h='<table class="t" style="top:%dpx"><tr>'%top+''.join(f'<th>{html.escape(c)}</th>' for c in rows[0])+'</tr>'
    for r in rows[1:]:
        h+='<tr>'+''.join(f'<td class="{"l" if (larga and k==2) else ""}">{html.escape(c)}</td>' for k,c in enumerate(r))+'</tr>'
    return h+'</table>'
RISO=[("riso_tondo.png","Riso tondo","(chicchi piccoli e tondi)"),("riso_medio.png","Riso medio","(chicchi tondi di media lunghezza o semilunghi)"),
 ("riso_lungoA.png","Riso lungo A","(chicchi grossi affusolati e semi affusolati)"),("riso_lungoB.png","Riso lungo B","(chicchi grossi lunghi e molto lunghi)")]
def riso_html(base):
    return '<div class="rg">'+''.join(f'<div><img src="file://{base}/{s}">{html.escape(a)}<span>{html.escape(b)}</span></div>' for s,a,b in RISO)+'</div>'
