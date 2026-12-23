import sys,json,subprocess,os,pymupdf
sys.path.insert(0,'/home/user/work/build')
import cards
B='/home/user/work/build'; A=B+'/asm'; V=A+'/Ideazione_Lez08_Parte1_1080p.mp4'
tl={n:(s,d) for n,s,d in json.load(open(A+'/timeline_Parte1.json'))}
os.makedirs(A+'/pg',exist_ok=True)
pages=[]  # (pg,time,text)
def last(n,off=1.0): s,d=tl[n]; return s+d-off
pages.append((1,last('COP',1.0),'Ideazione, progettazione e industrializzazione dei prodotti di moda. Il costume bizantino'))
for k in range(1,11):
    rid=f'R{k:02d}'; info=json.load(open(f'{B}/pezzi/{rid}_info.json')); s0=tl['D%02d'%k][0]
    for i,sl in enumerate(info['slides']):
        cs=cards.RUN[rid]['slides'][i]
        txt=sl['title']+'. '+' '.join(c['text'] for c in cs['cards'])+' Parole chiave: '+', '.join(cs.get('kw',[]))
        pages.append((sl['pg'],s0+sl['cards'][-1]+1.5,txt))
for n,pg,t in [('A1',12,'Approfondimento: Come nasce un mosaico'),('A2',20,'Approfondimento: La seta di Costantinopoli'),('A3',42,"Approfondimento: L'abito di Giustiniano"),('A4',56,'Approfondimento: I colori e le insegne')]:
    pages.append((pg,last(n),t))
MAPS=[('M1',16),('M2',28),('M4',48),('M3',59)]
import mk_maps
for n,pg in MAPS+[('MFIN',65)]:
    pages.append((pg,last(n,1.0),'Mappa concettuale'))
# glossario / compiti: pagine reali dalle slide (una pagina ogni slide)
gs,gd=tl['GLOS']; cs,cd=tl['COMP']
for k,(pg,tt) in enumerate([(60,0.30),(61,0.46),(62,0.62),(63,0.78),(64,0.97)]): pages.append((pg,gs+gd*tt,'Glossario'))
for pg,tt in [(66,0.45),(67,0.95)]: pages.append((pg,cs+cd*tt,'Compiti'))
pages.sort()
doc=pymupdf.open(); mapimgs=[]
for pg,t,txt in pages:
    f=f'{A}/pg/p{pg:03d}.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',V,'-frames:v','1','-q:v','2',f],check=True)
    p=doc.new_page(width=842,height=595); h=842*9/16; r=pymupdf.Rect(0,(595-h)/2,842,(595+h)/2)
    p.insert_image(r,filename=f)
    p.insert_textbox(r,txt,fontsize=6,render_mode=3,fontname='helv')
    if pg in (1,16,28,48,59,65): mapimgs.append((pg,f))
doc.set_metadata({'title':'Il costume bizantino – Dispensa'}); doc.save(A+'/Dispensa_Ideazione_Lez08.pdf',garbage=3,deflate=True)
# mappe
from PIL import Image,ImageDraw,ImageFont
cov=Image.open(mapimgs[0][1]).convert('RGB'); d=ImageDraw.Draw(cov)
fnt=ImageFont.truetype(next(p for p in [f'/root/.fonts/{x}' for x in os.listdir('/root/.fonts')] if 'Bricolage' in p),90)
d.text((1500,60),'MAPPE',font=fnt,fill=(0x20,0x60,0xAF)); cov.save(A+'/pg/mappe_cop.jpg',quality=95)
m=pymupdf.open()
for f in [A+'/pg/mappe_cop.jpg']+[x[1] for x in mapimgs[1:]]:
    p=m.new_page(width=842,height=595); h=842*9/16; r=pymupdf.Rect(0,(595-h)/2,842,(595+h)/2); p.insert_image(r,filename=f)
    p.insert_textbox(r,'Mappe. Il costume bizantino' if f.endswith('cop.jpg') else 'Mappa concettuale',fontsize=6,render_mode=3,fontname='helv')
m.save(A+'/Mappe_Ideazione_Lez08.pdf',garbage=3,deflate=True); print(len(doc),len(m))
