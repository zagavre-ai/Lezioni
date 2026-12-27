# -*- coding: utf-8 -*-
from lib import *
CSS="""
.k{position:absolute;left:60px;top:34px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
.rule{position:absolute;left:60px;right:60px;top:76px;height:2px;background:#CBD5E1}
.tit{position:absolute;left:60px;top:92px;width:1290px;font:800 54px/1.08 Bri;color:#2060AF}
.foot{position:absolute;left:60px;bottom:22px;font:600 20px FigS;color:#2060AF;letter-spacing:.05em;text-transform:uppercase}
.col{position:absolute;left:60px;top:218px;width:1290px}
.card{position:relative;width:1290px;margin-bottom:24px;padding:22px 30px 22px 62px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 40px/1.45 Fig;color:#0B1530}
.card.dim{color:#5A6479}
.card.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600;background:#fff}
.card.on:before{content:"";position:absolute;left:22px;top:34px;width:20px;height:20px;border-radius:50%;background:#FFE600;border:3px solid #2060AF}
.ring{position:absolute;left:1563px;top:138px;width:134px;height:134px;border-radius:50%;background:#fff;box-shadow:0 8px 24px rgba(40,55,90,.28),0 0 0 4px #fff}
.band{position:absolute;left:1470px;top:300px;width:380px;padding:12px 18px 12px;background:#FFE600;transform:rotate(-2deg);box-shadow:0 6px 14px rgba(40,55,90,.22)}
.band b{display:block;font:700 28px/1.2 FigB;color:#0B1530}
.band i{display:block;font-style:normal;font:600 19px/1.25 FigS;color:#0B1530;margin-top:3px}
.kwl{position:absolute;left:1470px;top:440px;font:700 18px FigB;letter-spacing:.14em;color:#2060AF}
.kw{position:absolute;left:1470px;width:380px;top:470px}
.kw div{margin-bottom:10px;padding:9px 16px;border:2px solid #CBD5E1;border-radius:10px;background:#fff;font:600 26px/1.2 FigS;color:#0B1530}
"""
def card_html(t,cls=''):
    return f'<div class="card {cls}">{esc(t)}</div>'
def slide_body(label,title,cards,lit,page,kws,ring=True,band=True):
    """cards: testi; lit: indice acceso (None = nessuno); mostra solo cards (già filtrate)."""
    cs=''.join(card_html(t,('on' if i==lit else ('dim' if lit is not None else ''))) for i,t in enumerate(cards))
    kw=''.join(f'<div>{esc(k)}</div>' for k in kws[:5])
    b=f'<div class="k">{esc(label)}</div><div class="rule"></div><div class="tit">{esc(title)}</div><div class="col">{cs}</div>'
    if ring: b+='<div class="ring"></div>'
    if band: b+=f'<div class="band"><b>{DOCENTE}</b><i>{MATERIA}</i></div><div class="kwl">PAROLE CHIAVE</div><div class="kw">{kw}</div>'
    if page: b+=f'<div class="foot">{esc(MATERIA)} · Pagina {page}</div>'
    return b
