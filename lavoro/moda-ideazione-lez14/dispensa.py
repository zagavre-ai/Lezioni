import sys,os,json,subprocess,io,re
sys.path.insert(0,'/tmp/w/prod')
from lib import *
from lib import _page
import build_all as B, contenuto_prof as CP, prof_build as PB, voci_testi as VT
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
F=P+'disp/';os.makedirs(F,exist_ok=True)
N=json.load(open(P+'asm/frames.json'))
def frame(i,t,out):
    if not os.path.exists(out): sh(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',SEG+i+'.mkv','-frames:v','1','-q:v','2',out])
    return out
pages=[] # (img, text)
def strip(h):return re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',h)).strip()
for i in B.ORDER:
    if i in('S0','FP','CI'):continue
    dur=N[i]/30
    if i in B.PROF:
        data,a,b,ca,cb,D=PB.prof_data(B.PROF[i],B.PAGE[i])
        for k,s in enumerate(data['slides']):
            t=min(s['t1']-0.3,dur-0.2);pages.append((frame(i,t,F+f'{i}_{k}.jpg'),s['title']+'. '+' '.join(strip(c['html']) for c in s['cards']),i,False))
    else:
        t={'T':2.0,'Q':2.5,'V':5.0}.get(i[0] if i[0] in 'TQ' or i=='VE' else 'x',max(1.0,dur-3.2))
        if i=='VE':t=5.0
        if i=='AR':t=dur-1.6
        txt=VT.V.get({'C0':'BENVENUTO','AR':'ARGOMENTI','GL':'GLOSSARIO','RF':'RIPASSO_FINALE','MF':'MAPPA_FINALE','CO':'COMPITI'}.get(i,''),'') or ''
        if i[0]=='A':txt=VT.V.get(f'T{i[1]}_APPROF','')
        if i[0]=='M':txt=VT.V.get(f'M{i[1]}_MAPPA','')
        if i[0]=='R':txt=VT.V.get(f'T{i[1]}_PILLOLA','')
        if i=='SAP':txt=VT.V['T5_SAPEVI']
        pages.append((frame(i,t,F+f'{i}.jpg'),txt,i,i in('M1','M2','M3','M4','MF')))
def cover(nome,mappe):
    out=F+nome
    pg=_page();pg.goto('file://'+P+'scena.html');pg.wait_for_timeout(300)
    pg.evaluate('d=>setup(d)',dict(type='cover',title='Il ’500 italiano',items=[],hl=False,fig='file://'+P+'img/IMG_COPERTINA.png',page=0))
    pg.evaluate('render(5)')
    pg.evaluate("m=>{document.querySelectorAll('div').forEach(e=>{if(e.children.length==0&&e.textContent.startsWith('Tecnico Sistema Moda'))e.textContent=m});document.querySelectorAll('div').forEach(e=>{if(e.textContent.includes('Pagina')&&e.children.length==0)e.textContent=''})}",'MAPPE' if mappe else '')
    pg.screenshot(path=out,type='jpeg',quality=92);pg.close();return out
MAT='Ideazione, progettazione e industrializzazione dei prodotti di moda'
def pdf(path,pgs,cov):
    W,H=landscape(A4);c=canvas.Canvas(path,pagesize=(W,H));c.setTitle('Il ’500 italiano')
    def put(img,txt,n):
        iw=W;ih=W*9/16
        c.drawImage(img,0,H-ih,iw,ih)
        if txt:
            t=c.beginText(20,H-30);t.setTextRenderMode(3);t.setFont('Helvetica',8)
            for ln in re.findall(r'.{1,150}(?:\s|$)',txt):t.textLine(ln.strip())
            c.drawText(t)
        c.showPage()
    put(cov,'Il ’500 italiano. '+MAT+(' MAPPE' if 'mappe' in path.lower() else ''),0)
    n=1
    for img,txt,i,m in pgs:put(img,txt,n);n+=1
    c.save()
if __name__=='__main__':
    pdf(P+'out/Dispensa_A4_Parte1.pdf',pages,cover('cover.jpg',False))
    pdf(P+'out/Mappe_A4_Parte1.pdf',[p for p in pages if p[3]],cover('cover_mappe.jpg',True))
    print(len(pages),'pagine;',sum(1 for p in pages if p[3]),'mappe')
