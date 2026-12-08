import sys,os,json,glob,html
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dati import *
from playwright.sync_api import sync_playwright
Q=os.path.dirname(os.path.abspath(__file__))
CHROME=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome')[0]
FONT="/home/user/Lezioni/kit/caratteri/"
CSS="""
@font-face{font-family:BG;font-weight:800;src:url('file://FONTDIRBricolageGrotesque-ExtraBold.ttf')}
@font-face{font-family:FG;font-weight:500;src:url('file://FONTDIRFigtree-Medium.ttf')}
@font-face{font-family:FG;font-weight:400;src:url('file://FONTDIRFigtree-Regular.ttf')}
@font-face{font-family:FG;font-weight:700;src:url('file://FONTDIRFigtree-Bold.ttf')}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;background:#fff;font-family:FG;color:#0B1530;position:relative;overflow:hidden}
#logo{position:absolute;left:80px;top:48px;height:58px}
.hr{position:absolute;left:80px;right:80px;height:1px;background:#E3E7EF}
.kick{position:absolute;left:80px;top:148px;font-weight:700;font-size:26px;letter-spacing:.12em;color:#2060AF;text-transform:uppercase}
.ttl{position:absolute;left:80px;top:196px;width:1290px;font-family:BG;font-weight:800;font-size:66px;line-height:1.05;color:#0B1530;letter-spacing:-.01em}
.bar{position:absolute;left:80px;height:7px;width:90px;background:#2060AF;border-radius:4px}
.cards{position:absolute;left:80px;width:1300px;display:flex;flex-direction:column;gap:22px}
.card{position:relative;background:#fff;border:3px solid #E3E7EF;border-radius:20px;padding:24px 34px 24px 56px;font-size:40px;line-height:1.5;font-weight:400;box-shadow:0 10px 30px rgba(60,70,90,.12);opacity:.55}
.card b{font-weight:700}
.card.on{opacity:1;border:6px solid #FFE600;padding:21px 31px 21px 53px}
.card i{position:absolute;left:22px;top:41px;width:18px;height:18px;border-radius:50%;background:#C9D1E0}
.card.on i{background:#FFE600;box-shadow:0 0 0 3px #0B1530 inset}
.camshadow{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:16px;background:#f2f4f8;box-shadow:0 18px 40px rgba(60,70,90,.28)}
.fascia{position:absolute;left:1428px;top:472px;width:412px;height:104px;background:#FFE600;transform:rotate(-2deg);border-radius:8px;box-shadow:0 10px 24px rgba(60,70,90,.25);padding:16px 22px}
.fascia .n{font-family:BG;font-weight:800;font-size:36px;line-height:1.1}
.fascia .m{font-weight:700;font-size:22px;letter-spacing:.06em;margin-top:6px;text-transform:uppercase}
.pk{position:absolute;left:1428px;top:640px;width:412px}
.pk h4{font-weight:700;font-size:24px;letter-spacing:.14em;color:#2060AF;margin-bottom:14px}
.pk span{display:inline-block;background:#EAF1FB;color:#0B1530;font-weight:700;font-size:28px;padding:8px 16px;border-radius:12px;margin:0 8px 10px 0}
.foot{position:absolute;left:80px;right:80px;top:981px;height:1px;background:#E3E7EF}
.fl{position:absolute;left:80px;top:1004px;font-weight:700;font-size:22px;letter-spacing:.12em;color:#2060AF;text-transform:uppercase}
.fr{position:absolute;right:80px;top:1004px;font-weight:700;font-size:22px;letter-spacing:.1em;color:#2060AF}
""".replace("FONTDIR",FONT)
def page(body):
    return '<!doctype html><meta charset=utf-8><style>%s</style><body>%s</body>'%(CSS,body)
def frame(kick,pag,cam=True,chiavi=()):
    h='<img id=logo src="file://%s/Telesio_logo_blu.svg"><div class=hr style="top:124px"></div>'%Q
    h+='<div class=kick>%s</div>'%html.escape(kick)
    if cam:
        h+='<div class=camshadow></div><div class=fascia><div class=n>%s</div><div class=m>Prof. di Storia</div></div>'%DOC
        if chiavi: h+='<div class=pk><h4>PAROLE CHIAVE</h4>%s</div>'%''.join('<span>%s</span>'%html.escape(c) for c in chiavi[:5])
    h+='<div class=foot></div><div class=fl>%s</div><div class=fr>Pagina %s</div>'%(MATERIA,pag)
    return h
def bold(t):
    if ':' in t[:60]:
        a,b=t.split(':',1); return '<b>%s:</b>%s'%(html.escape(a),html.escape(b))
    return html.escape(t)
def slide_html(sid,k,pag,kick,focus=False):
    sc=SCR[sid]; h=frame(kick,pag,True,sc.get('chiavi',()))
    tl=len(sc['title'])+len(sc.get('sub','') and ' · '+sc['sub'])
    two=len(sc['title'])>44
    t=sc['title']+('<br><span style="font-size:44px;color:#2060AF">%s</span>'%sc['sub'] if sc.get('sub') else '')
    h+='<div class=ttl>%s</div>'%t
    ty=196+(70*(2 if two else 1))+(52 if sc.get('sub') else 0)
    h+='<div class=bar style="top:%dpx"></div>'%(ty+18)
    if 'img' in sc:
        f='file://%s/img/%s.jpg'%(Q,sc['img'])
        h+='<div style="position:absolute;left:80px;top:%dpx;width:1300px;height:%dpx;display:flex;flex-direction:column;align-items:center"><img src="%s" style="max-height:%dpx;max-width:1180px;border-radius:14px;box-shadow:0 14px 34px rgba(60,70,90,.25)"><div style="margin-top:18px;font-size:30px;font-weight:500;text-align:center;color:#0B1530">%s</div></div>'%(ty+50,930-ty-50,f,930-ty-50-80,html.escape(sc['cap']))
    else:
        if focus: h+='<div class=cards id=cards style="top:%dpx">%s</div>'%(ty+50,''.join('<div class="card on" style="font-size:52px;line-height:1.45;padding:34px 40px 34px 62px"><i style="top:56px"></i>%s</div>'%bold(c) for j,c in enumerate(sc['cards']) if j==k))
        else: h+='<div class=cards id=cards style="top:%dpx">%s</div>'%(ty+50,''.join('<div class="card%s"><i></i>%s</div>'%(' on' if j==k else '',bold(c)) for j,c in enumerate(sc['cards'])))
    return h
def cover_html(pag,k=None):
    h=frame('Storia III',pag,False)
    h+='<div style="position:absolute;left:80px;top:230px;width:1700px;font-family:BG;font-weight:800;font-size:96px;line-height:1.08;color:#0B1530">%s</div>'%html.escape(TITOLO)
    h+='<div class=bar style="top:520px"></div>'
    h+='<div style="position:absolute;left:80px;top:570px;font-size:40px;line-height:1.6;font-weight:500">%s</div>'%''.join(('<div style="%s"><b style="color:#2060AF">%02d</b> &nbsp;%s</div>'%('opacity:%s;%s'%('0' if (k is not None and i>=k) else '1','background:#FFF8B8;border-radius:14px;padding:0 18px;margin-left:-18px;display:inline-block;border:3px solid #FFE600' if (k is not None and i==k-1) else 'display:inline-block' ),i+1,html.escape(a))+'<br>') for i,a in enumerate(ARGS))
    return h
def cover_cam_html(pag):
    h=frame('Storia III',pag,True)
    h+='<div style="position:absolute;left:80px;top:215px;width:1290px;font-family:BG;font-weight:800;font-size:72px;line-height:1.08;color:#0B1530">%s</div>'%html.escape(TITOLO)
    h+='<div class=bar style="top:520px"></div>'
    h+='<div style="position:absolute;left:80px;top:570px;font-size:38px;line-height:1.6;font-weight:500">%s</div>'%''.join('<div><b style="color:#2060AF">%02d</b> &nbsp;%s</div>'%(i+1,html.escape(a)) for i,a in enumerate(ARGS))
    return h
def render_states(jobs):
    # jobs: [(html_body, out_png)]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CHROME,args=['--no-sandbox','--allow-file-access-from-files'])
        pg=b.new_page(viewport={'width':1920,'height':1080})
        for body,out in jobs:
            out=os.path.abspath(out)
            open(out+'.html','w').write(page(body)); pg.goto('file://'+out+'.html'); pg.evaluate('document.fonts.ready')
            if pg.evaluate("(()=>{const c=document.getElementById('cards');return c?c.getBoundingClientRect().bottom:0})()")>972: print('OVERFLOW',out)
            pg.screenshot(path=out); os.remove(out+'.html')
        b.close()
if __name__=='__main__':
    os.makedirs('sl',exist_ok=True); jobs=[]
    for sid,sc in SCR.items():
        n=len(sc.get('cards',[])) or 1
        for k in range(n):
            jobs.append((slide_html(sid,k,PAG[sid],'%02d · %s'%(sc['arg'],ARGS[sc['arg']-1])),'sl/%s_%d.png'%(sid,k)))
            if 'cards' in sc: jobs.append((slide_html(sid,k,PAG[sid],'%02d · %s'%(sc['arg'],ARGS[sc['arg']-1]),True),'sl/%s_%df.png'%(sid,k)))
    jobs.append((cover_cam_html(1),'sl/cover_cam.png')); jobs.append((cover_html(1),'sl/cover.png'))
    render_states(jobs); print(len(jobs))
