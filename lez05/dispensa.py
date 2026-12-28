import sys,os,json,re,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
import plan,pieces
from lib import R
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
from PIL import Image
MAT='Scienza e cultura dell’alimentazione'; TIT='Origine animale'
PD=OUT+'dispensa/'; os.makedirs(PD,exist_ok=True)
def nm(k): return 'P_'+k if re.match(r'D\d',k) else k
def page_times(part):
    """[(nome pezzo, tempo nel video)] una per pagina"""
    L=plan.parte1() if part==1 else plan.parte2()
    tl={k:(st,du) for k,st,du in json.load(open(OUT+'Part%d_timeline_raw.json'%part))}
    res=[]
    for k,n in L:
        p=nm(k)
        if n==0 or k in ('SIGLA','SIGLAF','COMPINTRO'): continue
        st,du=tl[p]
        lst=open(OUT+'pezzi/%s.lst'%p).read()
        names=re.findall(r"file '([^']+)'\nduration ([\d.]+)",lst)
        grp=[]; t=0
        for f,d in names:
            b=os.path.basename(f); m=re.match(r'.*?_s?(\d+)_\d+_(?:a\d|f|\d+)\.png$',b)
            g=None
            if p.startswith('P_D'): m2=re.match(r'P_D\w+?_(\d+)_\d+_\d+\.png',b); g=int(m2.group(1)) if m2 else None
            elif re.match(r'(SPIEGONE|GLOSS|RIP|COMPITI)_s(\d+)_',b): g=int(re.match(r'(?:SPIEGONE|GLOSS|RIP|COMPITI)_s(\d+)_',b).group(1))
            t+=float(d)
            if g is not None:
                if grp and grp[-1][0]==g: grp[-1][1]=t
                else: grp.append([g,t])
        if grp:
            for g,e in grp: res.append((p,st+e-0.12))
        elif p.startswith(('Q','VERIF','T')) and re.match(r'(Q\d|VERIF|T\d)$',p): res.append((p,st+3.0))
        elif p.startswith('MF_'): res.append((p,st+2.0))
        else: res.append((p,st+du-0.45))
    return res
def frames(part,video):
    out=[]
    for i,(p,t) in enumerate(page_times(part)):
        f=PD+'P%d_%03d_%s.jpg'%(part,i,p)
        if not os.path.exists(f): sh(['ffmpeg','-y','-v','error','-ss','%.3f'%t,'-i',video,'-frames:v','1','-q:v','2',f])
        out.append(f)
    return out
def ocr(img):
    r=sh(['tesseract',img,'-','-l','ita','--psm','11','tsv'],False).stdout.splitlines()
    W=[]
    for l in r[1:]:
        c=l.split('\t')
        if len(c)>=12 and c[11].strip() and float(c[10])>30: W.append((int(c[6]),int(c[7]),int(c[8]),int(c[9]),c[11]))
    return W
def addpage(c,img,iw=1920,ih=1080):
    pw,ph=landscape(A4); sc=pw/iw; h=ih*sc
    y0=(ph-h)/2
    c.setFillColorRGB(1,1,1); c.rect(0,0,pw,ph,stroke=0,fill=1)
    c.drawImage(ImageReader(img),0,y0,pw,h)
    t=c.beginText(); t.setTextRenderMode(3)
    for x,y,w,hh,s in ocr(img):
        t.setFont('Helvetica',max(hh*sc*0.8,4)); t.setTextOrigin(x*sc,ph-(y0+(y+hh)*sc)+ (0)); 
        t.textOut(s+' ')
    c.drawText(t); c.showPage()
def cover(path,mappe=False):
    img=IM=os.path.join(PD,'cover_%s.jpg'%('mappe' if mappe else 'dispensa'))
    st={'kind':'cover','dark':True,'title':TIT,'sub':MAT,'rows':[],'img':'file://'+SC+'img/IMG_COPERTINA.png','page':0,'nofoot':True}
    f=OUT+'png/COVERD_%s.png'%('m' if mappe else 'd')
    with R() as r:
        r.load(); r.setup(st); r.shot(f,0,1.0,alpha=True)
        if mappe:
            r.pg.evaluate("()=>{const d=document.createElement('div');d.style.cssText='position:absolute;left:40px;top:300px;font:800 64px Bricolage Grotesque;color:#FFE600;letter-spacing:6px';d.textContent='MAPPE';document.querySelector('.ctr').appendChild(d);d.style.position='relative';d.style.top='20px';d.style.left='0px'}")
            r.shot(f,0,1.0,alpha=True)
    sh(['ffmpeg','-y','-v','error','-ss','3','-i',pieces.BG,'-i',f,'-filter_complex','[0][1]overlay','-frames:v','1','-q:v','2',img]); return img
def build(pdf,imgs):
    c=canvas.Canvas(pdf,pagesize=landscape(A4)); c.setTitle(TIT+' · '+MAT); c.setAuthor('Centro Studi Telesio')
    for i in imgs: addpage(c,i)
    c.save()
if __name__=='__main__':
    what=sys.argv[1]
    if what=='dispensa':
        imgs=[cover(None)]
        for part in (1,2):
            v=OUT+'Scienza_alimentazione_Lez5_Parte%d_1080p.mp4'%part
            if os.path.exists(v): imgs+=frames(part,v)
        build(OUT+'Dispensa_Scienza_e_cultura_dell_alimentazione_Origine_animale.pdf',imgs); print(len(imgs),'pagine')
    else:
        imgs=[cover(None,True)]+[OUT+'png/M%d_all.png'%n for n in (1,2,3,4,5)]
        # mappe su fondo bianco
        pages=[]
        for n in (1,2,3,4,5):
            f=OUT+'png/M%d_all.png'%n
            if os.path.exists(f): pages.append(f)
        build(OUT+'Mappe_Scienza_e_cultura_dell_alimentazione_Origine_animale.pdf',[imgs[0]]+pages); print(len(pages)+1,'pagine')
