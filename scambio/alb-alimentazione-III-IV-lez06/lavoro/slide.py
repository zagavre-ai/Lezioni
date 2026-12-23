# Render di schede statiche (PNG 1920x1080) con Playwright. Un solo browser riutilizzato.
import json, os
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
MAT="Scienza e cultura dell’alimentazione"
_p=_b=_pg=None
def pg():
    global _p,_b,_pg
    if _pg is None:
        _p=sync_playwright().start(); _b=_p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
        _pg=_b.new_page(viewport={'width':1920,'height':1080})
    return _pg
def shot(html,out,wait=0):
    f=HERE+'/_tmp_'+os.path.basename(out)+'.html'
    open(f,'w').write(html); p=pg(); p.goto('file://'+f); p.wait_for_timeout(wait or 60); p.screenshot(path=out); os.remove(f)
CSS=open(HERE+'/base.css').read()
def esc(s): return s.replace('&','&amp;').replace('<','&lt;')
def slide_html(titolo, cards, on, page, kw=None, etichetta='LA PROFESSORESSA SPIEGA', visible=None, circle=True):
    # cards: lista di stringhe; on: indice acceso (o None); visible: n card visibili (default tutte fino a on)
    vis=len(cards) if visible is None else visible
    ch=''
    y=215
    # altezze stimate: 62 caratteri per riga a 40px su 1240px
    import math
    for i,c in enumerate(cards):
        if i>=vis: break
        lines=max(1,math.ceil(len(c)/60.0)); h=lines*58+44
        cls='card'+(' on' if i==on else '')
        op=1 if i==on else .62
        ch+=f'<div class="{cls}" style="top:{y}px;width:1290px;opacity:{op};transform:none">{esc(c)}</div>'
        y+=h+22
    kws=''
    if kw:
        kws='<div id="kwt">PAROLE CHIAVE</div>'+''.join(f'<div class="kw">{esc(k)}</div>' for k in kw[:5])
    circ='<div id="cir"></div>' if circle else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.k{{top:30px}}
#tt{{position:absolute;left:60px;top:100px;width:1290px;font:400 56px/1.1 Bri;color:#2060AF}}
#nome{{position:absolute;left:1455px;top:292px;width:370px;padding:12px 0 8px;text-align:center;background:#FFE600;color:#0B1530;font:700 30px FigB;transform:rotate(-2deg);border-radius:4px 4px 0 0}}
#ruolo{{position:absolute;left:1455px;top:340px;width:370px;padding:2px 12px 12px;box-sizing:border-box;text-align:center;background:#FFE600;color:#0B1530;font:600 23px/1.25 FigS;transform:rotate(-2deg);border-radius:0 0 4px 4px}}
#kwt{{position:absolute;left:1455px;top:470px;font:700 20px FigB;letter-spacing:.14em;color:#2060AF}}
.kw{{position:relative;margin:0 0 10px;padding:8px 16px;border-left:6px solid #FFE600;background:#F4F6FA;font:600 27px/1.2 FigS;border-radius:8px}}
#kwbox{{position:absolute;left:1455px;top:505px;width:370px}}
</style></head><body>
<div class="k">{esc(etichetta)}</div><div class="rule"></div>
<div id="tt">{esc(titolo)}</div>
{ch}
<div id="nome">Prof.ssa Piera Caputi</div><div id="ruolo">{MAT}</div>
<div id="kwbox">{kws.replace('<div id="kwt">','<div style="font:700 20px FigB;letter-spacing:.14em;color:#2060AF;margin-bottom:10px"><span>',1).replace('</div>','</span></div>',1) if kws else ''}</div>
<div class="foot">{MAT.upper()} · Pagina {page}</div>
</body></html>'''
