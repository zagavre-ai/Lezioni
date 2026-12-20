import sys; sys.path.insert(0,'/tmp/claude-0/w/build')
import glob, subprocess
from common import *
from content import SL
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
sc=json.load(open(B+'/scenes_t.json'))
def pages_white():
    P=[(OUT+'/01_cover.png',1)]; n=1
    for s in sc:
        nm=s['name']
        if nm[:2].isdigit() and 'D' in nm[2:4] and nm.split('_')[1].startswith('D') and nm!='02_intro':
            blk=nm.split('_')[1]
            for si in range(len(SL[blk])):
                n+=1; js=sorted(glob.glob(f'{OUT}/{nm}_{si}_*.png'),key=lambda f:int(f.split('_')[-1][:-4])); P.append((js[-1],n))
        elif '_AP' in nm: n+=1; P.append((f'{OUT}/{nm}_all.png',n))
        elif '_MAP' in nm: n+=1; P.append((f'{OUT}/{nm}_all.png',n))
    return P
def dark_pages():
    out=[]
    for s in sc:
        nm=s['name']
        for suf in ('.png','_s0.png'): pass
    return out
def make_pdf(items, out, cover_extra=None):
    A=landscape(A4); W,H=A; c=canvas.Canvas(out,pagesize=A)
    for png in items:
        im=Image.open(png).convert('RGB'); w=W; h=W*im.height/im.width
        # OCR: testo invisibile
        r=subprocess.run(['tesseract',png,'stdout','-l','ita','--psm','11','tsv'],capture_output=True,text=True)
        c.drawImage(png,0,(H-h)/2,w,h)
        sx=W/im.width
        t=c.beginText(); t.setTextRenderMode(3)
        for ln in r.stdout.splitlines()[1:]:
            p=ln.split('\t')
            if len(p)>=12 and p[11].strip() and float(p[10])>30:
                x,y,ww,hh=map(int,p[6:10]); t.setFont('Helvetica',max(4,hh*sx*0.8)); t.setTextOrigin(x*sx,(H-h)/2+h-(y+hh)*sx); t.textOut(p[11]+' ')
        c.drawText(t); c.showPage()
    c.save()
if __name__=='__main__':
    P=pages_white()
    # pagine scure significative per la dispensa: titoli argomento, pillole, glossario, ripasso (ultimo stato)
    items=[]
    for png,n in P: items.append(png)
    make_pdf(items,B+'/Scienze_umane_Lez1_dispensa_A4.pdf')
    # mappe
    cov=Image.open(OUT+'/01_cover.png').convert('RGB')
    from PIL import ImageDraw, ImageFont
    d=ImageDraw.Draw(cov); f=ImageFont.truetype(FONTS+'/Figtree-ExtraBold.ttf',60); d.text((80,1010-120),'MAPPE',font=f,fill=(32,96,175)); cov.save(B+'/cover_mappe.png')
    mp=[OUT+f'/{n}_all.png' for n in ('09_MAP1','14_MAP2','19_MAP3','24_MAP4')]
    make_pdf([B+'/cover_mappe.png']+mp,B+'/Scienze_umane_Lez1_MAPPE_A4.pdf')
    print('pdf ok')
