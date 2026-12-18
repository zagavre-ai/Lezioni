# -*- coding: utf-8 -*-
# Slide della prof: HTML -> PNG di stato (una per card accesa).  Poi prof.py monta tutto.
import os, sys, json, html
from PIL import Image, ImageFilter
sys.path.insert(0, '/tmp/w/eng')
import spec

W = '/tmp/w'
ST = f'{W}/states'; os.makedirs(ST, exist_ok=True)
IMGD = f'{W}/imgp'; os.makedirs(IMGD, exist_ok=True)

CSS = """
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigM;src:url(file:///root/.fonts/Figtree-Medium.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
*{box-sizing:border-box}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Fig}
.k{position:absolute;left:60px;top:34px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF;text-transform:uppercase}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:22px;font:600 20px FigS;color:#2060AF;letter-spacing:.05em;text-transform:uppercase}
h1{position:absolute;left:60px;top:96px;margin:0;width:1330px;font:800 58px/1.1 Bri;color:#2060AF}
.card{position:absolute;padding:18px 28px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;
  font:400 40px/1.38 Fig;color:#0B1530;box-shadow:0 6px 18px rgba(80,96,128,.16)}
.card.old{opacity:.62}
.card.on{border-color:#2060AF;background:#fff;box-shadow:0 0 0 7px #FFE600,0 8px 22px rgba(80,96,128,.20)}
.card .dot{display:none}
.card.on::before{content:"";position:absolute;left:-30px;top:50%;width:16px;height:16px;margin-top:-8px;border-radius:50%;background:#FFE600;box-shadow:0 0 0 3px #2060AF}
.imgbox{position:absolute;display:flex;align-items:center;justify-content:center;background:#fff;border-radius:14px;
  box-shadow:0 8px 26px rgba(80,96,128,.22);overflow:hidden}
.imgbox img{max-width:100%;max-height:100%;display:block}
#band{position:absolute;left:1500px;top:432px;width:340px;padding:12px 8px;background:#FFE600;border-radius:6px;text-align:center;
  box-shadow:0 6px 16px rgba(80,96,128,.22)}
#band b{display:block;font:700 30px FigB;color:#0B1530}
#band span{display:block;font:600 21px/1.25 FigS;color:#0B1530;margin-top:4px}
#kw{position:absolute;left:1500px;top:600px;width:360px}
#kw .l{font:700 22px FigB;letter-spacing:.12em;color:#2060AF;text-transform:uppercase;margin-bottom:12px}
#kw .c{display:inline-block;margin:0 8px 10px 0;padding:7px 16px;border-radius:999px;border:3px solid #2060AF;background:#fff;font:600 26px FigS;color:#0B1530}
"""

def esc(s): return html.escape(s, quote=False)

def fit_card(t):
    return esc(t)

def slide_html(arg, titolo, layout, imgfile, cards, kw, k_on, pag, tondo=True):
    """k_on: indice card accesa (-1 nessuna, solo titolo). Le card già dette restano, attenuate."""
    argt = spec.ARG[arg][0]
    out = [f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>']
    out.append(f'<div class="k">{esc(argt)}</div><div class="rule"></div>')
    out.append(f'<div class="foot">{esc(spec.MATERIA)} · Pagina {pag}</div>')
    out.append(f'<h1>{esc(titolo)}</h1>')
    n = len(cards)
    vis = [i for i in range(n) if i <= k_on]
    if layout == 'c':
        out.append('<div style="position:absolute;left:60px;top:250px;width:1330px;display:flex;flex-direction:column;gap:26px;padding-left:34px">')
        for i in vis:
            cls = 'card on' if i == k_on else 'card old'
            out.append(f'<div class="{cls}" style="position:relative;width:1296px">{fit_card(cards[i][1])}</div>')
        out.append('</div>')
    elif layout == 'L':
        out.append(f'<div class="imgbox" style="left:60px;top:230px;width:600px;height:780px"><img src="file://{IMGD}/{imgfile}"></div>')
        out.append('<div style="position:absolute;left:720px;top:230px;width:690px;display:flex;flex-direction:column;gap:24px;padding-left:34px">')
        for i in vis:
            cls = 'card on' if i == k_on else 'card old'
            out.append(f'<div class="{cls}" style="position:relative;width:656px;font-size:36px">{fit_card(cards[i][1])}</div>')
        out.append('</div>')
    elif layout == 'T':
        out.append(f'<div class="imgbox" style="left:60px;top:170px;width:1330px;height:440px"><img src="file://{IMGD}/{imgfile}"></div>')
        wcol = 1330 // max(1, n)
        out.append('<div style="position:absolute;left:60px;top:640px;width:1330px;display:flex;gap:24px;align-items:flex-start;padding-left:0">')
        for i in range(n):
            if i <= k_on:
                cls = 'card on' if i == k_on else 'card old'
                out.append(f'<div class="{cls}" style="position:relative;flex:1;font-size:32px;margin-left:{16 if i==0 else 0}px">{fit_card(cards[i][1])}</div>')
            else:
                out.append('<div style="flex:1"></div>')
        out.append('</div>')
    if tondo:
        out.append(f'<div id="band"><b>{esc(spec.DOC)}</b><span>{esc(spec.MATERIA)}</span></div>')
        if kw:
            out.append('<div id="kw"><div class="l">Parole chiave</div>' + ''.join(f'<span class="c">{esc(k)}</span>' for k in kw[:5]) + '</div>')
    out.append('</body></html>')
    return '\n'.join(out)

def prep_images():
    """Immagini della prof alla massima risoluzione; quelle piccole si ingrandiscono con qualità."""
    src = f'{W}/img'
    for key, fn in spec.IMG.items():
        im = Image.open(f'{src}/{fn}').convert('RGB')
        w, h = im.size
        if w < 1400:
            f = max(2, round(1400 / w))
            im = im.resize((w * f, h * f), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))
        im.save(f'{IMGD}/{key}.png', optimize=False)

if __name__ == '__main__':
    prep_images()
    print('immagini pronte')

def render_states(items, outdir=ST):
    """items: lista di (nome_file, html). Rende tutte le PNG in una sola sessione."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', args=['--no-sandbox']); pg = br.new_page(viewport={'width': 1920, 'height': 1080})
        for name, h in items:
            f = f'{outdir}/{name}.html'; open(f, 'w').write(h)
            pg.goto('file://' + f); pg.wait_for_timeout(60)
            if name.startswith('cover') or name.startswith('dcover'): pg.evaluate('render(99)')
            pg.screenshot(path=f'{outdir}/{name}.png')
        br.close()

def overflow_check(items_meta):
    pass
