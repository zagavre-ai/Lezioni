import json,os,sys
from playwright.sync_api import sync_playwright
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from lib import *
from slides import page_html
import scenes,approf,finali,maps
D=W+'/dsp/';os.makedirs(D,exist_ok=True)
PL={x['id']:x for x in json.load(open(W+'/plan.json'))}
def shots(order):
    """order: lista di ('p',id)|('k',pack,t)|('m',n,page) -> lista (png,testo)"""
    out=[];n=0
    with sync_playwright() as p:
        br=browser(p);pg=br.new_page(viewport={'width':1920,'height':1080})
        for it in order:
            pg.close();pg=br.new_page(viewport={'width':1920,'height':1080})
            if it[0]=='p':
                for s in PL[it[1]]['slides']:
                    pg.set_content(page_html(s['kick'],s['title'],espandi(s['cards']),s['kw'],s['page'],True));pg.wait_for_timeout(150);pg.evaluate('layout()');pg.evaluate('drawAll()');pg.add_style_tag(content='#ring{display:none}')
                    f=D+f'p{n:03d}.png';pg.screenshot(path=f);out.append((f,pg.evaluate('document.body.innerText')));n+=1
            else:
                pk=it[1];hp=D+f'h{n:03d}.html';open(hp,'w').write(pk['html']);pg.goto('file://'+hp);pg.wait_for_timeout(400)
                t=it[2] if it[2] is not None else pk['dur']-0.6
                pg.evaluate(f'render({t})');pg.wait_for_timeout(100)
                f=D+f'p{n:03d}.png';pg.screenshot(path=f);out.append((f,pg.evaluate('document.body.innerText')));n+=1
        br.close()
    return out
def pdf(pages,out,footer=None):
    PW,PH=landscape(A4);c=canvas.Canvas(out,pagesize=(PW,PH))
    for f,tx in pages:
        c.drawImage(ImageReader(f),0,0,PW,PW*1080/1920 if PW*1080/1920<=PH else PH)
        h=PW*1080/1920;o=c.beginText(20,PH-20);o.setTextRenderMode(3);o.setFont('Helvetica',8)
        for l in tx.splitlines():
            if l.strip():
                try:o.textLine(l.encode('latin-1','replace').decode('latin-1'))
                except Exception:pass
        c.drawText(o);c.showPage()
    c.save()
def coverpack(maps_=False):
    p=scenes.cover();h=p['html']
    if maps_:h=h.replace('<div id="t"','<div id="mp" style="position:absolute;left:94px;top:200px;font:800 40px FigB;letter-spacing:.2em;color:#FFE600">MAPPE</div><div id="t"')
    p['html']=h;return p
ORD1=[('k',coverpack(),None),('p','PI'),('k',scenes.argomenti(),None),
 ('k',scenes.titolo(1),None),('p','A1a'),('k',approf.A1(),None),('p','A1b'),('k',maps.mapscene(1,static=True,page=0),None),('k',scenes.pillola(1),None),('k',scenes.quiz(1),None),
 ('k',scenes.titolo(2),None),('p','A2a'),('k',approf.A2(),None),('p','A2b'),('k',maps.mapscene(2,static=True,page=0),None),('k',scenes.pillola(2),None),('k',scenes.quiz(2),None)]
ORD2=[('k',finali.spiegone(),None),
 ('k',scenes.titolo(3),None),('p','A3a'),('k',approf.A3(),None),('p','A3b'),('k',scenes.pillola(3),None),('k',scenes.quiz(3),None),
 ('k',scenes.titolo(4),None),('p','A4a'),('k',approf.A4(),None),('p','A4b'),('k',maps.mapscene(3,static=True,page=0),None),('k',maps.mapscene(4,static=True,page=0),None),('k',scenes.pillola(4),None),('k',scenes.quiz(4),None),
 ('k',finali.glossario(),None),('k',finali.ripasso_finale(),None),('k',finali.mappa_finale(),None),('k',scenes.verifica(),None)]
if __name__=='__main__':
    OUT=sys.argv[1]
    pg=shots(ORD1+ORD2)
    # mappe: static map pages (per il PDF a parte)
    pdf(pg,OUT+'/dispensa_A4.pdf')
    mp=shots([('k',coverpack(True),None)]+[('k',maps.mapscene(n,static=True,page=0),None) for n in (1,2,3,4)])
    pdf(mp,OUT+'/mappe_A4.pdf')
    print(len(pg),len(mp))
