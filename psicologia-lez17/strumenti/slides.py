# -*- coding: utf-8 -*-
# Motore delle slide bianche (modello Spagnolo): HTML + Playwright. Ogni scena ha una funzione JS R(stato,p).
import os, json, glob, html, subprocess, shutil
from playwright.sync_api import sync_playwright
Q = os.path.dirname(os.path.abspath(__file__)); A = Q + '/assets'
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or [None])[0]
NAVY, BLUE, YEL = '#0B1530', '#2060AF', '#FFE600'
CSS = """
@font-face{font-family:'BG';font-weight:800;src:url('file://%(a)s/BricolageGrotesque-ExtraBold.ttf')}
@font-face{font-family:'FG';font-weight:400;src:url('file://%(a)s/Figtree-Regular.ttf')}
@font-face{font-family:'FG';font-weight:500;src:url('file://%(a)s/Figtree-Medium.ttf')}
@font-face{font-family:'FG';font-weight:600;src:url('file://%(a)s/Figtree-SemiBold.ttf')}
@font-face{font-family:'FG';font-weight:700;src:url('file://%(a)s/Figtree-Bold.ttf')}
@font-face{font-family:'FG';font-weight:800;src:url('file://%(a)s/Figtree-ExtraBold.ttf')}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;background:#fff;font-family:'FG';color:#0B1530;position:relative;overflow:hidden}
.abs{position:absolute}
#logo{position:absolute;left:80px;top:46px;height:60px}
#hl{position:absolute;left:80px;right:80px;top:124px;height:1px;background:#E3E7EF}
#fl{position:absolute;left:80px;right:80px;top:981px;height:1px;background:#E3E7EF}
.foot{position:absolute;top:1000px;font-weight:700;font-size:22px;letter-spacing:.18em;color:#2060AF;text-transform:uppercase}
.lab{position:absolute;left:80px;top:146px;font-weight:700;font-size:24px;letter-spacing:.2em;color:#2060AF;text-transform:uppercase;white-space:nowrap}
.ttl{position:absolute;left:80px;top:184px;font-family:'BG';font-weight:800;color:#0B1530;line-height:1.05;letter-spacing:-.01em}
.bar{position:absolute;left:80px;height:7px;width:84px;border-radius:4px;background:#2060AF}
.card{position:relative;background:#fff;border:2px solid #D9DEE9;border-radius:22px;box-shadow:0 14px 36px rgba(60,70,95,.10);padding:22px 30px 22px 96px;font-size:40px;line-height:1.25;font-weight:500;transition:none}
.card b{font-weight:800;color:#2060AF}
.card .dot{position:absolute;left:26px;top:22px;width:46px;height:46px;border-radius:50%%;background:#D9DEE9;color:#0B1530;font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center}
.card.on{border:5px solid #FFE600;padding:20px 28px 20px 94px;box-shadow:0 18px 44px rgba(60,70,95,.16)}
.card.on .dot{background:#FFE600;left:24px;top:20px}
.card.dim{opacity:.55}
#box{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:18px;background:#F1F3F8;box-shadow:0 22px 48px rgba(60,70,95,.28)}
#fascia{position:absolute;left:1430px;top:476px;width:410px;height:104px;background:#FFE600;transform:rotate(-3deg);box-shadow:0 14px 30px rgba(60,70,95,.22);border-radius:6px;padding:16px 22px}
#fascia .n{font-family:'BG';font-weight:800;font-size:36px;color:#0B1530;line-height:1.1}
#fascia .m{font-weight:800;font-size:19px;letter-spacing:.06em;color:#0B1530;margin-top:6px;text-transform:uppercase}
#kw{position:absolute;left:1428px;top:640px;width:412px}
#kw .h{font-weight:800;font-size:20px;letter-spacing:.2em;color:#2060AF;margin-bottom:12px}
#kw .k{display:inline-block;margin:0 10px 10px 0;padding:8px 16px;border-radius:12px;background:#EEF3FB;color:#0B1530;font-weight:700;font-size:26px}
""" % {'a': A}
LOGO = open(A + '/Telesio_logo_blu.svg', 'rb').read()
import base64
LOGO64 = base64.b64encode(LOGO).decode()
def frame(inner, js='', page=None, materia='PSICOLOGIA', css_extra=''):
    pg = f'<div class=foot style="right:80px;letter-spacing:.12em;text-transform:none">Pagina {page}</div>' if page else ''
    return (f"<!doctype html><meta charset=utf-8><style>{CSS}{css_extra}</style><body>"
            f"<img id=logo src='data:image/svg+xml;base64,{LOGO64}'><div id=hl></div><div id=fl></div>"
            f"<div class=foot style='left:80px'>{materia}</div>{pg}{inner}<script>{js}</script>")
def esc(s): return html.escape(s, quote=False)
def teacher_html(sl, label, num, page, box=True):
    cards = ''.join(f"<div class=card data-i={i}><div class=dot>{i+1}</div><b>{esc(b)}</b>{esc(t)}</div>" for i, (b, t) in enumerate(sl['cards']))
    kw = ''.join(f"<span class=k>{esc(k)}</span>" for k in sl['kw'][:5])
    side = ("<div id=box></div><div id=fascia><div class=n>Giorgio Mazzotti</div><div class=m>Prof. di Psicologia</div></div>"
            f"<div id=kw><div class=h>PAROLE CHIAVE</div>{kw}</div>") if box else ''
    inner = f"""<div class=lab>{num:02d} · {esc(label)}</div><div class=ttl id=ttl style="width:1330px;font-size:64px">{esc(sl['title'])}</div><div class=bar id=bar></div>
<div id=cards class=abs style="left:80px;top:330px;width:1306px;display:flex;flex-direction:column;gap:18px">{cards}</div>{side}"""
    js = """
const T=document.getElementById('ttl');
if(T.getBoundingClientRect().height>90){T.style.fontSize='52px';T.style.width='1330px'}
const h=T.getBoundingClientRect().height;document.getElementById('bar').style.top=(184+h+12)+'px';
document.getElementById('cards').style.top=(184+h+40)+'px';
window.R=function(lit){const c=[...document.querySelectorAll('.card')];c.forEach((e,i)=>{e.className='card'+(lit==i?' on':(lit>=0?' dim':''))});
 return document.getElementById('cards').getBoundingClientRect().bottom;}
"""
    return frame(inner, js, page)
class Renderer:
    def __init__(self):
        self.p = sync_playwright().start()
        self.b = self.p.chromium.launch(executable_path=EXE, args=['--no-sandbox', '--allow-file-access-from-files'])
        self.pg = self.b.new_page(viewport={'width': 1920, 'height': 1080})
    def load(self, htm, tag='x'):
        f = f'/tmp/pg_{tag}.html'; open(f, 'w').write(htm)
        self.pg.goto('file://' + f); self.pg.evaluate('document.fonts.ready'); self.pg.wait_for_timeout(250)
    def shot(self, out, state=None, p=1.0, fmt='png'):
        r = self.pg.evaluate('([s,p])=>window.R(s,p)', [state, p])
        if fmt == 'png': self.pg.screenshot(path=out)
        else: self.pg.screenshot(path=out, type='jpeg', quality=94)
        return r
    def close(self): self.b.close(); self.p.stop()
