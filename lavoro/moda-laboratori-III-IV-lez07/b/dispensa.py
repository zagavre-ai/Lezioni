"""dispensa A4 orizzontale: una pagina per ogni schermata del video (stessa grafica), con strato di testo invisibile"""
import json,os,sys,re,io
sys.path.insert(0,'/home/user/w/b')
from playwright.sync_api import sync_playwright
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
from PIL import Image
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
OUT='/home/user/w/out/'
def snap_times(pid):
    d=json.load(open(OUT+pid+'.json'))
    if 'slides' in d and isinstance(d['slides'],list) and d['slides'] and isinstance(d['slides'][0],list):   # pezzo della prof
        S=d['slides']; T=[]
        for i,s in enumerate(S):
            t1=S[i+1][0] if i+1<len(S) else d['dur']
            T.append(max(s[0]+0.1,t1-0.2))
        return T
    if (pid.startswith('Q') or pid.startswith('VER_')) and 'T' in d.get('D',{}):
        D=d['D']; return [D['T']['rev']+0.6]
    if pid.startswith('MAP'): return [d.get('fine_voce',d['dur']-4)+1.5]
    return [d['dur']-0.9]
def pagine(items,cover_png,materia,titolo,out_pdf,pagine_titolo_skip=('SIGLA','SIGLA_FIN','COMPITI_INTRO')):
    PW,PH=landscape(A4); c=canvas.Canvas(out_pdf,pagesize=(PW,PH)); n=0
    def pag(img,testo):
        c.drawImage(ImageReader(img),0,0,PW,PH);
        t=c.beginText(20,PH-30); t.setTextRenderMode(3); t.setFont('Helvetica',8)
        for r in testo.split('\n'):
            if r.strip(): t.textLine(r.strip())
        c.drawText(t); c.showPage()
    if cover_png: pag(Image.open(cover_png).convert('RGB'),materia+'\n'+titolo)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=CH,args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        for pid in items:
            if pid in pagine_titolo_skip or not os.path.exists(OUT+pid+'.html'): continue
            pg.goto('file://'+OUT+pid+'.html'); pg.wait_for_timeout(300)
            for t in snap_times(pid):
                pg.evaluate(f'render({t})'); pg.wait_for_timeout(30)
                img=Image.open(io.BytesIO(pg.screenshot(type='png'))).convert('RGB')
                txt=pg.evaluate("Array.from(document.querySelectorAll('.card,.ln,.n,.q,.opt,.h,#tt,.tg')).filter(e=>parseFloat(getComputedStyle(e).opacity)>0.3||e.id=='tt').map(e=>e.innerText).join('\\n')")
                try:
                    dd=json.load(open(OUT+pid+'.json')).get('D',{})
                    if dd.get('kind')=='titolo': txt=dd['title']
                except Exception: pass
                pag(img,txt); n+=1
        br.close()
    c.save(); return n+1
