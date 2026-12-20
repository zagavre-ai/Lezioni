# -*- coding: utf-8 -*-
import sys, os, io, subprocess
sys.path.insert(0,'/home/user/lav/src')
from PIL import Image, ImageDraw
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import lib, core, schermi, mappe, contenuto as c, final
from lib import font, FB, BR, NOTTE, BLU
pdfmetrics.registerFont(TTFont('Fig',lib.FD+'Figtree-Regular.ttf'))
PX=core.PX
def cam_still():
    p=PX+'camstill.png'
    if not os.path.exists(p):
        core.sh(['ffmpeg','-v','error','-y','-ss','300','-i',core.LAV+'mat/video.mp4','-frames:v','1','-vf',"crop=185:139:847:338,scale=412:309:flags=lanczos,unsharp=5:5:0.7",p])
    return Image.open(p).convert('RGBA')
def with_cam(img):
    cs=cam_still(); img=img.convert('RGBA'); img.alpha_composite(cs,(1428,148)); img.alpha_composite(Image.open(core.corner_png()),(1428,148)); return img
def cover_img(mappe_label=False):
    img=lib.base_white(1,None); d=ImageDraw.Draw(img)
    lib.text(d,(80,168),'SCIENZE UMANE  ·  '+('MAPPE' if mappe_label else 'VIDEOLEZIONE'),font(FB,26),BLU,track=5,anchor='lm')
    y=215
    for ln in ['SISTEMI ECONOMICI','E POLITICI']:
        d.text((80,y),ln,font=font(BR,112),fill=NOTTE); y+=124
    d.rectangle((80,y+6,165,y+12),fill=BLU)
    if mappe_label: d.text((80,y+90),'MAPPE',font=font(BR,96),fill=BLU)
    return img
def plain_slide(k,page):
    v=schermi.SC[k]; cs=v['cards']
    img,o=lib.slide(v['title'],cs,-2,page,v['label'],v['kw'])
    return with_cam(img)
def add_page(cv,img,texts):
    b=io.BytesIO(); img.convert('RGB').save(b,'JPEG',quality=92); b.seek(0)
    from reportlab.lib.utils import ImageReader
    Wp,Hp=landscape(A4); h=Wp*1080/1920; y=(Hp-h)/2
    cv.drawImage(ImageReader(b),0,y,width=Wp,height=h)
    t=cv.beginText(10,Hp-20); t.setTextRenderMode(3); t.setFont('Fig',9)
    for s in texts: t.textLine(s)
    cv.drawText(t); cv.showPage()
def main():
    out=core.LAV
    pages=final.PAGES; inv={v:k for k,v in pages.items()}
    # slide plain: lit=-2 -> tutte normali
    cv=canvas.Canvas(out+'Scienze_umane_Lez8_dispensa_A4.pdf',pagesize=landscape(A4)); cv.setTitle('Scienze umane · Sistemi economici e politici')
    cvm=canvas.Canvas(out+'Scienze_umane_Lez8_mappe_A4.pdf',pagesize=landscape(A4)); cvm.setTitle('MAPPE · Scienze umane · Sistemi economici e politici')
    add_page(cv,cover_img(),['Scienze umane','Sistemi economici e politici'])
    add_page(cvm,cover_img(True),['MAPPE','Scienze umane','Sistemi economici e politici'])
    for n in sorted(inv):
        k=inv[n]
        if k=='cover': continue
        if k.startswith('map_'):
            key=k[4:]; m=mappe.prepara(key); nodes=[]; mappe.flat(m['_root'],nodes)
            img=mappe.draw_map(key,m,set(range(len(nodes))),None,{},n)
            tx=[m['dom']]+[x['t'] for x in nodes]
            add_page(cv,img,tx); add_page(cvm,img,tx)
        else:
            v=schermi.SC[k]; add_page(cv,plain_slide(k,n),[v['title']]+[p+' '+t for p,t in v['cards']])
    cv.save(); cvm.save()
    print('ok')
if __name__=='__main__': main()
