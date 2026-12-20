import sys; sys.path.insert(0,'/tmp/claude-0/w/build')
import json,os
from common import *
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
def make_pdf(items,out):
    A=landscape(A4); W,H=A; c=canvas.Canvas(out,pagesize=A)
    for png in items:
        im=Image.open(png).convert('RGB'); h=W*im.height/im.width; sx=W/im.width
        c.drawImage(png,0,(H-h)/2,W,h)
        bf=png+'.boxes.json'
        if os.path.exists(bf):
            t=c.beginText(); t.setTextRenderMode(3)
            for txt,x,y,ww,hh in json.load(open(bf)):
                t.setFont('Helvetica',max(4,hh*sx*0.7)); t.setTextOrigin(x*sx,(H-h)/2+h-(y+hh*0.85)*sx); t.textOut(txt+' ')
            c.drawText(t)
        c.showPage()
    c.save()
if __name__=='__main__':
    PG=json.load(open(B+'/pages.json')); seen={}
    for p,n in PG: seen[n]=p
    pages=[seen[n] for n in sorted(seen)]
    make_pdf(pages,B+'/Scienze_umane_Lez10_dispensa_A4.pdf')
    cov=Image.open(OUT+'/01_cover.png').convert('RGB'); d=ImageDraw.Draw(cov)
    f=ImageFont.truetype(FONTS+'/Figtree-ExtraBold.ttf',60); d.text((80,890),'MAPPE',font=f,fill=(32,96,175)); cov.save(B+'/cover_mappe.png')
    import shutil; shutil.copy(OUT+'/01_cover.png.boxes.json',B+'/cover_mappe.png.boxes.json')
    b=json.load(open(B+'/cover_mappe.png.boxes.json')); b.append(['MAPPE',80,890,200,60]); json.dump(b,open(B+'/cover_mappe.png.boxes.json','w'),ensure_ascii=False)
    mp=[OUT+f'/{n}_all.png' for n in ('07_MAP1','14_MAP2','19_MAP3','24_MAP4','29_MAP5','33_MAPF')]
    make_pdf([B+'/cover_mappe.png']+mp,B+'/Scienze_umane_Lez10_MAPPE_A4.pdf')
    print('pdf ok',len(pages),'pagine dispensa')
