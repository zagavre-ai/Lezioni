import sys,os,json,base64
sys.path.insert(0,'/home/user/lav/tools')
import slides as S, cover as C
from playwright.sync_api import sync_playwright
D=S.D['slides']
def page(s,pag):
    logo=base64.b64encode(S.LOGOB.encode()).decode()
    cards=''
    for c in s['cards']:
        k=c.split(':',1); cards+='<div class="card all"><b>%s:</b>%s</div>'%(k[0],k[1])
    kw=''.join('<span>%s</span>'%w for w in s['kw'][:5])
    return f"""<!doctype html><meta charset=utf-8><style>{S.CSS}.cards{{width:1760px}}.kw2{{position:absolute;left:80px;bottom:110px}}.kw2 span{{display:inline-block;background:#EAF1FB;font-weight:700;font-size:26px;padding:8px 16px;border-radius:12px;margin:0 8px 0 0}}.kw2 h4{{display:inline-block;font-weight:800;font-size:22px;letter-spacing:.14em;color:#2060AF;margin-right:18px}}</style><body>
<img class=logo src="data:image/svg+xml;base64,{logo}"><div class=hr style="top:124px"></div><div class=kick>{s['kick']}</div><div class=tit style="width:1760px" id=tit>{s['titolo']}</div><div class=bar id=bar></div>
<div class=cards id=cards style="font-size:38px">{cards}</div><div class=kw2><h4>PAROLE CHIAVE</h4>{kw}</div>
<div class=hr style="bottom:82px"></div><div class=foot><span>SCIENZE UMANE</span><span>Pagina {pag}</span></div>
<script>document.fonts.ready.then(()=>{{const t=document.getElementById('tit');const h=t.offsetHeight;document.getElementById('bar').style.top=(196+h+14)+'px';document.getElementById('cards').style.top=(196+h+14+6+34)+'px';window.__ok=1}})</script>"""
if __name__=='__main__':
    out='/home/user/lav/build/disp';os.makedirs(out,exist_ok=True);pages=[]
    order=['S1','S2a','S2b','S3a','S3b','MxA','MxB','WbA','WbB','Fn','CmA','CmB','UnA','UnB','PvA','PvB']
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--allow-file-access-from-files','--no-sandbox']);pg=b.new_page(viewport={'width':1920,'height':1080})
        for i,k in enumerate(order):
            s=D[k]; open(out+'/p.html','w').write(page(s,s['pag'])); pg.goto('file://'+out+'/p.html'); pg.wait_for_function('window.__ok===1'); pg.wait_for_timeout(100)
            f=f'{out}/{i+3:02d}.png'; pg.screenshot(path=f)
            txt=s['kick']+'\n'+s['titolo']+'\n'+'\n'.join(s['cards'])+'\nParole chiave: '+', '.join(s['kw'])+'\nSCIENZE UMANE Pagina %d'%s['pag']
            pages.append((f,txt))
        b.close()
    json.dump(pages,open(out+'/pages.json','w'),ensure_ascii=False)
