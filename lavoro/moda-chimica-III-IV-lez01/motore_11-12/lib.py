import json, os, subprocess, html, re, sys
from playwright.sync_api import sync_playwright
W='/tmp/w/build'
MATERIA='Chimica applicata e nobilitazione dei materiali per i prodotti della moda'
CORSO='Tecnico Sistema Moda · III-IV anno'
DOC='Prof.ssa Piera Caputi'
SRC='/tmp/w/lez/m/Lezione 1 -Le fibre.mp4'
SEGS=json.load(open('/tmp/w/lav/lavoro/moda-chimica-III-IV-lez01/trascrizione_prof_grezza.json'))
LOGO=open(W+'/Telesio_logo_blu.svg').read() if os.path.exists(W+'/Telesio_logo_blu.svg') else ''
FONTS='''
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
*{box-sizing:border-box}html,body{margin:0;width:1920px;height:1080px;overflow:hidden}
'''
SLIDE_CSS=FONTS+'''
body{background:#fff;color:#0B1530;font-family:Fig}
.k{position:absolute;left:60px;top:34px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF;text-transform:uppercase}
.rule{position:absolute;left:60px;right:60px;top:76px;height:2px;background:#CBD5E1}
.ti{position:absolute;left:60px;top:100px;width:1300px;font:800 60px/1.08 Bri;color:#2060AF}
.cards{position:absolute;left:100px;top:220px;width:1260px;display:flex;flex-direction:column;gap:26px}
.card{padding:20px 30px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 40px/1.4 Fig;box-shadow:0 6px 18px rgba(30,41,59,.10);position:relative}
.card b{font-family:FigB;font-weight:700}
.card.dim{opacity:.6}
.card.on{border-color:#2060AF;background:#fff;box-shadow:0 0 0 7px #FFE600,0 6px 18px rgba(30,41,59,.12)}
.card.on:before{content:"";position:absolute;left:-44px;top:50%;width:20px;height:20px;margin-top:-10px;border-radius:50%;background:#FFE600;border:3px solid #0B1530}
.fascia{position:absolute;left:1440px;top:300px;width:420px;background:#FFE600;border-radius:6px;padding:12px 16px;text-align:center;box-shadow:0 5px 14px rgba(30,41,59,.15)}
.fascia .n{font:700 30px FigB}.fascia .m{font:600 19px/1.25 FigS;margin-top:4px}
.kw{position:absolute;left:1440px;top:520px;width:420px}
.kw h4{margin:0 0 12px;font:700 20px FigB;letter-spacing:.12em;color:#2060AF;text-transform:uppercase}
.kw span{display:block;margin:0 0 10px;padding:8px 14px;border-radius:10px;background:#FFF3B0;border:2px solid #E0B800;font:700 28px FigB}
.foot{position:absolute;left:60px;bottom:22px;right:60px;font:600 19px FigS;color:#2060AF;letter-spacing:.04em}
.foot i{float:right;font-style:normal}
.logo{position:absolute;right:60px;top:20px;height:40px}
'''
def foot(p): return f'<div class="foot">{MATERIA} · {CORSO}<i>Pagina {p}</i></div>'
def slide(k,titolo,cards,on=None,kw=(),pag=1,prof=True,foot_on=True):
    n=(on+1) if on is not None else len(cards)
    cs=''.join(f'<div class="card{" on" if i==on else (" dim" if on is not None else "")}">{c}</div>' for i,c in enumerate(cards[:n]))
    ks=''.join(f'<span>{html.escape(w)}</span>' for w in kw[:5])
    fa=f'<div class="fascia"><div class="n">{DOC[:-0] if False else "Piera Caputi"}</div><div class="m">PROF.SSA · {MATERIA}</div></div>' if prof else ''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{SLIDE_CSS}</style></head><body><div class="k">{k}</div><div class="rule"></div><div class="ti">{titolo}</div><div class="cards">{cs}</div>{fa}<div class="kw">{"<h4>Parole chiave</h4>"+ks if ks else ""}</div>{foot(pag) if foot_on else ""}</body></html>'
class Rend:
    def __enter__(s):
        s.p=sync_playwright().start(); s.b=s.p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); s.pg=s.b.new_page(viewport={'width':1920,'height':1080}); return s
    def __exit__(s,*a): s.b.close(); s.p.stop()
    def png(s,htm,out):
        f=out+'.html'; open(f,'w').write(htm); s.pg.goto('file://'+os.path.abspath(f)); s.pg.wait_for_timeout(80); s.pg.screenshot(path=out); os.remove(f)
def sh(c,**k): return subprocess.run(c,check=True,**k)
def durata(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
# parole con tempi
WORDS=[(w[0],w[1].strip(),i) for i,s in enumerate(SEGS) for w in s['parole']]
def norm(x): return re.sub(r'[^a-z0-9]','',x.lower())
def tf(seg,key):
    """tempo d'inizio della prima occorrenza di key (parole) a partire dal segmento seg"""
    ks=[norm(k) for k in key.split()]
    ws=[(t,norm(w)) for t,w,i in WORDS if i>=seg]
    # le parole sono sillabe: costruisco stringa continua con offset
    txt='';pos=[]
    for t,w in ws: pos.append((len(txt),t)); txt+=w
    j=txt.find(''.join(ks))
    if j<0: raise KeyError(key)
    t=[t for p,t in pos if p<=j][-1]; return t
