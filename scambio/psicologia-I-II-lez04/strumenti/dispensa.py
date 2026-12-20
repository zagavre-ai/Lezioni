# dispensa A4 orizzontale identica al video (slide intere, nessuna card spenta) + strato di testo invisibile; PDF mappe a parte
import os,sys,subprocess,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'..')
from common import *
import lez,mappe,scena as S,slide_html as H,scene_defs as SD
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
O=sys.argv[1];os.makedirs(O,exist_ok=True);D=W+'/dsp';os.makedirs(D,exist_ok=True)
PW,PH=landscape(A4)
def page(c,png,texts,foot):
    iw=PW;ih=PW*9/16;y=(PH-ih)/2
    c.drawImage(png,0,y,iw,ih)
    t=c.beginText(20,PH-20);t.setTextRenderMode(3);t.setFont('Helvetica',8)
    for s in texts:t.textLine(s)
    c.drawText(t);c.showPage()
def cover(extra=None):
    els=[S.text(80,360,1300,'PSICOLOGIA' if not extra else 'PSICOLOGIA · MAPPE',0,fs=30,c='#2060AF',st='letter-spacing:.2em;font-weight:800'),
         S.text(80,420,1700,'LA MEMORIA',0,fs=170,st="font-family:'BG';font-weight:800;line-height:1;color:#0B1530"),S.text(80,640,90,'',0,st='height:8px;background:#2060AF;border-radius:4px')]
    if extra:els.append(S.text(80,300,600,'MAPPE',0,fs=64,st="font-family:'BG';font-weight:800;color:#2060AF"))
    return dict(dur=2,els=els,page='')
with H.R() as r:
    pn=D+'/cover_%s.png'%('m' if 0 else 'd')
    S.render_frames(r,cover(),D+'/cv',fps=1);Image.open(D+'/cv/00002.jpg').convert('RGB').save(D+'/cover.png',format='PNG')
    S.render_frames(r,cover(True),D+'/cv',fps=1);Image.open(D+'/cv/00002.jpg').convert('RGB').save(D+'/cover_mappe.png',format='PNG')
# fotogramma della webcam per ogni slide (stesso filtro del video)
first={}
for k,ev in lez.EV.items():
    for t,sid,lit in ev:first.setdefault(sid,t+3.0)
c=canvas.Canvas(O+'/Psicologia_Lez4_dispensa_A4.pdf',pagesize=landscape(A4));c.setTitle('Psicologia · La memoria')
page(c,D+'/cover.png',['PSICOLOGIA','LA MEMORIA'],'')
for n,sid in enumerate(lez.S):
    t,cards,kw=lez.S[sid]
    cam=D+'/cam_%s.png'%sid
    sh(['ffmpeg','-v','error','-y','-ss','%.3f'%first[sid],'-i',M+'/lezione.mp4','-frames:v','1','-vf','crop=184:138:874:343,scale=412:309:flags=lanczos,hqdn3d=1.5:1.5:3:3,cas=0.35',cam])
    out=D+'/s_%s.png'%sid
    arg={'1':0,'2':1,'3':2,'4':3,'5':None}[sid[1]]
    kick=('%02d · %s'%(arg+1,lez.ARG[arg][0]) if arg is not None else 'Conclusioni')[:60]
    with H.R() as r:r.png(H.slide_html(t,cards,kw,None,n+2,kick,cam_img=cam),out)
    page(c,out,[t]+[a+b for a,b in cards]+['Parole chiave: '+', '.join(kw),'PSICOLOGIA Pagina %d'%(n+2)],'')
c.save()
# PDF mappe
c=canvas.Canvas(O+'/Psicologia_Lez4_mappe.pdf',pagesize=landscape(A4));c.setTitle('Psicologia · La memoria · Mappe')
page(c,D+'/cover_mappe.png',['MAPPE','PSICOLOGIA','LA MEMORIA'],'')
for n in (1,2,3):
    pth=W+'/mapfull%d.png'%n;M_=mappe.MAPS[n]
    page(c,pth,[M_['titolo']]+[re.sub('<[^>]+>',' ',x['html']) for x in M_['nodes']]+[l for a,b,l in M_['edges'] if l],'')
c.save();print('ok')
