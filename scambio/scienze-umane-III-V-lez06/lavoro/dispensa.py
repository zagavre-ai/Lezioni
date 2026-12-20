import sys,os,io
sys.path.insert(0,'/home/user/work/build')
from lesson import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Fig','/root/.fonts/Figtree-Regular.ttf'))
PW,PH=landscape(A4)
def bluebg():
    from PIL import Image
    f=f'{WORK}/bluebg.mp4'; p=f'{WORK}/bluebg_still.png'
    if not os.path.exists(p): sh(['ffmpeg','-v','error','-y','-ss','3','-i',f,'-frames:v','1',p])
    return Image.open(p).convert('RGBA')
def coverpage(mappe=False):
    im=bluebg(); c=cover(4,False)
    if mappe:
        d=ImageDraw.Draw(c); d.text((110,40),'MAPPE',font=font('t',70),fill=YEL)
    im.alpha_composite(c); return im.convert('RGB')
def page_pdf(c,im,text):
    buf=io.BytesIO(); im.convert('RGB').save(buf,'JPEG',quality=92); buf.seek(0)
    c.drawImage(ImageReader(buf),0,0,PW,PH)
    t=c.beginText(20,PH-30); t.setTextRenderMode(3); t.setFont('Fig',8)
    for l in text: t.textLine(l)
    c.drawText(t); c.showPage()
def slide_noteacher(s):
    sl=SL[s]; im=slide_frame(sl['title'],sl['cards'],None,sl['kw'],PAGE[s],False)
    d=ImageDraw.Draw(im); 
    d.text((1428,150),'Parole chiave',font=font('x',32),fill=BLUE); y=202
    for k in sl['kw'][:5]:
        f=font('b',30); w=min(tw(d,k,f)+40,412); d.rounded_rectangle((1428,y,1428+w,y+52),14,fill=(232,240,252),outline=(190,208,236),width=2); d.text((1448,y+7),k,font=f,fill=NAVY); y+=66
    return im
def make(out_disp,out_map):
    c=canvas.Canvas(out_disp,pagesize=(PW,PH),pageCompression=1); c.setTitle(f'{TITOLO} · dispensa'); 
    page_pdf(c,coverpage(),[MATERIA,TITOLO])
    for k,a in enumerate(ARG,1):
        seen=[]
        for _,s,_ in a['seq']:
            if s not in seen: seen.append(s)
        for s in seen:
            sl=SL[s]; page_pdf(c,slide_noteacher(s),[sl['title']]+sl['cards']+sl['kw'])
        # approfondimento: ultimo fotogramma
        sc=build_approf(k); page_pdf(c,sc.render(sc.dur-0.5),[f'Approfondimento'])
        m=MAPS[k-1]; page_pdf(c,draw_map(MapSpec(m['title'],m['spec']),{n['id'] for n in m['spec']},None,PAGE[f'M{k}']),[m['title']]+[t for n in m['spec'] for t in n['text']])
    for i in range(0,len(GLOS),3):
        cards=[f'{g}: {t}' for g,t in GLOS[i:i+3]]; page_pdf(c,slide_frame('Glossario',cards,None,None,PAGE['G'],False),['Glossario']+cards)
    c.save()
    c=canvas.Canvas(out_map,pagesize=(PW,PH),pageCompression=1); c.setTitle(f'{TITOLO} · mappe')
    page_pdf(c,coverpage(True),['MAPPE',MATERIA,TITOLO])
    for k,m in enumerate(MAPS,1):
        page_pdf(c,draw_map(MapSpec(m['title'],m['spec']),{n['id'] for n in m['spec']},None,k+1),[m['title']]+[t for n in m['spec'] for t in n['text']])
    c.save()
if __name__=='__main__': make(sys.argv[1],sys.argv[2])
