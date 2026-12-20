# -*- coding: utf-8 -*-
from common import *
import pages,lez,slides,asr,build_all as BA,vox
from PIL import Image,ImageDraw
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
def cam_frame(clip,t):
    o=W+'/pg/camf_%s_%d.png'%(clip,int(t*10))
    if not os.path.exists(o): ff(['-ss','%.2f'%t,'-i',OUT+'/prof/%s_cam.mkv'%clip,'-frames:v','1',o])
    return o
def paste_cam(base,clip,t,out):
    im=Image.open(base).convert('RGB'); c=Image.open(cam_frame(clip,t)).convert('RGB').resize((412,309))
    m=Image.open(B+'/mask.png'); im.paste(c,(1428,148),m); im.save(out)
def on_blue(png,out,t=10):
    bg=W+'/pg/bgframe.png'
    if not os.path.exists(bg): ff(['-ss','%d'%t,'-i',B+'/bg_blu.mp4','-frames:v','1',bg])
    b=Image.open(bg).convert('RGBA'); o=Image.open(png).convert('RGBA'); b.alpha_composite(o); b.convert('RGB').save(out)
def pdf(pages_,out,notext=False):
    c=canvas.Canvas(out,pagesize=landscape(A4)); Wp,Hp=landscape(A4)
    for img,txt in pages_:
        h=Wp*1080/1920; y=(Hp-h)/2
        c.drawImage(img,0,y,Wp,h)
        t=c.beginText(20,Hp-30); t.setTextRenderMode(3); t.setFont('Helvetica',9)
        for l in txt: t.textLine(l)
        c.drawText(t); c.showPage()
    c.save()
