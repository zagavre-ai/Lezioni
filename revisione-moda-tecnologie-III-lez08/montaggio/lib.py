# Libreria di montaggio · lez08 Tecnologie · modello Gonna (grafica di oggi)
import json, os, subprocess, glob, html as H
from playwright.sync_api import sync_playwright
W='/home/user/work'; OUT=W+'/out'; os.makedirs(OUT,exist_ok=True)
KIT='/home/user/Lezioni/kit'
MATERIA='Tecnologie dei materiali e dei processi produttivi e organizzativi della moda'
DOC='Prof.ssa Piera Caputi'
CX,CY,CD=1670,205,124   # centro e diametro del tondo della prof
CSS='''
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
*{box-sizing:border-box}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Fig}
body.t{background:transparent}
.k{position:absolute;left:60px;top:34px;width:1380px;font:700 24px FigB;letter-spacing:.12em;color:#2060AF;white-space:nowrap;overflow:hidden}
.rule{position:absolute;left:60px;width:1380px;top:80px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:26px;font:700 20px FigB;color:#2060AF;letter-spacing:.03em}
.cards{position:absolute;left:60px;top:112px;display:flex;flex-direction:column;gap:26px}
.card{position:relative;padding:22px 32px;border-radius:18px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 38px/1.42 Fig;color:#0B1530;opacity:.5;box-shadow:0 6px 18px rgba(100,116,139,.18)}
.card.on{opacity:1;background:#fff;border-color:#2060AF;box-shadow:0 0 0 7px #FFE600,0 8px 22px rgba(100,116,139,.25)}
.card.on::before{content:"";position:absolute;left:-17px;top:-17px;width:30px;height:30px;border-radius:50%;background:#FFE600;border:4px solid #2060AF}
.imgs{position:absolute;top:112px;display:flex;flex-direction:column;gap:22px;align-items:center}
.imgs figure{margin:0;background:#fff;border-radius:14px;padding:10px;box-shadow:0 6px 18px rgba(100,116,139,.28);border:2px solid #E2E8F0}
.imgs img{display:block;border-radius:8px}
.ring{position:absolute;border-radius:50%;border:5px solid #2060AF;box-shadow:0 8px 20px rgba(100,116,139,.35);background:#fff}
.band{position:absolute;left:1480px;width:380px;top:300px;background:#FFE600;border-radius:14px;padding:14px 18px;text-align:center;box-shadow:0 6px 16px rgba(100,116,139,.3)}
.band b{display:block;font:700 28px FigB;color:#0B1530}
.band span{display:block;font:600 19px/1.25 FigS;color:#0B1530;margin-top:6px}
.pk{position:absolute;left:1480px;width:380px;top:470px;background:#F4F6FA;border:3px solid #CBD5E1;border-radius:14px;padding:16px 20px}
.pk h4{margin:0 0 8px;font:700 20px FigB;letter-spacing:.1em;color:#2060AF}
.pk div{font:600 26px/1.45 FigS;color:#0B1530}
.pk div::before{content:"• ";color:#2060AF}
.bl{background:#0B1530;color:#fff}
'''
class R:
    def __enter__(s):
        s.p=sync_playwright().start()
        s.b=s.p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--no-sandbox'])
        s.pg=s.b.new_page(viewport={'width':1920,'height':1080}); return s
    def __exit__(s,*a): s.b.close(); s.p.stop()
    def shot(s,body,path,trasp=False,extra=''):
        if os.path.exists(path): return path
        h=f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}{"html,body{background:transparent!important}" if trasp else ""}</style></head><body class="{"t" if trasp else ""}">{body}</body></html>'
        open(OUT+'/_tmp.html','w').write(h); s.pg.goto('file://'+OUT+'/_tmp.html'); s.pg.wait_for_timeout(80)
        s.pg.screenshot(path=path,omit_background=trasp); return path
def esc(t): return H.escape(t)
def sh(c,**k):
    r=subprocess.run(c,capture_output=True,text=True,**k)
    if r.returncode: raise RuntimeError(' '.join(map(str,c))[:300]+'\n'+r.stderr[-1500:])
    return r
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout)
def prof_html(cards,active,label,keys,imgs,pag,imgw=430):
    """cards: testi; active: indice acceso; imgs: lista [(path,w,h)] già scalate"""
    cw=1380 if not imgs else 1380-imgw-40
    c=''.join(f'<div class="card{" on" if i==active else ""}" style="width:{cw}px">{esc(t)}</div>' for i,t in enumerate(cards))
    im=''
    if imgs:
        im=f'<div class="imgs" style="left:{60+cw+40}px;width:{imgw}px">'+''.join(f'<figure><img src="file://{p}" style="width:{w}px;height:{h}px"></figure>' for p,w,h in imgs)+'</div>'
    kp=''
    if keys: kp='<div class="pk"><h4>PAROLE CHIAVE</h4>'+''.join(f'<div>{esc(k)}</div>' for k in keys[:5])+'</div>'
    return (f'<div class="k">{esc(label.upper())}</div><div class="rule"></div><div class="cards">{c}</div>{im}'
            f'<div class="ring" style="left:{CX-CD//2-5}px;top:{CY-CD//2-5}px;width:{CD+10}px;height:{CD+10}px"></div>'
            f'<div class="band"><b>{DOC}</b><span>{MATERIA}</span></div>{kp}'
            f'<div class="foot">{MATERIA} · Pagina {pag}</div>')
