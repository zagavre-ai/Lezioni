import sys,os,json
sys.path.insert(0,os.path.dirname(__file__))
from cfg import *
import bpiece as B
from playwright.sync_api import sync_playwright
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
import mappe_def
CH='/opt/pw-browsers/chromium'
def make(out):
    tmp=W+'mappe/pdf/';os.makedirs(tmp,exist_ok=True)
    # copertina identica a COV1 (stato finale) con in più la scritta MAPPE
    hp=W+'out/P1/COV1.html';html=open(hp).read()
    html=html.replace('</body>','<div style="position:absolute;left:120px;top:20px;font:800 64px BricolageGrotesque,Bri,sans-serif;color:#FFE600;letter-spacing:.12em">MAPPE</div></body>')
    open(W+'mappe/pdf/cop.html','w').write(html)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=CH,args=['--no-sandbox']);pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+W+'mappe/pdf/cop.html');pg.wait_for_timeout(600);pg.evaluate('render(99)');pg.screenshot(path=tmp+'cop.png')
        for n in mappe_def.M:
            pg.goto('file://'+W+f'mappe/v{n}.html');pg.wait_for_timeout(500);pg.screenshot(path=tmp+f'm{n}.png')
        br.close()
    pw,ph=landscape(A4);hh=pw*9/16;c=canvas.Canvas(out,pagesize=landscape(A4))
    def page(img,txt):
        c.drawImage(ImageReader(img),0,(ph-hh)/2,width=pw,height=hh)
        to=c.beginText(10,ph-14);to.setTextRenderMode(3);to.setFont('Helvetica',7)
        for l in txt: to.textLine(l)
        c.drawText(to);c.showPage()
    page(tmp+'cop.png',['MAPPE',SUBJ,TITLE])
    for n,sp in mappe_def.M.items():
        page(tmp+f'm{n}.png',[sp['q'],sp['center']]+[l for col in sp['cols'] for br in col['br'] for l in [br['head']]+[t for k,t in br['body']]])
    c.setTitle('Mappe - '+TITLE);c.save()
if __name__=='__main__': make(W+'out/fin/Mappe_Laboratori_Lez5_A4.pdf')
