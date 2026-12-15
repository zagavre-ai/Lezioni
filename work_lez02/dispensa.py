import json,os,sys,glob
from playwright.sync_api import sync_playwright
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
W='/home/user/w/';O=W+'out/';H=W+'prod/html/'
def main(part):
    pcs=json.load(open(W+f'prod/pcs{part}.json'));pages=[]
    for p in pcs:
        n=p['name']
        if p.get('clip'):continue
        if n.startswith('D') and n[1:].isdigit():
            a=int(n[1:]);for_=sorted(glob.glob(O+f'D{a}_[0-9]*.spec.json'),key=lambda f:int(f.split('_')[-1].split('.')[0]))
            for f in for_:pages.append((n,f))
        else:pages.append((n,O+n+'.spec.json'))
    os.makedirs(O+f'pg{part}',exist_ok=True)
    pdf=canvas.Canvas(O+f'Slide_Laboratori_Lez2_Parte{part}_A4.pdf',pagesize=landscape(A4));PW,PH=landscape(A4)
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=br.new_page(viewport={'width':1920,'height':1080})
        for i,(n,f) in enumerate(pages):
            sp=json.load(open(f));P=sp['P'];T=sp['T']
            t=T-0.05
            if n.startswith('COV'):t=P.get('t_prof',T)-0.05 if P.get('t_prof',9999)<T else T-0.05
            pg=br.new_page(viewport={'width':1920,'height':1080})
            pg.add_init_script('window.P='+json.dumps(P,ensure_ascii=False))
            pg.goto('file://'+H+sp['html']);pg.wait_for_timeout(300)
            pg.evaluate('Promise.all([document.fonts.load("40px Fig"),document.fonts.load("30px FigB"),document.fonts.load("40px Bri"),document.fonts.load("22px FigS")]).then(()=>{if(window.layout)window.layout();return 1})')
            pg.evaluate(f'render({t})');png=O+f'pg{part}/{i:03d}.png';pg.screenshot(path=png)
            txt=pg.evaluate('document.body.innerText');pg.close()
            h=PW*1080/1920;y=(PH-h)/2
            pdf.drawImage(ImageReader(png),0,y,PW,h)
            to=pdf.beginText(10,PH-12);to.setTextRenderMode(3);to.setFont('Helvetica',6)
            for ln in txt.split('\n'):
                try:to.textLine(ln.encode('latin-1','replace').decode('latin-1'))
                except Exception:pass
            pdf.drawText(to);pdf.showPage()
        br.close()
    pdf.save();print(part,len(pages),'pagine')
main(int(sys.argv[1]))
