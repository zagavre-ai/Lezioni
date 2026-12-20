import sys;sys.path.insert(0,'/tmp/claude-0/w/build')
from lez4 import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
import subprocess,io
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Fig','/home/user/Lezioni/kit/caratteri/Figtree-Medium.ttf'))
pdfmetrics.registerFont(TTFont('FigB','/home/user/Lezioni/kit/caratteri/Figtree-Bold.ttf'))
PW,PH=landscape(A4)
bg=Image.open(IMG+'/bgstill.png').convert('RGB') if os.path.exists(IMG+'/bgstill.png') else None
if bg is None:
    subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',BG,'-frames:v','1',IMG+'/bgstill.png']);bg=Image.open(IMG+'/bgstill.png').convert('RGB')
def blue(layers):
    im=bg.convert('RGBA')
    for p in layers:im.alpha_composite(Image.open(p).convert('RGBA'))
    return im.convert('RGB')
def camfoto(nome,t=8.0):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'{B}/pz/{nome}_cam.mp4','-frames:v','1',IMG+'/cam_'+nome+'.png'])
    return Image.open(IMG+'/cam_'+nome+'.png').convert('RGB')
def pagina_slide(key,nome,t):
    im=Image.open(page(key)).convert('RGB');im.paste(camfoto(nome,t),(1428,148));return im
def testo_di(items):return items
pages=[]  # (PIL image, [righe di testo invisibile])
def add(im,txts):pages.append((im,txts))
# copertina
cov=blue([IMG+'/cop_a.png'])
add(cov,['PSICOLOGIA',TITOLO])
keys={1:[('S2a','T1a',20),('S2b','T1a',150),('S3a','T1a',230),('S3b','T1a',262)],2:[('S4a','T2b',10),('S4b','T2b',30)],3:[('S5a','T3a',20),('S5b','T3a',60),('S6a','T3b',60),('S6b','T3b',90)],4:[('S7a','T4a',20),('S7b','T4a',100)]}
for n in range(1,5):
    add(blue([IMG+f'/tit{n}.png']),[f'Argomento {n}',ARG[n-1]])
    for k,nome,t in keys[n]:
        add(pagina_slide(k,nome,t),[S[k]['t']]+[re.sub(r'\*\*','',c['t']) for c in S[k]['cards']])
    ap=Image.open(IMG+f'/apbase{n}.png').convert('RGBA')
    k=0
    while os.path.exists(IMG+f'/ap{n}_{k}.png'):ap.alpha_composite(Image.open(IMG+f'/ap{n}_{k}.png'));k+=1
    add(ap.convert('RGB'),['Approfondimento'])
    base=IMG+f'/P{n}_b.png';lits=[IMG+f'/P{n}_l{i}.png' for i in range(len(PILL[n]))]
    add(blue([base]+lits),['Ripasso',ARG[n-1]]+[re.sub(r'\*\*','',x) for x in PILL[n]])
for pg,(a,b) in enumerate([(0,4),(4,7),(7,10)]):
    add(blue([IMG+f'/gl_b{pg}.png']+[IMG+f'/gl_{pg}_{i}.png' for i in range(b-a)]),['Glossario']+[f'{t}: {x}' for t,x in GLOSS[a:b]])
for n in range(1,5):
    add(blue([IMG+f'/rf{n}_b.png']+[IMG+f'/rf{n}_{i}.png' for i in range(3)]),['Ripasso finale',ARG[n-1]]+RFI[n])
add(Image.open(IMG+'/m_base.png').convert('RGBA').convert('RGB'),[MAPTITLE])
def pdf(path,pgs,footer=True):
    c=canvas.Canvas(path,pagesize=(PW,PH));c.setTitle('Psicologia · '+TITOLO);c.setAuthor('Centro Studi Telesio')
    for pi,(im,tx) in enumerate(pgs,1):
        buf=io.BytesIO();im.convert('RGB').save(buf,'JPEG',quality=92);buf.seek(0)
        w=PW;h=PW*9/16;c.drawImage(ImageReader(buf),0,(PH-h)/2+ (0),w,h)
        t=c.beginText(20,PH-30);t.setTextRenderMode(3);t.setFont('Fig',10)
        for l in tx:t.textLine(l)
        c.drawText(t);c.setFont('FigB',9);c.setFillColorRGB(0.125,0.376,0.686);c.drawString(20,14,'PSICOLOGIA');c.drawRightString(PW-20,14,'Pagina %d'%pi);c.setFillColorRGB(0,0,0);c.showPage()
    c.save()
pdf('/tmp/claude-0/w/cons/Psicologia_Lez18_dispensa.pdf',pages)
print(len(pages),'pagine')

# PDF mappe
mc=cov.convert('RGBA');dm=ImageDraw.Draw(mc);dm.text((160,170),'MAPPE',font=F('titolo',96),fill=GIALLO)
mp=Image.open(IMG+'/m_base.png').convert('RGBA')
for b in BOX:mp.alpha_composite(mappa_png(box=b[0]))
for a in ('A1','A2'):mp.alpha_composite(mappa_png(arrow=a))
pdf('/tmp/claude-0/w/cons/Psicologia_Lez18_mappe.pdf',[(mc.convert('RGB'),['MAPPE','Psicologia',TITOLO]),(mp.convert('RGB'),[MAPTITLE,'Psicologia ambientale','Nata già nell’800. Intima connessione tra uomo e natura','Può essere applicata a diversi ambiti:','Promozione della salute','Organizzazione urbanistica','Spazi di lavoro/scolastici'])])
