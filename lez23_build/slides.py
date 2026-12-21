import os, json, base64, sys
from playwright.sync_api import sync_playwright
Q=os.path.dirname(os.path.abspath(__file__))
LG=base64.b64encode(open(Q+'/Telesio_logo_blu.svg','rb').read()).decode()
CSS="""
@font-face{font-family:BG;font-weight:800;src:url('file://%(z)s/font/BricolageGrotesque-ExtraBold.ttf')}
@font-face{font-family:FG;font-weight:500;src:url('file://%(z)s/font/Figtree-Medium.ttf')}
@font-face{font-family:FG;font-weight:600;src:url('file://%(z)s/font/Figtree-SemiBold.ttf')}
@font-face{font-family:FG;font-weight:700;src:url('file://%(z)s/font/Figtree-Bold.ttf')}
@font-face{font-family:FG;font-weight:800;src:url('file://%(z)s/font/Figtree-ExtraBold.ttf')}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;background:#fff;font-family:FG;color:#0B1530;position:relative;overflow:hidden}
#logo{position:absolute;left:80px;top:48px;height:58px}
.hr{position:absolute;left:80px;width:1760px;height:1px;background:#E3E7EF}
#kick{position:absolute;left:80px;top:150px;font-weight:700;font-size:26px;letter-spacing:.14em;color:#2060AF;text-transform:uppercase;white-space:nowrap}
#title{position:absolute;left:80px;top:196px;width:1270px;font-family:BG;font-weight:800;color:#0B1530;line-height:1.05;letter-spacing:-.01em}
#bar{position:absolute;left:80px;height:6px;width:86px;background:#2060AF;border-radius:4px}
#cards{position:absolute;left:80px;width:1305px;display:flex;flex-direction:column;gap:26px}
.card{position:relative;border:2px solid #D6DCE8;border-radius:22px;background:#fff;padding:22px 34px 22px 74px;font-size:40px;line-height:1.3;font-weight:500;opacity:.55;box-shadow:0 10px 28px rgba(60,70,90,.10)}
.card b{font-weight:800;color:#2060AF}
.card .dot{position:absolute;left:28px;top:34px;width:26px;height:26px;border-radius:50%;background:#D6DCE8}
.card.on{opacity:1;border:6px solid #FFE600;padding:19px 31px 19px 71px;box-shadow:0 14px 34px rgba(60,70,90,.22)}
.card.on .dot{background:#FFE600;border:3px solid #0B1530;left:25px;top:31px}
#foot{position:absolute;left:80px;top:1000px;font-weight:700;font-size:22px;letter-spacing:.16em;color:#2060AF;text-transform:uppercase}
#pg{position:absolute;right:80px;top:1000px;font-weight:700;font-size:22px;letter-spacing:.16em;color:#2060AF}
#cam{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:14px;box-shadow:0 18px 44px rgba(60,70,90,.28);background:#E9ECF2}
#band{position:absolute;left:1428px;top:466px;width:416px;height:104px;background:#FFE600;transform:rotate(-1.4deg);border-radius:6px;box-shadow:0 12px 26px rgba(60,70,90,.25);padding:14px 24px}
#band .n{font-family:BG;font-weight:800;font-size:36px;line-height:1.1}
#band .r{font-weight:800;font-size:21px;letter-spacing:.06em;text-transform:uppercase;margin-top:6px}
.big{font-family:BG;font-weight:800;color:#0B1530;line-height:1.02;letter-spacing:-.02em}
.arg{display:flex;align-items:center;gap:26px}
.arg .num{width:62px;height:62px;border-radius:50%;background:#2060AF;color:#fff;font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center;flex:none}
"""
HTML="""<!doctype html><meta charset=utf-8><style>@@CSS@@</style><body>
<img id=logo src="data:image/svg+xml;base64,@@LG@@"><div class=hr style="top:124px"></div><div class=hr style="top:981px"></div>
<div id=kick></div><div id=title></div><div id=bar></div><div id=cards></div><div id=cam></div><div id=band><div class=n></div><div class=r></div></div>
<div id=foot></div><div id=pg></div>"""
HTML=HTML.replace("@@CSS@@",CSS.replace("%(z)s",Q)).replace("@@LG@@",LG)
JS=r"""
window.setup=function(s){
 const $=i=>document.getElementById(i);
 $('kick').textContent=s.kick||'';
 const t=$('title');t.innerHTML=s.title;t.style.fontSize=(s.tfs||58)+'px';
 const th=t.getBoundingClientRect().height;
 $('bar').style.top=(196+th+18)+'px';
 const c=$('cards');c.style.top=(196+th+60)+'px';
 c.innerHTML=(s.cards||[]).map((k,i)=>{
   const on=(i===s.active);
   const num=s.numbered?`<span class=num style="position:absolute;left:22px;top:22px;width:46px;height:46px;border-radius:50%;background:#2060AF;color:#fff;font-weight:800;font-size:28px;display:flex;align-items:center;justify-content:center">${i+1}</span>`:'<span class=dot></span>';
   return `<div class="card${on?' on':''}" style="${s.numbered?'padding-left:92px;':''}${(s.allon?'opacity:1':'')}">${num}${k[0]?`<b>${k[0]}</b>${k[1]?': ':''}`:''}${k[1]||''}</div>`}).join('');
 if(s.numbered){document.querySelectorAll('.card.on span').forEach(e=>{e.style.left='19px';e.style.top='19px'})}
 $('cam').style.display=s.cam?'block':'none';$('band').style.display=s.cam?'block':'none';
 $('band').querySelector('.n').textContent=s.prof||'';$('band').querySelector('.r').textContent=s.ruolo||'';
 $('foot').textContent=s.foot||'';$('pg').textContent=s.page?('Pagina '+s.page):'';
}
"""
def render(specs, outdir):
    os.makedirs(outdir,exist_ok=True)
    open(outdir+'/p.html','w').write(HTML)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--allow-file-access-from-files','--no-sandbox'])
        pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+os.path.abspath(outdir+'/p.html'));pg.evaluate("document.fonts.ready");pg.add_script_tag(content=JS)
        for name,s in specs.items():
            pg.evaluate("(s)=>setup(s)",s);pg.evaluate("document.fonts.ready")
            h=pg.evaluate("()=>{const c=document.getElementById('cards');return c.getBoundingClientRect().bottom}")
            if h>965: print('TROPPO ALTO',name,h)
            pg.screenshot(path=f'{outdir}/{name}.png')
        b.close()
if __name__=='__main__':
    render(json.load(open(sys.argv[1])),sys.argv[2])

def chunks(items):
    """items: {slide:(title,cards)} -> {slide:[[idx..],..]} con misura reale (max 3 card, altezza <= 960)"""
    out={}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--allow-file-access-from-files','--no-sandbox'])
        pg=b.new_page(viewport={'width':1920,'height':1080})
        os.makedirs('tst',exist_ok=True);open('tst/p.html','w').write(HTML)
        pg.goto('file://'+os.path.abspath('tst/p.html'));pg.evaluate("document.fonts.ready");pg.add_script_tag(content=JS)
        def h(title,cards):
            pg.evaluate("(s)=>setup(s)",dict(title=title,cards=cards,active=0,kick='x'))
            return pg.evaluate("()=>document.getElementById('cards').getBoundingClientRect().bottom")
        for k,(title,cards) in items.items():
            res=[];cur=[]
            for i,c in enumerate(cards):
                if cur and (len(cur)>=3 or h(title,[cards[j] for j in cur+[i]])>945):
                    res.append(cur);cur=[]
                cur.append(i)
            res.append(cur);out[k]=res
        b.close()
    return out
