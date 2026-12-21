import sys,re,json,subprocess
sys.path.insert(0,'.')
from slides_data import P
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('FG','/root/.fonts/Figtree-Medium.ttf'))
subprocess.run(['ffmpeg','-y','-v','error','-ss','60','-i','cam_clean.mkv','-frames:v','1','-vf','crop=412:309:0:0','cam_still.png'])
cam=Image.open('cam_still.png').convert('RGB')
W,H=landscape(A4);ih=W*1080/1920;y0=(H-ih)/2
def page(c,png,text):
    c.drawImage(png,0,y0,W,ih)
    t=c.beginText(20,H-30);t.setFont('FG',8);t.setTextRenderMode(3)
    for l in text.split('\n'): t.textLine(l)
    c.drawText(t);c.showPage()
c=canvas.Canvas('/home/user/w/out/Dispensa_Scienze_umane.pdf',pagesize=(W,H))
c.setTitle('Scienze umane · La religione nella società contemporanea')
page(c,'cover_static.png','Scienze umane\nLA RELIGIONE NELLA SOCIETÀ CONTEMPORANEA\nArgomenti: '+' · '.join(['La religione come fenomeno universale','La religione per i sociologi classici','La religione nella società di oggi',"Il fondamentalismo e la religione nell'epoca di Internet"]))
for n,p in enumerate(P,1):
    im=Image.open(f'slides/{p["id"]}_x.png').convert('RGB');im.paste(cam,(1428,148));im.save('tmp_page.png')
    tx=p['t']+'\n'+'\n'.join(re.sub('<[^>]+>','',h+t) for h,t in p['c'])+'\nParole chiave: '+', '.join(p['kw'])+f'\nScienze umane · Pagina {n}'
    page(c,'tmp_page.png',tx)
c.save()
# mappe
c=canvas.Canvas('/home/user/w/out/Mappe_Scienze_umane.pdf',pagesize=(W,H))
c.setTitle('MAPPE · Scienze umane · La religione nella società contemporanea')
page(c,'cover_mappe.png','MAPPE\nScienze umane\nLA RELIGIONE NELLA SOCIETÀ CONTEMPORANEA')
nodes=json.load(open('map_testi.json'))
page(c,'maptest.png','Mappa: '+"Cos'è la religione?"+'\n'+'\n'.join(nodes))
c.save();print('pdf ok')
