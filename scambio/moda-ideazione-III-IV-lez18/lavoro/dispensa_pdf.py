import json,sys
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
from PIL import Image
W='/tmp/claude-0/s/859877325679/scratchpad/w/'
D=json.load(open(W+'disp.json'));PW,PH=landscape(A4)
def build(pages,out,title):
    c=canvas.Canvas(out,pagesize=landscape(A4));c.setTitle(title);c.setAuthor('Centro Studi Telesio')
    for nm,f,tx in pages:
        im=Image.open(f).convert('RGB');jp=f[:-4]+'.jpg';im.save(jp,quality=93)
        h=PW*1080/1920;y=(PH-h)/2
        c.setFillColorRGB(1,1,1);c.rect(0,0,PW,PH,fill=1,stroke=0)
        c.drawImage(jp,0,y,PW,h)
        t=c.beginText(20,PH-40);t.setTextRenderMode(3);t.setFont('Helvetica',10)
        for ln in tx.split('\n'):
            ln=ln.strip()
            if ln: t.textLine(ln.encode('latin-1','replace').decode('latin-1'))
        c.drawText(t);c.showPage()
    c.save()
P=[p for p in D['pages'] if p[0] not in('COVERM',)]
build(P,W+'Dispensa.pdf','Il costume del Settecento · Dispensa')
M=[p for p in D['pages'] if p[0]=='COVERM']+D['maps']
build(M,W+'Mappe.pdf','Il costume del Settecento · Mappe')
print(len(P),len(M))
