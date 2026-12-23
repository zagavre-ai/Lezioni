import sys,os,json,subprocess,re; sys.path.insert(0,'/tmp/claude-0/s/185325064225/scratchpad/w/b')
from assemble import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Fig','/root/.fonts/Figtree-Regular.ttf'))
FR=W+'/dsp'; os.makedirs(FR,exist_ok=True)
def grab(src,t,name):
    p=f'{FR}/{name}.jpg'
    if not os.path.exists(p): subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',src,'-frames:v','1','-q:v','2',p],check=True)
    return p
def strip_tags(h): return re.sub(r'<[^>]+>','',h).replace('&amp;','&')
def build(out):
    pages=[]  # (jpg, [testi])
    # copertina
    pages.append((grab(W+'/s/cover.mp4',dur(W+'/s/cover.mp4')-1.2,'cover'),[TITLE,MAT]+TOPICS))
    with Br() as br:
        for k in range(8):
            piece=PIECES_()[k]
            units=__import__('plan').units_of(k)
            groups,L=groups_for(k,br,units)
            clips=json.load(open(f'{W}/clips_{k}.json'))
            t=0
            for gi,g in enumerate(groups):
                d=clips[gi][1]; texts=[strip_tags(c['html']) for c in g]
                pages.append((grab(f'{W}/D{k}.mp4',t+d*0.85,f'd{k}_{gi}'),[TOPS(k)]+texts)); t+=d
            # app, map
            if k>=1:
                pages.append((grab(f'{W}/s/A{k}.mp4',dur(f'{W}/s/A{k}.mp4')*0.7,f'a{k}'),[TOPICS[k-1]]+[c[0] for c in APP[k]['caps']]))
                if k in MAPS: pages.append((f'{W}/s/map{k}_final.png',[MAPS[k]['q']]+[ (n[2] if isinstance(n[2],str) else ' '.join(n[2])) for n in MAPS[k]['nodes']]))
    c=canvas.Canvas(out,pagesize=landscape(A4)); PW,PH=landscape(A4)
    for jpg,texts in pages:
        h=PW*1080/1920; c.drawImage(jpg,0,(PH-h)/2,width=PW,height=h)
        t=c.beginText(20,PH-30); t.setTextRenderMode(3); t.setFont('Fig',9)
        for x in texts: t.textLine(x)
        c.drawText(t); c.showPage()
    c.save(); print(out,len(pages),'pagine')
def PIECES_(): return json.load(open(W+'/pieces.json'))
def TOPS(k): 
    from build_prof import TOP; return TOP[k][0]
if __name__=='__main__': build(sys.argv[1])
