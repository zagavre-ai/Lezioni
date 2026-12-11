# uso: dispensa.py N -> dispensa A4 orizzontale (identica al video, con testo invisibile) e PDF delle mappe
import sys,os,json,re,subprocess
sys.path.insert(0,'/home/user/w/b')
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from screen import scr,TXT
import cfg
from playwright.sync_api import sync_playwright
B='/home/user/w/b';CL=B+'/clips/';N=sys.argv[1]
plan=json.load(open(B+'/plan.json'));pages=plan['pages'][N];PI=plan['PI'];SL=plan['SL']
S_=json.load(open(B+'/slides.json'));M=json.load(open(B+'/maps.json'))
MAT=cfg.MATERIA
pdfmetrics.registerFont(TTFont('Fig','/root/.fonts/Figtree-Regular.ttf'));pdfmetrics.registerFont(TTFont('FigB','/root/.fonts/Figtree-Bold.ttf'))
D=B+f'/dispensa{N}/';os.makedirs(D,exist_ok=True)
def strip(h): return re.sub(r'<[^>]+>','',h)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def grab(clip,t,png):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',CL+clip+'.mkv','-frames:v','1','-update','1',png],check=True)
def slide_time(si):
    # fine della slide: poco prima della slide successiva (o della fine del pezzo)
    pid=[k for k,(a,b) in SL.items() if a<=si<=b][0];s,e=PI[pid]
    if si+1<=SL[pid][1]:
        nxt=min(cfg.T[u] for u in S_[si+1]['units']);tn=nxt-(0.64 if nxt>=911.5 else 0)
    else: tn=e
    return pid,max(0.5,tn-0.35-s)
def text_of(c):
    if re.fullmatch(r'S\d+',c):
        s=S_[int(c[1:])];return [strip(s['title'])]+[strip(cfg.card_html(cfg.U[u])) for u in s['units']]+cfg.kws([cfg.U[u] for u in s['units']])
    if c in M or c.startswith('MAP'):
        m=M[c[3:]];return [m['kicker']]+[strip(l if isinstance(l,str) else l[1]) for n in m['nodes'] for l in n['lines']]
    if c=='MF': return ['Mappa finale della lezione: la seta']+scr('MF')[1:]
    if c.startswith('TI'): return ['Argomento '+c[2:]]
    if c.startswith('Q') and len(c)==2: return ['Quiz','5 domande sull\'argomento appena visto','Per continuare serve almeno l\'80% di risposte giuste']
    if c=='VER': return ['Verifica finale','Per superare la verifica serve almeno l\'80% di risposte giuste']
    if c=='CI': return ['Compiti']
    if c=='COP': return [MAT,'Seta']
    if c=='GL1': return scr('GL1')
    if c in TXT: return scr(c)
    return [c]
imgs=[]
for c,n in pages:
    png=D+f'p{n:03d}.png'
    if re.fullmatch(r'S\d+',c):
        pid,t=slide_time(int(c[1:]));grab(pid,t,png)
    else:
        d=dur(CL+c+'.mkv')
        t={'COP':d-0.6,'MAP1':d-1.5,'MAP2':d-1.5,'MAP3':d-1.5,'MAP4':d-1.5,'MF':d-1.5}.get(c)
        if t is None: t=3.0 if (c.startswith('TI') or c=='CI' or (c.startswith('Q') and len(c)==2) or c=='VER') else d-0.8
        grab(c,t,png)
    imgs.append((c,n,png))
# copertine (solo materia e titolo)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=br.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file:///home/user/w/b/html/copertina.html');pg.wait_for_timeout(400)
    pg.evaluate("d=>init(d)",{'kicker':MAT,'title':'Seta','args':[],'noargs':True,'off':30});pg.evaluate("render(0)");pg.screenshot(path=D+'cop.png')
    pg.evaluate("d=>init(d)",{'kicker':MAT,'title':'Seta','args':['MAPPE'],'off':30});pg.evaluate("render(0)");pg.screenshot(path=D+'copmappe.png')
    br.close()
W,H=landscape(A4)
def pdf(out,items,cover):
    cv=canvas.Canvas(out,pagesize=(W,H));cv.setTitle('Seta — '+MAT)
    def page(png,txts,label):
        iw=W;ih=W*1080/1920;y=H-ih-10
        cv.drawImage(png,0,y,iw,ih)
        t=cv.beginText(20,y-20);t.setFont('Fig',8);t.setTextRenderMode(3)
        for x in txts: t.textLine(x)
        cv.drawText(t)
        if label:
            cv.setFont('FigB',9);cv.setFillColorRGB(0.125,0.376,0.686);cv.drawString(20,18,label)
        cv.showPage()
    page(cover,[MAT,'Seta'],None)
    for c,n,png in items: page(png,text_of(c),f'{MAT} · Pagina {n}')
    cv.save()
pdf(B+f'/Dispensa_Parte{N}.pdf',[(c,n,p) for c,n,p in imgs],D+'cop.png')
mp=[(c,n,p) for c,n,p in imgs if c.startswith('MAP') or c=='MF']
pdf(B+f'/Mappe_Parte{N}.pdf',[(c,i+1,p) for i,(c,n,p) in enumerate(mp)],D+'copmappe.png')
print('dispensa',len(imgs),'pagine; mappe',len(mp))
