# motore grafico: slide bianche (modello Spagnolo) con card intere, riquadro e fascia del prof, parole chiave
import os, base64, json
from playwright.sync_api import sync_playwright
K='/home/user/Lezioni/kit'
LOGO=base64.b64encode(open(K+'/docenti/Telesio_logo_blu.svg','rb').read()).decode()
CSS="""
@font-face{font-family:'BG';font-weight:800;src:url('file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf')}
@font-face{font-family:'FG';font-weight:400;src:url('file:///root/.fonts/Figtree-Regular.ttf')}
@font-face{font-family:'FG';font-weight:500;src:url('file:///root/.fonts/Figtree-Medium.ttf')}
@font-face{font-family:'FG';font-weight:700;src:url('file:///root/.fonts/Figtree-Bold.ttf')}
@font-face{font-family:'FG';font-weight:800;src:url('file:///root/.fonts/Figtree-ExtraBold.ttf')}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#fff;width:1920px;height:1080px;overflow:hidden;font-family:'FG';color:#0B1530;position:relative}
.abs{position:absolute}
#logo{position:absolute;left:80px;top:48px;height:58px}
#hl{position:absolute;left:80px;top:124px;width:1760px;height:1px;background:#E3E6EC}
#fl{position:absolute;left:80px;top:981px;width:1760px;height:1px;background:#E3E6EC}
.kick{position:absolute;left:80px;top:148px;font-weight:700;font-size:25px;letter-spacing:.2em;color:#2060AF;text-transform:uppercase;white-space:nowrap}
.ttl{position:absolute;left:80px;top:188px;width:1290px;font-family:'BG';font-weight:800;color:#0B1530;line-height:1.04;letter-spacing:-.01em}
.bar{position:absolute;left:80px;height:7px;width:84px;border-radius:4px;background:#2060AF}
.foot{position:absolute;top:998px;font-weight:700;font-size:23px;letter-spacing:.14em;color:#2060AF}
.card{position:absolute;left:80px;width:1305px;background:#fff;border:2px solid #D9DEE8;border-radius:22px;padding:14px 30px 14px 100px;font-size:40px;line-height:1.2;font-weight:400;box-shadow:0 14px 34px rgba(30,45,80,.10);opacity:.62}
.card b{font-weight:800}
.card .n{position:absolute;left:28px;top:18px;width:50px;height:50px;border-radius:50%;background:#E3E6EC;color:#4a5878;font-weight:800;font-size:28px;display:flex;align-items:center;justify-content:center}
.card.on{border:5px solid #FFE600;opacity:1;padding:12px 28px 12px 98px;box-shadow:0 18px 44px rgba(30,45,80,.18)}
.card.on .n{background:#FFE600;color:#0B1530;left:26px;top:16px}
.cam{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:18px;background:#fff;box-shadow:0 18px 44px rgba(30,45,80,.28)}
.band{position:absolute;left:1428px;top:470px;width:416px;height:104px;background:#FFE600;border-radius:8px;transform:rotate(-3deg);box-shadow:0 12px 26px rgba(30,45,80,.22);padding:20px 22px}
.band .nm{font-family:'BG';font-weight:800;font-size:34px;line-height:1.05}
.band .ms{font-weight:800;font-size:20px;letter-spacing:.06em;margin-top:8px;text-transform:uppercase}
.kw{position:absolute;left:1428px;top:620px;width:412px}
.kw h4{font-weight:800;font-size:22px;letter-spacing:.2em;color:#2060AF;margin-bottom:14px}
.kw span{display:block;font-weight:700;font-size:29px;line-height:1.2;padding:9px 18px;margin-bottom:10px;border-radius:12px;background:#EEF3FB;color:#0B1530;border-left:7px solid #2060AF}
"""
def esc(s): return s
def html(sp, active, page, prof=True):
    cards=sp['cards']; n=len(cards)
    tt=sp['title']; two=len(tt)>40
    fs=60 if not two else 54
    ty=188; th=(fs*1.04*(2 if two else 1))
    by=ty+th+10
    top=by+28
    h=['<!doctype html><meta charset=utf-8><style>%s</style><body>'%CSS]
    h.append('<img id=logo src="data:image/svg+xml;base64,%s"><div id=hl></div><div id=fl></div>'%LOGO)
    h.append('<div class=kick>%s</div>'%sp['kick'])
    h.append('<div class=ttl style="font-size:%dpx">%s</div><div class=bar style="top:%dpx"></div>'%(fs,tt,by))
    for i,(lab,tx) in enumerate(cards):
        h.append('<div class="card%s" id=c%d style="top:%dpx"><div class=n>%d</div><b>%s</b> %s</div>'%(' on' if active==i else '',i,top,i+1,lab,tx))
    h.append('<div class=foot style="left:80px">SCIENZE UMANE</div><div class=foot style="right:80px">Pagina %d</div>'%page)
    if prof:
        h.append('<div class=cam></div><div class=band><div class=nm>Giorgio Mazzotti</div><div class=ms>Prof. di Scienze umane</div></div>')
        h.append('<div class=kw><h4>PAROLE CHIAVE</h4>%s</div>'%''.join('<span>%s</span>'%k for k in sp['kw'][:5]))
    s_top=top
    h.append("<i id=top data-t=%d></i>"%top)
    return ''.join(h)
class R:
    def __enter__(s):
        s.p=sync_playwright().start(); s.b=s.p.chromium.launch(args=["--allow-file-access-from-files"])
        s.pg=s.b.new_page(viewport={'width':1920,'height':1080}); return s
    def __exit__(s,*a): s.b.close(); s.p.stop()
    def slide(s,sp,active,page,out,prof=True):
        open('/tmp/_s.html','w').write(html(sp,active,page,prof))
        s.pg.goto('file:///tmp/_s.html'); s.pg.evaluate("document.fonts.ready")
        end=s.pg.evaluate("""async()=>{await document.fonts.ready;let y=+document.getElementById('top').dataset.t;const g=18;for(const c of document.querySelectorAll('.card')){c.style.top=y+'px';y+=c.offsetHeight+g;}return y-g}""")
        s.pg.screenshot(path=out)
        return end

def cover_html(prof,title,args):
    h=['<!doctype html><meta charset=utf-8><style>%s</style><body>'%CSS]
    h.append('<img id=logo src="data:image/svg+xml;base64,%s"><div id=hl></div><div id=fl></div>'%LOGO)
    h.append('<div class=kick style="top:170px;font-size:30px">SCIENZE UMANE · VIDEOLEZIONE</div>')
    h.append('<div class=ttl style="top:232px;font-size:92px;width:1290px">%s</div><div class=bar style="top:442px;width:110px"></div>'%title)
    h.append('<div class=abs style="left:80px;top:500px;width:1290px;background:#fff;border-radius:26px;box-shadow:0 16px 44px rgba(30,45,80,.14);border:2px solid #E3E6EC;padding:30px 44px 30px 44px">'
             '<div style="font-weight:800;font-size:26px;letter-spacing:.22em;color:#2060AF;margin-bottom:16px">ARGOMENTI</div>'
             +''.join('<div style="font-size:42px;font-weight:700;line-height:1.28;display:flex;gap:20px;align-items:center"><i style="display:inline-block;width:16px;height:16px;border-radius:50%%;background:#2060AF"></i>%s</div>'%a for a in args)+'</div>')
    h.append('<div class=foot style="left:80px">SCIENZE UMANE</div><div class=foot style="right:80px">Pagina 1</div>')
    if prof: h.append('<div class=cam></div><div class=band><div class=nm>Giorgio Mazzotti</div><div class=ms>Prof. di Scienze umane</div></div>')
    return ''.join(h)
def _cover(s,prof,out):
    open('/tmp/_c.html','w').write(cover_html(prof,*s)); s_=None
R.cover=lambda self,prof,out,title,args:(open('/tmp/_c.html','w').write(cover_html(prof,title,args)),self.pg.goto('file:///tmp/_c.html'),self.pg.evaluate("document.fonts.ready"),self.pg.screenshot(path=out))
