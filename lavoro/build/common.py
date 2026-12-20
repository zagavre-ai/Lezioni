import os, sys, json, subprocess, shutil, html, math
from playwright.sync_api import sync_playwright
REPO='/home/user/Lezioni'; W='/tmp/claude-0/w'; B=W+'/build'; OUT=B+'/out'
os.makedirs(OUT,exist_ok=True)
FONTS=REPO+'/kit/caratteri'
LOGO=REPO+'/kit/docenti/Telesio_logo_blu.svg'
MATERIA='SCIENZE UMANE'; TITOLO="GLI AUTORI CLASSICI DELLA SOCIOLOGIA"
FASCIA_NOME='Giorgio Mazzotti'; FASCIA_RUOLO='PROF. DI SCIENZE UMANE'
CSS = '''
@font-face{font-family:Figtree;font-weight:400;src:url(file://%(f)s/Figtree-Regular.ttf)}
@font-face{font-family:Figtree;font-weight:500;src:url(file://%(f)s/Figtree-Medium.ttf)}
@font-face{font-family:Figtree;font-weight:600;src:url(file://%(f)s/Figtree-SemiBold.ttf)}
@font-face{font-family:Figtree;font-weight:700;src:url(file://%(f)s/Figtree-Bold.ttf)}
@font-face{font-family:Figtree;font-weight:800;src:url(file://%(f)s/Figtree-ExtraBold.ttf)}
@font-face{font-family:Bricolage;font-weight:800;src:url(file://%(f)s/BricolageGrotesque-ExtraBold.ttf)}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1920px;height:1080px;overflow:hidden;font-family:Figtree,sans-serif;color:#0B1530}
body{background:#fff;position:relative}
.abs{position:absolute}
.logo{position:absolute;left:62px;top:36px;height:84px}
.rule{position:absolute;left:80px;right:80px;top:124px;height:1px;background:#E3E8F0}
.rule.b{top:981px}
.foot{position:absolute;top:998px;font-weight:700;font-size:22px;letter-spacing:.14em;color:#2060AF}
.sec{position:absolute;left:80px;top:146px;font-weight:700;font-size:24px;letter-spacing:.16em;color:#2060AF;text-transform:uppercase;width:1300px}
.title{position:absolute;left:80px;top:196px;width:1300px;font-family:Bricolage;font-weight:800;font-size:64px;line-height:1.06;color:#0B1530}
.bar{position:absolute;left:80px;width:86px;height:7px;background:#2060AF;border-radius:4px}
.card{position:absolute;left:80px;width:1300px;background:#fff;border:2px solid #E3E8F0;border-radius:22px;padding:16px 34px 16px 74px;font-size:40px;line-height:1.5;font-weight:500;box-shadow:0 10px 30px rgba(60,72,100,.10);transition:none}
.card b{font-weight:800}
.card .dot{position:absolute;left:28px;top:40px;width:22px;height:22px;border-radius:50%%;background:#C9D0DC}
.card.dim{opacity:.55}
.card.on{border:6px solid #FFE600;padding:12px 30px 12px 70px;box-shadow:0 12px 34px rgba(60,72,100,.18)}
.card.on .dot{background:#FFE600;box-shadow:0 0 0 3px #0B1530;left:26px}
.cam{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:14px;background:#EEF0F4;box-shadow:0 18px 40px rgba(60,72,100,.25)}
.band{position:absolute;left:1428px;top:466px;width:416px;height:106px;background:#FFE600;transform:rotate(-1.6deg);border-radius:6px;box-shadow:0 12px 26px rgba(60,72,100,.22);padding:18px 24px}
.band .n{font-family:Bricolage;font-weight:800;font-size:34px;line-height:1.1}
.band .r{font-weight:800;font-size:19px;letter-spacing:.06em;margin-top:8px}
.kw{position:absolute;left:1428px;top:640px;width:412px}
.kw h4{font-weight:700;font-size:22px;letter-spacing:.16em;color:#2060AF;margin-bottom:14px}
.kw span{display:inline-block;background:#EEF3FA;border:2px solid #CFE0F5;color:#0B1530;font-weight:700;font-size:28px;padding:4px 16px;border-radius:999px;margin:0 10px 12px 0}
/* schede scure */
.dk{background:transparent;color:#fff}
.dk .logo{filter:brightness(0) invert(1)}
.dtag{position:absolute;left:120px;top:300px;font-weight:700;font-size:28px;letter-spacing:.2em;color:#FFE600}
.dtit{position:absolute;left:120px;width:1680px;font-family:Bricolage;font-weight:800;color:#fff;line-height:1.05}
'''%{'f':FONTS}
_pw=None;_br=None;_pg=None
def page():
    global _pw,_br,_pg
    if _pg is None:
        _pw=sync_playwright().start(); _br=_pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); _pg=_br.new_page(viewport={'width':1920,'height':1080})
    return _pg
def shot(body, path, transparent=False, extra_css='', check=None):
    h='<!doctype html><html><head><meta charset="utf-8"><style>%s%s</style></head><body%s>%s</body></html>'%(CSS,extra_css,' style="background:transparent"' if transparent else '',body)
    f=path+'.html'; open(f,'w').write(h)
    pg=page(); pg.goto('file://'+f); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(60)
    res=None
    if check: res=pg.evaluate(check)
    pg.screenshot(path=path,omit_background=transparent)
    try:
        bx=pg.evaluate("(()=>{const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const t=n.textContent.trim();if(!t)continue;if(n.parentElement.closest('style,script'))continue;const r=document.createRange();r.selectNodeContents(n);const b=r.getBoundingClientRect();if(b.width<1)continue;out.push([t,b.left,b.top,b.width,b.height])}return out})()")
        json.dump(bx,open(path+'.boxes.json','w'),ensure_ascii=False)
    except Exception as e: print('boxes?',e)
    os.remove(f)
    return res
def sh(c, **k): return subprocess.run(c, capture_output=True, text=True, **k)
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout or 0)
def ff(args, log=None):
    r=subprocess.run(['ffmpeg','-v','error','-y']+args,capture_output=True,text=True)
    if r.returncode: print('FFMPEG ERR',r.stderr[-1500:]); raise SystemExit(1)
