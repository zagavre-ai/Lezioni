import sys,re
from lesson import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
from PIL import Image
PART=int(sys.argv[1]); clips=json.load(open(f'{ROOT}/clips_p{PART}.json'))
FIN=json.load(open(f'{SC}/finals.json')); R_=R()
cards=json.load(open('cards_al.json')); slides=json.load(open('slides.json'))
import make_prof as MP
def texts(o,acc):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('html','title','q','label','sp','t','lead','foot','tag') and isinstance(v,str): acc.append(re.sub('<[^>]+>',' ',v).replace('&amp;','&'))
            else: texts(v,acc)
    elif isinstance(o,list):
        for v in o: texts(v,acc)
    return acc
pages=[]  # (png, [testi])
def comp(png):  # su bianco o blu
    return png
def frame_png(st):
    bg=st.get('_bg','white'); S={k:v for k,v in st.items() if k!='_bg'}
    p=R_.png(S); im=Image.open(p).convert('RGBA')
    base=Image.new('RGBA',im.size,(255,255,255,255) if bg=='white' else (17,47,100,255))
    if bg!='white':
        bgf=f'{SC}/_bgframe.png'
        if not os.path.exists(bgf): subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',f'{ROOT}/bg_blue.mp4','-frames:v','1',bgf],check=True)
        base=Image.open(bgf).convert('RGBA')
    base.alpha_composite(im); out=p.replace('.png','_f.png'); base.convert('RGB').save(out); return out
# copertina dispensa: solo materia e titolo
cv=dict(type='cover',title='Menù',items=[],p1=1,img=None,foot='')
cv_png=frame_png(dict(cv,_bg='blue')); pages.append((cv_png,['Laboratorio dei servizi enogastronomici - Settore Cucina','Menù']))
seen=set()
slide_of={};
for s in slides:
    for k,ci in enumerate(s['cards']): slide_of[ci]=s['id']
T=MP.T
for c in clips:
    b=os.path.basename(c['f'])
    if c.get('t0') is not None:
        ids=[]
        a=MP.active(c['t0']); ids.append(slide_of[a])
        for i in range(len(T)):
            if c['t0']<T[i]<c['t1']: ids.append(slide_of[i])
        for sid in ids:
            if sid in seen: continue
            seen.add(sid); sl=slides[sid]; k=len(sl['cards'])-1
            png=f"{MP.PNG}/s{sid:03d}_{k}_.png"
            tx=[sl['h']]+([sl['lead']] if sl['lead'] else [])+[cards[i]['text'] for i in sl['cards']]
            pages.append((png,tx))
    elif b in FIN and not b.startswith('sigla') and b!='cover.mp4':
        st=FIN[b]; 
        if st.get('type')=='map':
            for n in st['nodes']: n['p']=1;n['hl']=False
            for l in st['lines']: l['p']=1
        pages.append((frame_png(st),texts(st,[])))
def pdf(out,pgs,mappe=False):
    A=landscape(A4);W,H=A;c=canvas.Canvas(out,pagesize=A)
    c.setTitle('Menù');c.setAuthor('Centro Studi Telesio')
    for i,(png,tx) in enumerate(pgs):
        im=Image.open(png); w=W; h=W*im.size[1]/im.size[0]; y=(H-h)/2
        c.drawImage(ImageReader(png),0,y,w,h)
        t=c.beginText(30,H-40); t.setTextRenderMode(3); t.setFont('Helvetica',10); t.setLeading(12)
        for line in tx:
            for part in re.findall(r'.{1,120}(?:\s|$)',line.replace('\n',' ')): t.textLine(part.strip())
        c.drawText(t); c.showPage()
    c.save()
os.makedirs(f'{ROOT}/out',exist_ok=True)
pdf(f'{ROOT}/out/Dispensa_Menu_Parte{PART}.pdf',pages)
print('dispensa pagine',len(pages))
