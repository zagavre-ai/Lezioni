# -*- coding: utf-8 -*-
# CSS e blocchi HTML comuni (modello Gonna: fondo bianco, blu notte, blu Telesio, giallo)
import sys
sys.path.insert(0,'/work/build')
from contenuti import *
CSS = """
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
*{box-sizing:border-box}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Fig}
.k{position:absolute;left:60px;top:34px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF;text-transform:uppercase}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;right:60px;bottom:22px;font:700 20px FigB;color:#2060AF;letter-spacing:.04em;display:flex;justify-content:space-between}
.tt{position:absolute;left:60px;top:100px;width:1330px;font:800 64px/1.05 Bri;color:#2060AF}
.card{position:absolute;left:60px;width:900px;padding:20px 30px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 40px/1.36 Fig;color:#0B1530;box-shadow:0 6px 18px rgba(100,116,139,.18)}
.card b{font-family:FigB;font-weight:700}
.card.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}
.card.on::before{content:'';position:absolute;left:-30px;top:30px;width:18px;height:18px;border-radius:50%;background:#FFE600;border:3px solid #2060AF}
.card.dim{opacity:.62}
.imgs{position:absolute;left:1000px;top:120px;width:440px;height:880px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:22px}
.imgs img{max-width:440px;border-radius:14px;box-shadow:0 8px 24px rgba(100,116,139,.35);background:#fff}
.band{position:absolute;left:1480px;width:380px;top:452px;padding:12px 10px 14px;text-align:center;background:#FFE600;color:#0B1530;transform:rotate(-2deg);border-radius:4px;box-shadow:0 5px 14px rgba(100,116,139,.3)}
.band .n{font:700 30px FigB}.band .m{font:600 19px/1.25 FigS;margin-top:4px}
.kw{position:absolute;left:1480px;width:380px;top:650px}
.kw h4{margin:0 0 10px;font:700 20px FigB;letter-spacing:.12em;color:#2060AF;text-transform:uppercase}
.kw span{display:block;margin:0 0 8px;padding:6px 14px;background:#EAF1FB;border-radius:10px;font:700 26px FigB;color:#0B1530}
.dark{background:radial-gradient(ellipse at 30% 20%,#14306b 0%,#0B1530 70%);color:#fff}
"""
def pagina(inner, kicker, n, extra_css='', cls=''):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra_css}</style></head><body class="{cls}">
<div class="k">{kicker}</div><div class="rule"></div>{inner}
<div class="foot"><span>{MATERIA.upper()}</span><span>Pagina {n}</span></div></body></html>"""
def colonna(kw):
    k=''.join(f'<span>{w}</span>' for w in kw)
    return f"""<div class="band"><div class="n">{PROF}</div><div class="m">{MATERIA}</div></div><div class="kw"><h4>Parole chiave</h4>{k}</div>"""
