# genera le slide (PNG 1920x1080, senza webcam) in tutti gli stati: ogni card accesa
import json,sys,os,base64
from playwright.sync_api import sync_playwright
LOGO=open('/home/user/lav/str/scambio/strumenti/Telesio_logo_bianco.svg').read()
LOGOB=open('/home/user/Lezioni/kit/docenti/Telesio_logo_blu.svg').read()
D=json.load(open('/home/user/lav/tools/slides.json'))
F='/home/user/Lezioni/kit/caratteri/'
CSS="""
@font-face{font-family:BG;font-weight:800;src:url('file://@F@BricolageGrotesque-ExtraBold.ttf')}
@font-face{font-family:FG;font-weight:500;src:url('file://@F@Figtree-Medium.ttf')}
@font-face{font-family:FG;font-weight:700;src:url('file://@F@Figtree-Bold.ttf')}
@font-face{font-family:FG;font-weight:800;src:url('file://@F@Figtree-ExtraBold.ttf')}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;background:#fff;font-family:FG;color:#0B1530;position:relative;overflow:hidden}
.logo{position:absolute;left:80px;top:48px;height:58px}
.hr{position:absolute;left:80px;right:80px;height:1px;background:#e3e7ee}
.kick{position:absolute;left:80px;top:146px;font-weight:700;font-size:23px;letter-spacing:.16em;color:#2060AF;text-transform:uppercase}
.tit{position:absolute;left:80px;top:196px;width:1290px;font-family:BG;font-weight:800;font-size:62px;line-height:1.05;color:#0B1530}
.bar{position:absolute;left:80px;width:85px;height:6px;border-radius:4px;background:#2060AF}
.cards{position:absolute;left:80px;width:1306px;display:flex;flex-direction:column;gap:22px}
.card{background:#fff;border:2px solid #dfe5ef;border-radius:20px;padding:22px 30px 22px 54px;position:relative;box-shadow:0 10px 30px rgba(60,70,90,.10);line-height:1.28;font-weight:500;opacity:.55}
.card b{font-weight:800;color:#2060AF}
.card.on{opacity:1;border:4px solid #FFE600;box-shadow:0 10px 34px rgba(60,70,90,.18);background:#FFFEF0}
.card.on:before{content:'';position:absolute;left:20px;top:30px;width:18px;height:18px;border-radius:50%;background:#FFE600;border:2px solid #E0C800}
.card.all{opacity:1}
.cam{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:16px;box-shadow:0 18px 40px rgba(60,70,90,.28);background:#e8ebf0}
.band{position:absolute;left:1428px;top:468px;width:412px;padding:18px 24px;background:#FFE600;transform:rotate(-1.4deg);box-shadow:0 12px 28px rgba(60,70,90,.25);border-radius:6px}
.band .n{font-family:BG;font-weight:800;font-size:30px}.band .m{font-weight:800;font-size:19px;letter-spacing:.04em;margin-top:6px}
.kw{position:absolute;left:1428px;top:640px;width:412px}
.kw h4{font-weight:800;font-size:22px;letter-spacing:.14em;color:#2060AF;text-transform:uppercase;margin-bottom:14px}
.kw span{display:inline-block;background:#EAF1FB;color:#0B1530;font-weight:700;font-size:26px;padding:8px 16px;border-radius:12px;margin:0 8px 10px 0}
.foot{position:absolute;left:80px;right:80px;bottom:32px;font-weight:700;font-size:23px;letter-spacing:.12em;color:#2060AF;display:flex;justify-content:space-between}
""".replace("@F@",F)
def html(s,on,pag,cam=True):
    cards=''
    for i,c in enumerate(s['cards']):
        k=c.split(':',1); t='<b>%s:</b>%s'%(k[0],k[1]) if len(k)==2 else c
        cards+='<div class="card%s">%s</div>'%(' on' if i==on else '',t)
    kw=''.join('<span>%s</span>'%w for w in s['kw'][:5])
    return f"""<!doctype html><meta charset=utf-8><style>{CSS}</style><body>
<img class=logo src="data:image/svg+xml;base64,{base64.b64encode(LOGOB.encode()).decode()}">
<div class=hr style="top:124px"></div><div class=kick>{s['kick']}</div>
<div class=tit id=tit>{s['titolo']}</div><div class=bar id=bar></div>
<div class=cards id=cards>{cards}</div>
<div class=cam></div><div class=band><div class=n>Giorgio Mazzotti</div><div class=m>PROF. DI SCIENZE UMANE</div></div>
<div class=kw><h4>Parole chiave</h4>{kw}</div>
<div class=hr style="bottom:82px"></div><div class=foot><span>SCIENZE UMANE</span><span>Pagina {pag}</span></div>
<script>
document.fonts.ready.then(()=>{{const t=document.getElementById('tit');const h=t.offsetHeight;const bar=document.getElementById('bar');
bar.style.top=(196+h+14)+'px';const cs=document.getElementById('cards');const top=196+h+14+6+34;cs.style.top=top+'px';
const avail=1080-82-30-top;let fs=40;cs.style.fontSize=fs+'px';
while(cs.offsetHeight>avail&&fs>32){{fs--;cs.style.fontSize=fs+'px'}}
window.__fs=fs;}});
</script>"""
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True); info={}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROME','/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'),args=['--allow-file-access-from-files','--no-sandbox']); pg=b.new_page(viewport={'width':1920,'height':1080})
        for sid,s in D['slides'].items():
            for on in [-1]+list(range(len(s['cards']))):
                open(out+'/p.html','w').write(html(s,on,s['pag']))
                pg.goto('file://'+out+'/p.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
                fs=pg.evaluate('window.__fs'); info[sid]=fs
                pg.screenshot(path=f'{out}/{sid}_{on}.png')
        b.close()
    print(info)
