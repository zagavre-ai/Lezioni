import sys, json, subprocess, os
sys.path.insert(0,'/home/work/lib')
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from PIL import Image
from monta import frasi, TXT
from cifre import cifre
W,H=842,595
P=json.load(open('/home/work/slide/piano_tutti.json'))
os.makedirs('/home/work/fin/pg',exist_ok=True)
def frame(mp4,t,out):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',mp4,'-frames:v','1','-q:v','2',out],check=True); return out
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
pages=[]  # (img, testo)
cop=frame('/home/work/sc/cop.mp4',16.5,'/home/work/fin/pg/cop.jpg'); pages.append((cop,'Scienza e cultura dell\'alimentazione. I cereali.'))
for n in range(0,10):
    for s in P[str(n)]['slide']:
        pages.append((s['fin'],' '.join(s['testi'])))
    if n>=1:
        f=f'/home/work/sc/pil{n}.mp4'; fr=frame(f,dur(f)-3.2,f'/home/work/fin/pg/pil{n}.jpg')
        fs=frasi(TXT[f'PIL{n}']); pages.append((fr,' '.join(cifre(x) for x in fs)))
for k,nome in (('gloss','GLOSS'),('rfin','RFIN')):
    f=f'/home/work/sc/{k}.mp4'; pages.append((frame(f,dur(f)-3.2,f'/home/work/fin/pg/{k}.jpg'),' '.join(cifre(x) for x in frasi(TXT[nome]))))
c=canvas.Canvas('/home/work/fin/Dispensa_A4_I_cereali.pdf',pagesize=(W,H)); c.setTitle("Scienza e cultura dell'alimentazione · I cereali")
for img,tx in pages:
    im=Image.open(img); h=W*im.height/im.width
    c.drawImage(ImageReader(img),0,(H-h)/2,W,h)
    t=c.beginText(20,H-20); t.setTextRenderMode(3); t.setFont('Helvetica',8)
    import textwrap
    for line in textwrap.wrap(tx,150): t.textLine(line)
    c.drawText(t); c.showPage()
c.save(); print(len(pages),'pagine')
