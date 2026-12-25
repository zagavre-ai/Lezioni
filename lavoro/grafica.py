# CSS/HTML condivisi (modello Gonna / lez01: fondo bianco, blu notte, blu Telesio, giallo)
from lezione import *
import html as _h
import re as _re
_SCH=[("duemilatrecento","2300"),("settecentocinquantatré avanti Cristo","753 a.C."),("ventuno aprile","21 aprile"),
 ("tra il dodici e l'otto avanti Cristo","tra il 12 e l'8 a.C."),("primo secolo dopo Cristo","1° secolo d.C."),("un chilogrammo di oro","1 chilogrammo di oro"),
 ("centocinquanta per centocinquanta centimetri","150 × 150 centimetri"),("duecento per centocinquanta","200 × 150"),("seicento per duecentotrenta centimetri","600 × 230 centimetri"),
 ("diciassette anni","17 anni"),("quattordici anni","14 anni"),("ha tre periodi","ha 3 periodi"),("ha due classi","ha 2 classi"),("un terzo dell'asse","1/3 dell'asse"),("due volte","2 volte"),("Il tre ","3 "),]
def schermo(s):
    for a,b in _SCH: s=s.replace(a,b)
    return s
def esc(s): return _h.escape(schermo(s),quote=False)
CSS='''
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigM;src:url(file:///root/.fonts/Figtree-Medium.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
*{box-sizing:border-box}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Fig}
.lab{position:absolute;left:60px;top:26px;font:600 28px FigS;color:#5B6478}
.tit{position:absolute;left:60px;top:58px;width:1300px;font:800 58px/1.05 Bri;color:#2060AF}
.tit.due{top:52px;font-size:50px}
.foot{position:absolute;left:60px;bottom:26px;font:600 26px FigS;color:#44506A}
.card{position:absolute;left:60px;padding:22px 30px;border-radius:20px;background:#fff;border:3px solid #E2E8F0;
  font:400 40px/1.36 Fig;color:#8A94A6;box-shadow:0 6px 18px rgba(80,96,130,.10)}
.card.on{color:#0B1530;border:7px solid #FFE600;padding:20px 28px;box-shadow:0 8px 24px rgba(80,96,130,.16)}
.card.on:before{content:"";position:absolute;left:-12px;top:-12px;width:26px;height:26px;border-radius:50%;background:#FFE600;border:4px solid #0B1530}
.card b{font-family:FigB;font-weight:700}
.band{position:absolute;left:1440px;top:268px;width:420px;height:152px;border-radius:18px;background:#FFE600;text-align:center;padding:16px 14px;color:#0B1530}
.band .n{font:800 32px Fig}.band .m{font:700 25px/1.18 FigB;margin-top:6px}
.kwt{position:absolute;left:1440px;top:500px;font:700 28px FigB;color:#2060AF}
.kw{position:absolute;left:1440px;width:420px;height:54px;border-radius:12px;border:3px solid #E2E8F0;background:#fff;font:600 28px/48px FigS;padding:0 16px;box-shadow:0 4px 10px rgba(80,96,130,.10)}
.img{position:absolute;border-radius:14px;background:#fff;box-shadow:0 8px 26px rgba(60,76,110,.22);object-fit:contain}
'''
def pagina(inner,extra='',body=''):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body{body}>{inner}</body></html>'
def kwhtml(kw):
    s='<div class="kwt">Parole chiave</div>'
    for i,k in enumerate(kw[:5]): s+=f'<div class="kw" style="top:{545+i*64}px">{esc(k)}</div>'
    return s
def bandhtml():
    return f'<div class="band"><div class="n">Prof.ssa Piera Caputi</div><div class="m">{esc(MATERIA)}</div></div>'
