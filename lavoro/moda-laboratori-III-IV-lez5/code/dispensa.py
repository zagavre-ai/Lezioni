import sys,os,json
sys.path.insert(0,os.path.dirname(__file__))
from cfg import *
import assemble as AS
from playwright.sync_api import sync_playwright
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
CH='/opt/pw-browsers/chromium'
def pages(part):
    od=W+f'out/P{part}';info=json.load(open(od+'/info.json'))['info'];out=[]
    for n in AS.plan(part):
        if n in('SIG','SIGF'): continue
        hp=f'{od}/{n}.html'
        if n[0]=='D' and n[1:].isdigit():
            j=json.load(open(f'{od}/D{n[1:]}.json'))
            for g in j['groups']: out.append((hp,min(g['end']-0.35,max(g['start']+0.5,(g['cards'][-1]['t']+1.0) if g['cards'] else g['start']+1))))
        elif n.startswith('COV'): out.append((hp,1.0))
        elif n=='RCP':
            j=json.load(open(f'{od}/RCP.json'))
            for it in j['items']: out.append((hp,it['t']+1.0))
        elif n[0]=='T' or n[0]=='Q' or n.startswith('FIN'): out.append((hp,info[n]['L']-1.0))
        else: out.append((hp,info[n]['L']-0.6))
    return out
def make(part,outpdf):
    P=pages(part);tmp=W+f'out/disp{part}';os.makedirs(tmp,exist_ok=True)
    c=canvas.Canvas(outpdf,pagesize=landscape(A4));pw,ph=landscape(A4);hh=pw*9/16
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=CH,args=['--no-sandbox']);pg=br.new_page(viewport={'width':1920,'height':1080})
        cur=None
        for i,(hp,t) in enumerate(P):
            if hp!=cur: pg.goto('file://'+hp);pg.wait_for_timeout(500);pg.add_style_tag(content='#ring{display:none!important}');cur=hp
            pg.evaluate(f'render({t:.3f})');f=f'{tmp}/p{i:03d}.png';pg.screenshot(path=f)
            txt=pg.evaluate("document.body.innerText").strip().split('\n')
            c.drawImage(ImageReader(f),0,ph-hh-(ph-hh)/2,width=pw,height=hh)
            to=c.beginText(10,ph-14);to.setTextRenderMode(3);to.setFont('Helvetica',7)
            for l in txt:
                if l.strip(): to.textLine(l.encode('latin-1','replace').decode('latin-1') if False else l)
            c.drawText(to);c.showPage()
        br.close()
    c.setTitle('Industrializzazione');c.save();return len(P)
if __name__=='__main__':
    for part in (1,2): print(part,make(part,W+f'out/fin/Dispensa_Laboratori_Lez5_Parte{part}_A4.pdf'))
