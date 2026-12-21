import sys;sys.path.insert(0,'.')
from prof import *
import lib2
from PIL import ImageDraw
from lib import F,YEL
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Fig',KIT+'caratteri/Figtree-Medium.ttf'))
PW,PH=841.89,595.28
def bluecover(prof=False,mappe=False):
    bg=Image.open(B+'bgt.png').convert('RGB').resize((1920,1080)); ov=lib2.cover(TITLE,ARGS,prof=prof) if not mappe else lib2.cover(TITLE,[],prof=False)
    bg.paste(ov,(0,0),ov)
    if mappe:
        d=ImageDraw.Draw(bg); d.text((120,120),'MAPPE',font=F('BricolageGrotesque-ExtraBold',64),fill=YEL)
    return bg
TITLE="L'industria culturale e la comunicazione di massa"; ARGS=["L'industria culturale e le sue origini","Dalla stampa popolare al cinema e alla musica","Il Novecento: la cultura di massa e le teorie","L'era digitale e i nuovi media"]
def cam_still(t):
    p=B+'png/cam_%d.png'%int(t)
    if not os.path.exists(p):
        sh(['ffmpeg','-v','error','-y','-ss',str(t),'-i',SRC,'-frames:v','1','-vf','crop=184:138:853:340,scale=412:309:flags=lanczos,unsharp=5:5:0.8',p])
    return Image.open(p).convert('RGB')
def page(c,img,text):
    c.drawImage(ImageReader(img),0,0,PW,PH)
    t=c.beginText(20,PH-30); t.setTextRenderMode(3); t.setFont('Fig',10)
    for ln in text.split('\n'): t.textLine(ln)
    c.drawText(t); c.showPage()
def dispensa(path):
    c=canvas.Canvas(path,pagesize=(PW,PH)); c.setTitle('SCIENZE UMANE · '+TITLE)
    page(c,bluecover(),"SCIENZE UMANE\n"+TITLE+"\n"+"\n".join(ARGS))
    first={}
    for t,sid,card in CARDS:
        first.setdefault(sid,t)
    for sid in slides.ORD:
        t,cs,kw=slides.get(sid); im=lib.slide_img(t,cs,None,PAGE[sid],kw)
        bg=Image.new('RGB',im.size,(255,255,255)); bg.paste(im,(0,0),im)
        cam=cam_still(first[sid]+20 if first[sid]>1 else 30); m=Image.open(B+'mask.png'); bg.paste(cam,(1428,148),m)
        page(c,bg,t+'\n'+'\n'.join(cs)+'\nParole chiave: '+', '.join(kw))
    c.save()
def mappe(path):
    c=canvas.Canvas(path,pagesize=(PW,PH)); c.setTitle('MAPPE · SCIENZE UMANE')
    page(c,bluecover(mappe=True),"MAPPE\nSCIENZE UMANE\n"+TITLE)
    for M,ALL,tx in ((lib2.Mappa1(),None,"Che cos'è l'industria culturale?"),(lib2.Mappa2(),None,"Come si sviluppano la società e la cultura di massa?")):
        ALL={k for k in M['boxes']}|{'e:%s>%s'%(a,b) for a,b,_ in M['edges']}
        page(c,lib2.mapimg(M,ALL,None).convert('RGB'),tx+'\n'+'\n'.join(v[5] for v in M['boxes'].values()))
    c.save()
if __name__=='__main__':
    os.makedirs(B+'out',exist_ok=True)
    dispensa(B+'out/Dispensa_Scienze_umane_L14.pdf'); mappe(B+'out/Mappe_Scienze_umane_L14.pdf'); print('ok')
