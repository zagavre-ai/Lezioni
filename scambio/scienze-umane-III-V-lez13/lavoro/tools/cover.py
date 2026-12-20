import sys,os,json,base64
sys.path.insert(0,'/home/user/lav/tools')
import slides as S
from playwright.sync_api import sync_playwright
ARG=["Che cos'è la stratificazione sociale","Le teorie sulla stratificazione","La stratificazione in epoca contemporanea","La povertà"]
def page(kind,pag,cam,on=-1):
    logo=base64.b64encode(S.LOGOB.encode()).decode()
    camh='<div class=cam></div><div class=band><div class=n>Giorgio Mazzotti</div><div class=m>PROF. DI SCIENZE UMANE</div></div>' if cam else ''
    if kind=='cover':
        body=f"""<div class=kick>SCIENZE UMANE · VIDEOLEZIONE</div>
<div style="position:absolute;left:80px;top:215px;width:1290px;font-family:BG;font-weight:800;font-size:88px;line-height:1.04;text-transform:uppercase">La stratificazione sociale e le disuguaglianze</div>
<div class=bar style="top:500px"></div>
<div style="position:absolute;left:80px;top:560px;width:1000px;background:#F4F7FC;border:2px solid #dfe5ef;border-radius:22px;padding:28px 40px;box-shadow:0 10px 30px rgba(60,70,90,.10)">
<div style="font-weight:800;font-size:22px;letter-spacing:.16em;color:#2060AF;margin-bottom:14px">ARGOMENTI</div>
{''.join(f'<div style="font-weight:700;font-size:36px;line-height:1.45;display:flex;gap:18px"><span style="color:#2060AF">{i+1}</span><span>{a}</span></div>' for i,a in enumerate(ARG))}</div>"""
    else:
        items=''.join(f'<div class="card{" on" if i==on else ""}" style="padding-left:60px;font-weight:700;font-size:44px"><b style="font-size:44px;margin-right:20px">{i+1}</b>{a}</div>' for i,a in enumerate(ARG))
        body=f"""<div class=kick>SCIENZE UMANE · VIDEOLEZIONE</div><div class=tit>Gli argomenti di oggi</div><div class=bar style="top:276px"></div>
<div class=cards style="top:330px;width:1700px">{items}</div>"""
    return f"""<!doctype html><meta charset=utf-8><style>{S.CSS}</style><body><img class=logo src="data:image/svg+xml;base64,{logo}"><div class=hr style="top:124px"></div>{body}{camh}
<div class=hr style="bottom:82px"></div><div class=foot><span>SCIENZE UMANE</span><span>Pagina {pag}</span></div>"""
if __name__=='__main__':
    out='/home/user/lav/build/cover';os.makedirs(out,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=S.__dict__.get('CH','/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'),args=['--allow-file-access-from-files','--no-sandbox']);pg=b.new_page(viewport={'width':1920,'height':1080})
        def shot(h,name):
            open(out+'/p.html','w').write(h);pg.goto('file://'+out+'/p.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'/home/user/lav/build/{name}.png')
        shot(page('cover',1,False),'cover'); shot(page('cover',1,True),'cover_box')
        for i in [-1,0,1,2,3]: shot(page('arg',2,False,i),f'arg_{i}')
        b.close()
