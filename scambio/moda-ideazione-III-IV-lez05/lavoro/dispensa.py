import sys,json,glob,os,re,subprocess
sys.path.insert(0,'/home/user/w/pr2')
from eng import *
from scenes import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
from PIL import Image,ImageDraw
W='/home/user/w/';D=W+'disp/';os.makedirs(D,exist_ok=True)
PW,PH=landscape(A4)
# tondo fisso per le slide
subprocess.run(['ffmpeg','-v','error','-y','-ss','5','-i',W+'out/prof_A1.mp4','-frames:v','1',D+'t.png'])
tondo=Image.open(D+'t.png').convert('RGB').resize((270,270),Image.LANCZOS);m=Image.new('L',(270,270),0);ImageDraw.Draw(m).ellipse((0,0,269,269),fill=255)
def grab(mp4,t,out):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',mp4,'-frames:v','1',out],check=True);return out
pages=[]  # (png,testo)
# copertina dispensa: solo materia e titolo
body=f'<div class="H" style="position:absolute;left:100px;top:300px;font-size:150px;line-height:1">Il costume greco</div><div style="position:absolute;left:100px;top:150px;font:700 36px Figtree;letter-spacing:.14em;color:#FFE600">{e(MAT.upper())}</div><img src="file://{IMGP}IMG_COPERTINA.png" style="position:absolute;right:60px;top:480px;width:900px;border-radius:20px">'
def shot(html,out,t=9999):
    open(D+'tmp.html','w').write(html)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=br.new_page(viewport={'width':1920,'height':1080});pg.goto('file://'+D+'tmp.html');pg.wait_for_timeout(400);pg.evaluate(f'render({t})');pg.screenshot(path=out);br.close()
shot(doc(body,True),D+'cover.png');pages.append((D+'cover.png',f'{MAT}. Il costume greco',False))
cov_mappe=D+'cover_mappe.png'
shot(doc(body.replace('Il costume greco','Il costume greco').replace('top:150px','top:60px').replace('<div class="H"','<div class="H" ',1)+'<div style="position:absolute;left:100px;top:130px;font:800 70px Figtree;color:#fff;letter-spacing:.2em">MAPPE</div>',True),cov_mappe)
TL=json.load(open(W+'out/tl_P1.json'))+json.load(open(W+'out/tl_P2.json'))
# slide della prof
PG=json.load(open(W+'pr/pagine.json'))
files=sorted(glob.glob(W+'out/png/A*_*_*.png'))
last={}
for f in files:
    m_=re.match(r'.*/A(\d)_(\d+)_(\d)\.png',f);k=(m_.group(1),m_.group(2));last[k]=max(last.get(k,(0,'')),(int(m_.group(3)),f))
AL=json.load(open(W+'pr/allineate.json'))
def slide_text(n,idx):
    # testo delle card della slide: dal nome file non c'è; ricostruzione da lista stati non salvata -> OCR assente, usa elenco card per argomento
    return ''
order={}
def topic_pages(n):
    ks=sorted(k for k in last if int(k[0])==n);out=[]
    for k in ks:out.append(last[k][1])
    return out
CARDS={}
import html as _h
# recupero testi cards dalle pagine png non possibile: rigenero dal piano (slides.py) -> uso AL per argomento in ordine
sys.argv=['x'];
TOPT={}
EDL=json.load(open(W+'pr/edl.json'));SEG=json.load(open(W+'trasc.json'))
for T in EDL:
    a,b=T['segs'];t0=SEG[a]['inizio']-0.25;t1=SEG[b]['fine']+0.25
    TOPT[T['n']]=[x['testo'] for x in AL if t0<=x['t0']<=t1]
def pagesfor(piece):
    n=piece[0]
    if n=='cover':return [(D+'cover.png',f'{MAT}. Il costume greco.',False)]
    if n[0]=='T' and n[1:].isdigit():return [(grab(SC+n+'.mp4',3.0,D+n+'.png'),TIT[int(n[1:])],False)]
    if n[0]=='D' and n[1:].isdigit():
        k=int(n[1:]);ps=topic_pages(k);txt=TOPT[k];per=max(1,len(txt)//max(1,len(ps)));res=[]
        for i,f in enumerate(ps):
            im=Image.open(f).convert('RGB');im.paste(tondo,(1505,155),m);o=D+os.path.basename(f);im.save(o)
            res.append((o,' '.join(txt[i*per:(i+1)*per if i<len(ps)-1 else None]),True))
        return res
    if n[0]=='A' and n[1:].isdigit():k=int(n[1:]);return [(grab(SC+n+'.mp4',dur(f'A{k}_APPROF')+0.7,D+n+'.png'),TEXTS[f'A{k}_APPROF'],False)]
    if n[0]=='M' and n[1:].isdigit():k=int(n[1:]);return [(W+f'sc/mapfin/{k}.png',TEXTS[f'A{k}_MAPPA'],False)]
    if n[0]=='R' and n[1:].isdigit():k=int(n[1:]);return [(grab(SC+n+'.mp4',dur(f'A{k}_RIPASSO')+1.7,D+n+'.png'),TEXTS[f'A{k}_RIPASSO'],False)]
    if n=='GL':return [(grab(SC+'GL.mp4',dur('GLOSSARIO')+2.2,D+'GL.png'),TEXTS['GLOSSARIO'],False)]
    if n=='RF':return [(W+f'sc/mapfin/{x}.png' if x!=5 else IMGP+'IMG_A5_CALZATURE.png',TEXTS['RIPASSO_FINALE'] if i==0 else '',False) for i,x in enumerate([1,2,3,4,5,6])]
    if n=='spieg':return [(grab(SC+'SP.mp4',dur('SPIEGONE')+2.2,D+'SP.png'),TEXTS['SPIEGONE'],False)]
    if n=='VER':return [(grab(SC+'VER.mp4',4,D+'VER.png'),TEXTS['VERIFICA'],False)]
    if n=='C':return [(grab(SC+'C.mp4',dur('COMPITI')+1.6,D+'C.png'),TEXTS['COMPITI'],False)]
    return []
SC=W+'sc/'
def make(parts,outp):
    c=canvas.Canvas(outp,pagesize=(PW,PH));num=0
    c.setTitle('Il costume greco');c.setAuthor('Centro Studi Telesio')
    for tl in parts:
        for name,st,d in tl:
            for png,txt,hasfoot in pagesfor((name,)):
                num+=1;w=PW;h=w*9/16;y=PH-h
                c.drawImage(ImageReader(png),0,y,w,h)
                if txt:
                    t=c.beginText(20,y-14);t.setTextRenderMode(3);t.setFont('Helvetica',6)
                    import textwrap
                    for l in textwrap.wrap(txt,170)[:10]:t.textLine(l)
                    c.drawText(t)
                if not hasfoot and name not in ('cover',):
                    c.setFont('Helvetica-Bold',9);c.setFillColorRGB(.125,.376,.686);c.drawString(20,22,f'{MAT.upper()} · Pagina {num}')
                c.showPage()
    c.save();print(outp,num)
if __name__=='__main__':
    P1=json.load(open(W+'out/tl_P1.json'));P2=json.load(open(W+'out/tl_P2.json'))
    skip=('sigla_in','SIGF','CI','Q1','Q2','Q3','Q4','Q5','Q6')
    f=lambda tl:[x for x in tl if x[0] not in skip]
    make([f(P1),f(P2)],W+'out/Ideazione_Lez5_dispensa_A4.pdf')
    # mappe
    c=canvas.Canvas(W+'out/Ideazione_Lez5_mappe_A4.pdf',pagesize=(PW,PH))
    for png in [cov_mappe]+[W+f'sc/mapfin/{k}.png' for k in (1,2,3,4,6)]:
        c.drawImage(ImageReader(png),0,PH-PW*9/16,PW,PW*9/16)
        if png==cov_mappe:
            t=c.beginText(20,PH-PW*9/16-14);t.setTextRenderMode(3);t.setFont('Helvetica',6);t.textLine(f'MAPPE. {MAT}. Il costume greco.');c.drawText(t)
        c.showPage()
    c.save();print('mappe ok')
