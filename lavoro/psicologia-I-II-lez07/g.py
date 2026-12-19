# -*- coding: utf-8 -*-
import os,json,subprocess,html
from content import *
W='/tmp/w'
CSS='''
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1920px;height:1080px;background:#fff;overflow:hidden;font-family:'Figtree';color:#0B1530}
.logo{position:absolute;left:80px;top:50px;height:54px}
.rule{position:absolute;left:80px;right:80px;top:125px;height:1px;background:#E3E8F0}
.kick{position:absolute;left:80px;top:150px;font-weight:700;font-size:24px;letter-spacing:3px;color:#2060AF;text-transform:uppercase;width:1300px;white-space:nowrap}
.title{position:absolute;left:80px;top:196px;width:1300px;font-family:'Bricolage Grotesque';font-weight:800;font-size:70px;line-height:1.05;color:#0B1530}
.bar{position:absolute;left:80px;width:86px;height:6px;border-radius:3px;background:#2060AF}
.cards{position:absolute;left:80px;width:1305px;display:flex;flex-direction:column;gap:20px}
.card{position:relative;background:#fff;border:2px solid #E1E6EF;border-radius:22px;padding:22px 36px 22px 60px;font-size:40px;line-height:1.28;font-weight:500;box-shadow:0 10px 28px rgba(60,75,110,.12);transition:none}
.card b{font-weight:800;color:#0B1530}
.card.lit{border:6px solid #FFE600;padding:20px 34px 20px 58px;box-shadow:0 12px 32px rgba(60,75,110,.18)}
.card.lit:before{content:'';position:absolute;left:22px;top:34px;width:20px;height:20px;border-radius:50%;background:#FFE600;box-shadow:0 0 0 3px #0B1530}
.card.dim{opacity:.55}
.lead{font-size:36px;line-height:1.3;font-weight:500;color:#0B1530;margin-bottom:6px;width:1305px}
.cam{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:18px;background:#C9CED8;box-shadow:0 14px 36px rgba(60,75,110,.28)}
.band{position:absolute;left:1428px;top:470px;width:416px;height:104px;background:#FFE600;border-radius:8px;transform:rotate(-2deg);box-shadow:0 8px 22px rgba(60,75,110,.25);padding:16px 24px}
.band .n{font-family:'Bricolage Grotesque';font-weight:800;font-size:36px;line-height:1.1}
.band .r{font-weight:700;font-size:22px;letter-spacing:1px;margin-top:6px;text-transform:uppercase}
.pk{position:absolute;left:1428px;top:622px;width:412px}
.pk h4{font-weight:700;font-size:22px;letter-spacing:3px;color:#2060AF;margin-bottom:14px;text-transform:uppercase}
.pk span{display:block;font-size:28px;font-weight:600;background:#EEF3FB;color:#0B1530;border-radius:14px;padding:8px 18px;margin-bottom:10px}
.fl{position:absolute;left:80px;right:80px;top:980px;height:1px;background:#E3E8F0}
.ft{position:absolute;top:1000px;font-weight:700;font-size:22px;letter-spacing:3px;color:#2060AF}
'''
def logo(f='logo_blu.svg'): return f'<img class="logo" src="file://{W}/g/{f}">'
def slide_html(sid,lit,page,cam=True,pk=None):
    arg,title,lead,cards=SCR[sid]
    nome=dict((a[0],a[1]) for a in ARG).get(arg,'')
    kick=f'{arg} · {nome}' if arg else 'PSICOLOGIA'
    tl=1 if len(title)<=42 else 2
    top=196+(72 if tl==1 else 140)+26
    body=''
    if lead: body+=f'<div class="lead" style="font-size:34px">{lead}</div>'
    n=len(cards)
    for i,(lab,txt) in enumerate(cards):
        c='card'+(' lit' if i==lit else (' dim' if lit>=0 else ''))
        t=f'<b>{lab}</b>: {txt}' if lab else f'<b>{txt}</b>'
        body+=f'<div class="{c}">{t}</div>'
    h=f'''<html><head><meta charset="utf-8"><style>{CSS}
.title{{font-size:{(70 if len(title)<=40 else 58) if tl==1 else 60}px}}</style></head><body>{logo()}<div class="rule"></div>
<div class="kick">{html.escape(kick)}</div><div class="title">{title}</div><div class="bar" style="top:{top-18}px"></div>
<div class="cards" style="top:{top+12}px">{body}</div>'''
    if cam:
        h+=f'<div class="cam"></div><div class="band"><div class="n">{BAND1}</div><div class="r">{BAND2}</div></div>'
        if pk: h+='<div class="pk"><h4>Parole chiave</h4>'+''.join(f'<span>{html.escape(k)}</span>' for k in pk)+'</div>'
    h+=f'<div class="fl"></div><div class="ft" style="left:80px">{MATERIA.upper()}</div><div class="ft" style="right:80px">Pagina {page}</div></body></html>'
    return h

def cover_html(cam,lit=-1):
    h=f'''<html><head><meta charset="utf-8"><style>{CSS}
.k2{{position:absolute;left:80px;top:230px;font-weight:700;font-size:28px;letter-spacing:4px;color:#2060AF}}
.t1{{position:absolute;left:80px;top:290px;width:1300px;font-family:'Bricolage Grotesque';font-weight:800;font-size:128px;line-height:1.0}}
.ar{{position:absolute;left:80px;top:610px;width:1305px;background:#F4F7FC;border-radius:22px;padding:26px 40px;box-shadow:0 10px 28px rgba(60,75,110,.10)}}
.ar h4{{font-weight:700;font-size:22px;letter-spacing:3px;color:#2060AF;margin-bottom:12px}}
.ar p{{font-size:34px;line-height:1.45;font-weight:500}}
.ar p b{{color:#2060AF;margin-right:14px}}
</style></head><body>{logo()}<div class="rule"></div>
<div class="k2">PSICOLOGIA · VIDEOLEZIONE</div><div class="t1">Il metodo di studio</div><div class="bar" style="top:470px"></div>
<div class="ar"><h4>ARGOMENTI</h4>'''+''.join(f'<p><b>{n}</b>{t}</p>' for n,t,k in ARG)+'</div>'
    if cam: h+=f'<div class="cam"></div><div class="band"><div class="n">{BAND1}</div><div class="r">{BAND2}</div></div>'
    h+=f'<div class="fl"></div><div class="ft" style="left:80px">{MATERIA.upper()}</div><div class="ft" style="right:80px">Pagina 1</div></body></html>'
    return h
