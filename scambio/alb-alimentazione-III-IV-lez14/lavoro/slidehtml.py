# -*- coding: utf-8 -*-
import html, json
from dati import MATERIA
CSS = """
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530}
.k{position:absolute;left:60px;top:36px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:24px;font:700 20px FigB;color:#2060AF;letter-spacing:.05em}
#tt{position:absolute;left:60px;top:104px;width:1300px;font:400 56px/1.1 Bri;color:#2060AF}
#cards{position:absolute;left:60px;top:%(ctop)spx;width:1330px;display:flex;flex-direction:column;gap:22px}
.card{box-sizing:border-box;padding:20px 30px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;
  font:400 40px/1.35 Fig;color:#0B1530;display:flex;align-items:center;gap:26px}
.card.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600;background:#fff}
.card.old{opacity:.6}.card.hid{visibility:hidden}
.dot{flex:none;width:20px;height:20px;border-radius:50%%;background:#FFE600;border:3px solid #2060AF;visibility:hidden}
.card.on .dot{visibility:visible}
.ico{flex:none;width:90px;height:90px}
#col{position:absolute;left:1490px;top:104px;width:370px}
#ring{width:290px;height:290px;border-radius:50%%;margin:0 auto;box-shadow:0 8px 26px rgba(70,80,100,.35);border:6px solid #fff}
#nome{margin:26px auto 0;width:370px;padding:10px 0 8px;text-align:center;background:#FFE600;color:#0B1530;font:700 30px FigB;border-radius:4px}
#mat{text-align:center;font:600 20px/1.25 FigS;color:#2060AF;margin-top:8px}
#kwt{margin-top:34px;font:700 20px FigB;letter-spacing:.12em;color:#2060AF}
.kw{margin-top:10px;font:700 26px FigB;padding:8px 16px;border-radius:10px;background:#FFF3BF;border:3px solid #A16207;display:inline-block;margin-right:8px}
#imgbox{position:absolute;left:60px;top:190px;width:1330px;height:820px;display:flex;align-items:center;justify-content:center;overflow:hidden}
#imgbox img{max-width:100%%;max-height:100%%;box-shadow:0 8px 26px rgba(70,80,100,.3);border-radius:8px}
"""
ICO = {
 'rotondo_div': '<svg class="ico" viewBox="0 0 90 90"><circle cx="45" cy="45" r="38" fill="#fff" stroke="#D32F2F" stroke-width="9"/><line x1="19" y1="71" x2="71" y2="19" stroke="#D32F2F" stroke-width="9"/><circle cx="45" cy="45" r="13" fill="#111"/></svg>',
 'quad_rosso': '<svg class="ico" viewBox="0 0 90 90"><rect x="6" y="6" width="78" height="78" rx="6" fill="#D32F2F"/><path d="M45 20c10 14 16 20 8 32-3 5-13 5-16-1-3-6 2-10 4-15 2 4 4 5 5 3 1-6-3-11-1-19z" fill="#fff"/></svg>',
 'tri_giallo': '<svg class="ico" viewBox="0 0 90 90"><path d="M45 8 L84 78 H6 Z" fill="#FFD600" stroke="#111" stroke-width="6" stroke-linejoin="round"/><rect x="41" y="30" width="8" height="26" fill="#111"/><circle cx="45" cy="66" r="5" fill="#111"/></svg>',
 'rotondo_az': '<svg class="ico" viewBox="0 0 90 90"><circle cx="45" cy="45" r="39" fill="#1565C0"/><circle cx="45" cy="33" r="9" fill="#fff"/><path d="M27 66c0-12 8-20 18-20s18 8 18 20z" fill="#fff"/></svg>',
 'quad_verde': '<svg class="ico" viewBox="0 0 90 90"><rect x="6" y="6" width="78" height="78" rx="6" fill="#2E7D32"/><path d="M26 46l14 14 26-30" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
def pagina(slide, pageno, active, shown, imgsrc=None, zoom=None):
    """active: indice card in corso (o -1); shown: quante card visibili."""
    h = CSS % dict(ctop=200)
    cards = ''
    for i, c in enumerate(slide.get('cards', [])):
        txt = c[1]; ico = ''
        if '|' in txt:
            txt, k = txt.split('|'); ico = ICO[k]
        cls = 'card' + (' on' if i == active else '') + (' old' if (i != active and i < shown) else '') + (' hid' if i >= shown else '')
        cards += f'<div class="{cls}">{ico}<span class="dot"></span><span>{html.escape(txt)}</span></div>'
    kws = ''.join(f'<div><span class="kw">{html.escape(k)}</span></div>' for k in slide.get('kw', [])[:5])
    kwb = f'<div id="kwt">PAROLE CHIAVE</div>{kws}' if kws else ''
    im = ''
    if imgsrc:
        st = ''
        if zoom: st = f'style="transform:scale({zoom[0]});transform-origin:{zoom[1]}% {zoom[2]}%"'
        im = f'<div id="imgbox"><img {st} src="file://{imgsrc}"></div>'
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{h}</style></head><body>
<div class="k">LA PROFESSORESSA SPIEGA</div><div class="rule"></div>
<div id="tt">{html.escape(slide['tit'])}</div>
<div id="cards">{cards}</div>{im}
<div id="col"><div id="ring"></div><div id="nome">Prof.ssa Piera Caputi</div><div id="mat">{html.escape(MATERIA)}</div>{kwb}</div>
<div class="foot">{html.escape(MATERIA.upper())} · Pagina {pageno}</div></body></html>'''
