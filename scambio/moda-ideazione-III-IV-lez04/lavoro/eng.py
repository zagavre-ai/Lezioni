import json,os,subprocess,hashlib,sys
from playwright.sync_api import sync_playwright
W='/tmp/lez/work'
CSS='''
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigM;src:url(file:///root/.fonts/Figtree-Medium.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
*{box-sizing:border-box}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Fig}
.k{position:absolute;left:60px;top:34px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:22px;font:700 20px FigB;color:#2060AF;letter-spacing:.04em}
.ttl{position:absolute;left:60px;top:96px;width:1330px;font:800 46px/1.1 Bri;color:#2060AF}
.card{position:absolute;left:60px;width:1320px;padding:22px 30px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 40px/1.45 Fig;color:#0B1530;box-shadow:0 6px 18px rgba(80,90,110,.15)}
.card.on{border-color:#2060AF;background:#fff;box-shadow:0 0 0 7px #FFE600,0 6px 18px rgba(80,90,110,.2)}
.card .dot{display:none}.card.on .dot{display:inline-block;width:16px;height:16px;border-radius:50%;background:#FFE600;border:2px solid #0B1530;margin-right:12px;vertical-align:middle;position:relative;top:-3px}
.card ul{margin:0;padding-left:34px}
.band{position:absolute;left:1450px;width:410px;background:#FFE600;border-radius:6px;padding:12px 16px;text-align:center;color:#0B1530}
.band b{display:block;font:700 28px FigB}.band span{display:block;font:600 20px/1.25 FigS;margin-top:4px}
.kw{position:absolute;left:1450px;width:410px}
.kw h4{margin:0 0 10px;font:700 20px FigB;color:#2060AF;letter-spacing:.06em}
.kw div{background:#fff;border:2px solid #CBD5E1;border-radius:8px;padding:7px 14px;margin-bottom:8px;font:600 26px FigS;box-shadow:0 3px 8px rgba(80,90,110,.12)}
.dk{background:linear-gradient(135deg,#0B1530,#16306b 60%,#0B1530);color:#fff}
'''
JS='''
window.ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
window.show=(id,t0,t,d)=>{const e=document.getElementById(id);if(!e)return;const p=ease((t-t0)/(d||0.5));e.style.opacity=p;e.style.transform=`translateY(${16*(1-p)}px)`};
'''
_pw=None;_br=None;_pg=None
def page():
    global _pw,_br,_pg
    if _pg is None:
        _pw=sync_playwright().start(); _br=_pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); _pg=_br.new_page(viewport={'width':1920,'height':1080})
    return _pg
def write_html(name,body,script,extra_css=''):
    p=f'{W}/scenes/{name}.html'
    open(p,'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra_css}</style></head><body>{body}<script>{JS}{script}</script></body></html>')
    return p
def render_scene(html,dur,events,out,win=0.8,still=None):
    """html con render(t). events: tempi in cui qualcosa si muove. Rende solo le finestre attive."""
    pg=page(); pg.goto('file://'+html); pg.wait_for_timeout(300)
    if still is not None:
        pg.evaluate(f'render({still})'); pg.screenshot(path=out); return
    n=int(round(dur*30)); fd=f'{W}/frames/{hashlib.md5(out.encode()).hexdigest()[:8]}'; os.makedirs(fd,exist_ok=True)
    act=[False]*n
    for e in events:
        for k in range(max(0,int((e-0.08)*30)),min(n,int((e+win)*30)+1)): act[k]=True
    act[0]=True
    files=[];last=None;cnt=0
    for k in range(n):
        if act[k] or last is None:
            f=f'{fd}/{k:06d}.jpg'; pg.evaluate(f'render({k/30:.4f})'); pg.screenshot(path=f,type='jpeg',quality=93); last=f
        files.append(last)
    lst=f'{fd}/l.txt'
    with open(lst,'w') as L:
        i=0
        while i<n:
            j=i
            while j+1<n and files[j+1]==files[i]: j+=1
            L.write(f"file '{files[i]}'\nduration {(j-i+1)/30:.5f}\n"); i=j+1
        L.write(f"file '{files[-1]}'\n")
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-vf','fps=30,format=yuv420p','-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','17',out],check=True)
    subprocess.run(['rm','-rf',fd])
