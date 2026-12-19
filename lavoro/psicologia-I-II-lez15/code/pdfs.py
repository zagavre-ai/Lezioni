import sys,os,json
sys.path.insert(0,'.')
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image,ImageDraw
pdfmetrics.registerFont(TTFont('Fig','/root/.fonts/Figtree-Regular.ttf'))
W='/tmp/claude-0/s/068743447086/scratchpad/w/'; B=W+'b/'
PW,PH=landscape(A4)
def page(c,img,text,num=None):
    im=Image.open(img).convert('RGB')
    if num:
        d=ImageDraw.Draw(im)
        from gfx import font,FIGB,BLUE,spaced,spaced_w
        pg=f'Pagina {num}'; f=font(FIGB,22)
        d.rectangle((1500,990,1850,1060),fill=(255,255,255)); spaced(d,(1840-spaced_w(pg,f,4),1000),pg,f,BLUE,4)
    tmp=B+'out/_p.png'; im.save(tmp)
    w=PW; h=w*9/16; y=(PH-h)/2
    c.drawImage(ImageReader(tmp),0,y,w,h)
    t=c.beginText(20,PH-30); t.setTextRenderMode(3); t.setFont('Fig',8)
    import textwrap
    for l in textwrap.wrap(text,150): t.textLine(l)
    c.drawText(t)
    c.showPage()
def dispensa(path):
    disp=json.load(open(B+'disp.json')); disp.sort()
    c=canvas.Canvas(path,pagesize=(PW,PH)); c.setTitle('Psicologia · La ricerca nelle scienze umane: principi e procedure'); c.setAuthor('Centro Studi Telesio')
    for p,f,t in disp: page(c,f,t,num=p)
    c.save(); return len(disp)
def mappe(path):
    import mapdefs,scenes
    c=canvas.Canvas(path,pagesize=(PW,PH)); c.setTitle('Psicologia · MAPPE · La ricerca nelle scienze umane: principi e procedure')
    cov=scenes.cover_png(False,args=False); d=ImageDraw.Draw(cov)
    from gfx import font,BRI,YEL,NAVY
    d.rounded_rectangle((80,640,520,760),18,fill=YEL); d.text((120,655),'MAPPE',font=font(BRI,84),fill=NAVY)
    cov.convert('RGB').save(B+'out/_cov.png'); page(c,B+'out/_cov.png','Psicologia MAPPE '+scenes.C.TITOLO)
    order=['M1','M6','M2','M3','M4','M5','M8','M7']
    ms=mapdefs.build()
    for i,k in enumerate(order):
        m=ms[k][0]; m.page=i+1; m.full().convert('RGB').save(B+f'out/_m{k}.png')
        page(c,B+f'out/_m{k}.png',m.titolo+' '+' '.join(n.text for n in m.nodes.values()))
    c.save(); return len(order)+1
if __name__=='__main__':
    print(dispensa(B+'out/Psicologia_Lez15_dispensa_A4.pdf'),mappe(B+'out/Psicologia_Lez15_mappe_A4.pdf'))
