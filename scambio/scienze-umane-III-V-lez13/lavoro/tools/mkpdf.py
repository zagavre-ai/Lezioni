import sys,json
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('FG','/home/user/Lezioni/kit/caratteri/Figtree-Medium.ttf'))
def make(pages,out,title):
    W,H=841.89,595.28
    c=canvas.Canvas(out,pagesize=(W,H));c.setTitle(title)
    for img,txt in pages:
        h=W*1080/1920; c.drawImage(ImageReader(img),0,(H-h)/2,W,h)
        t=c.beginText(20,H-30);t.setTextRenderMode(3);t.setFont('FG',8)
        for l in txt.split('\n'): t.textLine(l)
        c.drawText(t);c.showPage()
    c.save()
