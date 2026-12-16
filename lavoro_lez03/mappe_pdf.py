import json
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('F','/root/.fonts/Figtree-Regular.ttf')); pdfmetrics.registerFont(TTFont('FB','/root/.fonts/Figtree-ExtraBold.ttf'))
B='/tmp/claude-0/s/951941295389/scratchpad/w/b/out/pages/'
W,H=landscape(A4); c=canvas.Canvas('out/Mappe_Economia_Lez3.pdf',pagesize=(W,H)); c.setTitle('MAPPE · Economia e marketing delle aziende della moda · Marketing')
y0=(H-W*9/16)/2
def put(n,i,extra=None):
    j=json.load(open(f'{B}{n}.json'))[i]
    c.drawImage(j['png'],0,y0,W,W*9/16)
    t=c.beginText(20,H-20); t.setTextRenderMode(3); t.setFont('F',8)
    for l in j['text'].split('\n')[:80]: t.textLine(l[:160])
    c.drawText(t)
    if extra: extra()
    c.showPage()
def mappe():
    by=H-y0-W*9/16*0.045
    c.setFillColorRGB(1,.9,0); c.roundRect(W*0.045,by,W*0.2,W*0.05,6,fill=1,stroke=0)
    c.setFillColorRGB(.043,.082,.188)
    t=c.beginText(W*0.045+14,by+14); t._code.append('0 Tr'); t.setFillColorRGB(.043,.082,.188); t.setFont('FB',30); t.textOut('MAPPE'); c.drawText(t)
put('cover',0,mappe)
for n in [f'M{i}' for i in range(1,11)]+['MF']: put(n,0)
c.save()
