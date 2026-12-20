import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from slides_data import P
from playwright.sync_api import sync_playwright
HTML="""<!doctype html><meta charset=utf-8><style>
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;background:#fff;font-family:'Figtree';color:#0B1530;position:relative;overflow:hidden}
h1{position:absolute;left:96px;top:52px;width:1260px;font-family:'Bricolage Grotesque';font-weight:800;font-size:60px;line-height:1.05;color:#2060AF;letter-spacing:-.01em}
#cards{position:absolute;left:96px;width:1260px;display:flex;flex-direction:column;gap:22px}
.card{border:5px solid #E3E8F2;border-radius:22px;padding:16px 34px 18px 56px;font-size:40px;line-height:1.28;font-weight:500;position:relative;background:#fff;box-shadow:0 8px 24px rgba(40,55,90,.10)}
.card b{font-weight:800}
.card.dim{opacity:.55}
.card.on{border-color:#FFE600;box-shadow:0 0 0 4px rgba(255,230,0,.55),0 10px 28px rgba(40,55,90,.16)}
.card.on:before{content:'';position:absolute;left:22px;top:36px;width:18px;height:18px;border-radius:50%;background:#FFE600;border:2px solid #0B1530}
#cam{position:absolute;left:1428px;top:148px;width:412px;height:309px;background:#e9edf4;box-shadow:0 14px 34px rgba(60,70,90,.35)}
#band{position:absolute;left:1428px;top:457px;width:412px;height:84px;background:#FFE600;color:#0B1530;font-weight:700;font-size:27px;line-height:1.2;padding:10px 16px;display:flex;flex-direction:column;justify-content:center}
#kw{position:absolute;left:1428px;top:590px;width:412px}
#kw h2{font-weight:700;font-size:26px;letter-spacing:.14em;color:#2060AF;margin-bottom:14px}
#kw div.k{font-weight:700;font-size:30px;background:#FFF9C2;border-radius:12px;padding:8px 16px;margin-bottom:10px;border-left:8px solid #FFE600}
#pg{position:absolute;left:96px;right:96px;top:1020px;font-weight:700;font-size:26px;color:#5A6B8A;display:flex;justify-content:space-between}
</style><body>
<h1>@T@</h1>
<div id=cards style="top:@TOP@px">@CARDS@</div>
<div id=cam></div><div id=band><span>Giorgio Mazzotti</span><span style="font-weight:500">Prof. di Scienze umane</span></div>
<div id=kw><h2>PAROLE CHIAVE</h2>@KWS@</div>
<div id=pg><span>Scienze umane</span><span>Pagina @N@</span></div>"""
def html(p,n,on):
    cards=''
    for i,(h,t) in enumerate(p['c']):
        cl='card'+(' on' if on==i else (' dim' if on is not None else ''))
        cards+=f'<div class="{cl}"><b>{h}</b>{t}</div>'
    two=len(p['t'])>46
    top=215 if two else 145
    return HTML.replace('@T@',p['t']).replace('@TOP@',str(top)).replace('@CARDS@',cards).replace('@KWS@',''.join(f'<div class=k>{k}</div>' for k in p['kw'][:5])).replace('@N@',str(n))
def render(outdir):
    os.makedirs(outdir,exist_ok=True)
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page(viewport={'width':1920,'height':1080})
        res={}
        for n,p in enumerate(P,1):
            for on in [None]+list(range(len(p['c']))):
                pg.set_content(html(p,n,on));pg.evaluate("document.fonts.ready")
                f=f"{outdir}/{p['id']}_{'x' if on is None else on}.png";pg.screenshot(path=f)
            hh=pg.evaluate("document.getElementById('cards').getBoundingClientRect().bottom")
            lines=pg.evaluate("document.querySelector('h1').getBoundingClientRect().bottom")
            res[p['id']]=dict(cards_bottom=hh,h1_bottom=lines)
        b.close()
    json.dump(res,open(outdir+'/misure.json','w'),indent=1);print(res)
if __name__=='__main__': render(sys.argv[1])
