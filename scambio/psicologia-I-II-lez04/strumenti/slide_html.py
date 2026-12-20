# render PNG delle slide (modello Spagnolo), mappe e quadri; Playwright con chromium locale
import os,base64,json,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
ROOT='/home/user/Lezioni'
FONT=ROOT+'/kit/caratteri'
LOGO='data:image/svg+xml;base64,'+base64.b64encode(open(ROOT+'/kit/docenti/Telesio_logo_blu.svg','rb').read()).decode()
CSS="""
@font-face{font-family:'BG';font-weight:800;src:url('file://%(f)s/BricolageGrotesque-ExtraBold.ttf')}
@font-face{font-family:'FG';font-weight:400;src:url('file://%(f)s/Figtree-Regular.ttf')}
@font-face{font-family:'FG';font-weight:500;src:url('file://%(f)s/Figtree-Medium.ttf')}
@font-face{font-family:'FG';font-weight:700;src:url('file://%(f)s/Figtree-Bold.ttf')}
@font-face{font-family:'FG';font-weight:800;src:url('file://%(f)s/Figtree-ExtraBold.ttf')}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;background:#fff;color:#0B1530;font-family:'FG';position:relative;overflow:hidden}
.logo{position:absolute;left:80px;top:50px;height:56px}
.hl{position:absolute;left:80px;right:80px;top:124px;height:1px;background:#E3E8F0}
.kick{position:absolute;left:80px;top:146px;font-weight:700;font-size:26px;letter-spacing:.2em;color:#2060AF;text-transform:uppercase}
.ttl{position:absolute;left:80px;top:184px;width:1290px;font-family:'BG';font-weight:800;font-size:60px;line-height:1.05;color:#0B1530;letter-spacing:-.01em}
.bar{position:absolute;left:80px;top:262px;width:90px;height:7px;border-radius:4px;background:#2060AF}
.cards{position:absolute;left:80px;top:292px;width:1310px;display:flex;flex-direction:column;gap:22px}
.card{background:#fff;border:3px solid #E3E8F0;border-radius:22px;padding:20px 34px 20px 52px;font-size:40px;line-height:1.28;font-weight:400;box-shadow:0 10px 30px rgba(60,70,90,.12);position:relative}
.card b{font-weight:800}
.card.dim{opacity:.55}
.card.lit{border-color:#FFE600;border-width:5px;box-shadow:0 10px 34px rgba(60,70,90,.18)}
.card.lit:before{content:'';position:absolute;left:20px;top:34px;width:16px;height:16px;border-radius:50%;background:#FFE600;box-shadow:0 0 0 2px #0B1530}
.foot{position:absolute;left:80px;right:80px;top:980px;height:1px;background:#E3E8F0}
.fl{position:absolute;left:80px;top:1000px;font-weight:700;font-size:22px;letter-spacing:.18em;color:#2060AF}
.fr{position:absolute;right:80px;top:1000px;font-weight:700;font-size:22px;letter-spacing:.12em;color:#2060AF}
.cam{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:18px;box-shadow:0 14px 34px rgba(60,70,90,.28);background:#f4f6fa;overflow:hidden}
.band{position:absolute;left:1428px;top:462px;width:416px;padding:14px 22px 14px;background:#FFE600;transform:rotate(-1.4deg);box-shadow:0 8px 20px rgba(60,70,90,.22);border-radius:4px}
.band .n{font-family:'BG';font-weight:800;font-size:30px;line-height:1.1;color:#0B1530}
.band .m{font-weight:800;font-size:20px;letter-spacing:.06em;color:#0B1530;margin-top:2px}
.kw{position:absolute;left:1428px;top:620px;width:412px;background:#F4F7FC;border-radius:18px;padding:20px 26px 20px;box-shadow:0 8px 24px rgba(60,70,90,.12)}
.kw h4{font-weight:800;font-size:20px;letter-spacing:.16em;color:#2060AF;margin-bottom:10px;text-transform:uppercase}
.kw li{font-size:28px;font-weight:700;line-height:1.3;list-style:none;padding-left:20px;position:relative}
.kw li:before{content:'';position:absolute;left:0;top:13px;width:9px;height:9px;border-radius:50%;background:#2060AF}
""".replace("%(f)s",FONT)
def slide_html(titolo,cards,kw,lit,page,kicker,cam_img=None,prof=True):
    cs=''
    for i,(l,t) in enumerate(cards):
        cl='card'
        if lit is not None: cl+=' lit' if i==lit else ' dim'
        cs+='<div class="%s"><b>%s</b>%s</div>'%(cl,l,t)
    cam=''
    if prof:
        im='<img src="file://%s" style="width:100%%;height:100%%;object-fit:cover">'%cam_img if cam_img else ''
        cam='<div class="cam">%s</div><div class="band"><div class="n">Giorgio Mazzotti</div><div class="m">PROF. DI PSICOLOGIA</div></div>'%im
        if kw: cam+='<div class="kw"><h4>Parole chiave</h4><ul>%s</ul></div>'%''.join('<li>%s</li>'%k for k in kw[:5])
    return ('<!doctype html><meta charset=utf-8><style>%s</style><body><img class=logo src="%s"><div class=hl></div>'
      '<div class=kick>%s</div><div class=ttl>%s</div><div class=bar></div><div class=cards>%s</div>%s'
      '<div class=foot></div><div class=fl>PSICOLOGIA</div><div class=fr>Pagina %s</div></body>')%(CSS,LOGO,kicker,titolo,cs,cam,page)
class R:
    def __enter__(s):
        s.p=sync_playwright().start();s.b=s.p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--allow-file-access-from-files']);s.pg=s.b.new_page(viewport={'width':1920,'height':1080})
        return s
    def __exit__(s,*a):s.b.close();s.p.stop()
    def png(s,html,out,check=None):
        d=os.path.dirname(out);os.makedirs(d,exist_ok=True)
        tmp=out+'.html';open(tmp,'w').write(html);s.pg.goto('file://'+tmp);s.pg.evaluate('document.fonts.ready')
        r=None
        if check:r=s.pg.evaluate(check)
        s.pg.screenshot(path=out);os.remove(tmp);return r
