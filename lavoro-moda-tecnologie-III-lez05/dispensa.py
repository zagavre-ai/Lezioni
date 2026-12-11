import json, os, re, sys
sys.path.insert(0,'/tmp/claude-0/s/025261202947/scratchpad/lez05/build')
from lib import *
from slides import S
import scenes as SC
from playwright.sync_api import sync_playwright
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
def strip(h): return re.sub(r'<[^>]+>',' ',h.replace('<br>','\n'))
pages=[]  # (png, testo)
OUT=f'{B}/dispensa'; os.makedirs(OUT,exist_ok=True)
with sync_playwright() as p:
    b=browser(p); pg=b.new_page(viewport={'width':1920,'height':1080})
    def shot(html,name,final_t=None,data=None):
        f=f'{OUT}/{name}.html'; open(f,'w').write(html)
        if data is not None: pg.add_init_script('window.DATA='+json.dumps(data))
        pg.goto('file://'+f); pg.wait_for_timeout(250)
        if final_t is not None: pg.evaluate(f'render({final_t})')
        png=f'{OUT}/{name}.png'; pg.screenshot(path=png); return png
    pages.append((shot(copertina_html(False,hi=-1).replace('id=fd','id=fx'),'p001'),f'{MATERIA}. Tessitura · Parte II. Tecnico Sistema Moda · III anno. '+'. '.join(TOPICS)))
    pn=2
    h=argomenti_html(-1,pn).replace('<div class=ring></div>','').replace(f'<div class=band><div class=n>Prof.ssa Piera Caputi</div><div class=m>{MAT}</div></div>','')
    pages.append((shot(h,'p002'),'Gli argomenti della lezione. '+'. '.join(TOPICS))); pn=3
    for a in range(1,7):
        lab=f'TESSITURA · PARTE II · {a} · {ARG[a-1]["brev"].upper()}'
        for si,(title,kw,cards) in enumerate(S[a]['slides']):
            h=slide_html(lab,title,[c[1] for c in cards],kw,pn,len(cards),tondo=False)
            h=re.sub(r'<div class=band>.*?</div></div>','',h,flags=re.S).replace('card on','card')
            pages.append((shot(h,f'p{pn:03d}'),title+'. '+' '.join(strip(c[1]) for c in cards)+' Parole chiave: '+', '.join(kw))); pn+=1
        # pillola: stato finale (tutte le righe)
        n,ev,h,data=SC.piece(f'R{a}'); data=dict(data); data['dur']=n/30
        t_end=data['steps'][-1][1]-0.05
        h=h.replace('<div class=foot><div>'+MAT+'</div><div></div></div>',f'<div class=foot><div>{MAT}</div><div>Pagina {pn}</div></div>')
        pages.append((shot(h,f'p{pn:03d}',final_t=t_end,data=data),'Ripasso. '+ARG[a-1]['titolo']+'. '+' '.join(x[0] for x in data['righe']))); pn+=1
    for nm,pid in [('Glossario','GL'),('Ripasso finale','RF')]:
        n,ev,h,data=SC.piece(pid); data=dict(data); data['dur']=n/30
        for k,pgi in enumerate(data['pages']):
            d2=dict(data); d2['pages']=[pgi]
            h2=h.replace('<div class=foot><div>'+MAT+'</div><div></div></div>',f'<div class=foot><div>{MAT}</div><div>Pagina {pn}</div></div>')
            pages.append((shot(h2,f'p{pn:03d}',final_t=data['steps'][pgi[-1]][1]-0.05,data=d2),nm+'. '+' '.join((data['righe'][i][0]+'. '+(data['righe'][i][1] or '')) for i in pgi))); pn+=1
    b.close()
W,H=landscape(A4); c=canvas.Canvas(f'{B}/Tecnologie_Lez5_Dispensa_Parte1.pdf',pagesize=(W,H))
c.setTitle('Tessitura · Parte II'); c.setAuthor('Centro Studi Telesio'); c.setSubject(MATERIA)
for png,txt in pages:
    hh=W*9/16; c.drawImage(ImageReader(png),0,(H-hh)/2,W,hh)   # 16:9 su A4 orizzontale: a tutta larghezza
    t=c.beginText(20,H-30); t.setTextRenderMode(3); t.setFont('Helvetica',8)
    import textwrap
    txt=txt.replace('−','-').replace('–','-').replace('’',"'")
    for line in textwrap.wrap(txt,170)[:60]: t.textLine(line.encode('latin-1','replace').decode('latin-1'))
    c.drawText(t); c.showPage()
c.save(); print(len(pages),'pagine')
