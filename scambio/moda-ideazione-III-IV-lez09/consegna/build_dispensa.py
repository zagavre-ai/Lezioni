import json,subprocess,os,sys,csv,io
sys.path.insert(0,'/work/build')
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib.utils import ImageReader
V='/work/consegna/Ideazione_Lez09_Parte1_1080p.mp4'; OUT='/work/consegna'; TMP='/work/dsp'; os.makedirs(TMP,exist_ok=True)
MATERIA='Ideazione, progettazione e industrializzazione dei prodotti di moda'; TITOLO='Il costume alto medievale'
tl={n:(t,l) for n,t,l in json.load(open('/work/clips/timeline2.json'))}
import pages as PG
I=json.load(open('/work/build/piece_info.json'))
D={'A1':'D1','A2a':'D2a','A2b':'D2b','A3a':'D3a','A3b':'D3b','A4':'D4','A5a':'D5a','A5b':'D5b','A6':'D6'}
IN={'IN1':'A1','IN2':'A2','IN3':'A3','IN4':'A4','IN5':'A5','IN6':'A6'}
CO={'COMPITI':'CO'}
pages=[]  # (num,kind,key,time)
for k,n in PG.ORDER:
    p0=PG.PAGE[k]
    if k in D:
        sl=json.load(open(f'/work/prof/{k}.json'))['slides']; t0=tl[D[k]][0]
        for i,s in enumerate(sl): pages.append((p0+i,'prof',k,t0+min(s['t1'],sl[-1]['t1'])-0.5))
    else:
        nm=IN.get(k) or CO.get(k) or k; t,l=tl[nm]
        off=2.2 if k in IN else 1.5
        pages.append((p0,'scena',k,t+l-off))
pages.sort()
def frame(t,out):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',V,'-frames:v','1','-q:v','2',out],check=True)
def ocr(img):
    r=subprocess.run(['tesseract',img,'-','-l','ita','--psm','11','tsv'],capture_output=True,text=True).stdout
    rows=list(csv.DictReader(io.StringIO(r),delimiter='\t',quoting=csv.QUOTE_NONE)); out=[]
    for x in rows:
        if x.get('text','').strip() and float(x['conf'])>20: out.append((x['text'],int(x['left']),int(x['top']),int(x['width']),int(x['height'])))
    return out
def cover(extra=None):
    f=f'{TMP}/cov.jpg'; frame(tl['COV'][0]+1.0+4.0,f); im=Image.open(f).convert('RGB')
    d=ImageDraw.Draw(im); d.rectangle((90,455,1100,520),fill=(255,255,255))
    if extra:
        fo=ImageFont.truetype(os.popen("fc-match -f '%{file}' 'Bricolage Grotesque:bold'").read(),64)
        d.text((100,470),extra,font=fo,fill=(32,96,175))
    p=f'{TMP}/cover_{extra or "d"}.jpg'; im.save(p,quality=92)
    words=[(w,100,150,10,10) for w in MATERIA.split()]
    return p,[(MATERIA,100,150,1700,30),(TITOLO,96,205,1100,240)]+([(extra,100,470,400,64)] if extra else [])
def build(items,outpdf,cov):
    W,H=842,595; c=canvas.Canvas(outpdf,pagesize=(W,H)); c.setTitle(f'{TITOLO}'+(' · Mappe' if 'Mappe' in outpdf else ' · Dispensa')); c.setAuthor('Centro Studi Telesio')
    sc=W/1920; oy=(H-1080*sc)/2
    def page(img,words):
        c.drawImage(ImageReader(img),0,oy,W,1080*sc)
        t=c.beginText(); t.setTextRenderMode(3)
        for w,x,y,ww,hh in words:
            fs=max(4,hh*sc*0.9); t.setFont('Helvetica',fs); t.setTextOrigin(x*sc,H-(oy+(y+hh)*sc)); sw=stringWidth(w+' ','Helvetica',fs); t.setHorizScale(max(20,min(300,100*ww*sc/sw)) if ww>40 else 100); t.textOut(w+' ')
        c.drawText(t); c.showPage()
    page(*[cov[0],cov[1]])
    for n,img in items: page(img,ocr(img))
    c.save()
if __name__=='__main__':
    c1=cover(); fr=[]
    for n,kind,k,t in pages:
        f=f'{TMP}/p{n:02d}.jpg'; frame(t,f); fr.append((n,k,f))
    build([(n,f) for n,k,f in fr],f'{OUT}/Dispensa_Il_costume_alto_medievale.pdf',c1)
    mp=[(n,f) for n,k,f in fr if k in('M1','M2','M3','M4','M5','MF')]
    build(mp,f'{OUT}/Mappe_Il_costume_alto_medievale.pdf',cover('MAPPE'))
    json.dump([(n,k,round(t,1)) for n,kind,k,t in pages],open(f'{TMP}/pagine.json','w'))
    print(len(pages),'pagine')
