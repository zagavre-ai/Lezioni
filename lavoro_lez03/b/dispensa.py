# dispensa.py PARTE : A4 orizzontale = pagine del video + strato di testo invisibile
import sys,json,os,re,subprocess,textwrap
sys.path.insert(0,'/home/user/work/b'); sys.path.insert(0,'/home/user/work/figs')
from contenuti import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
from playwright.sync_api import sync_playwright
PART=int(sys.argv[1]); W='/home/user/work/'; PI=W+f'p{PART}/'; os.makedirs(PI+'disp',exist_ok=True)
TOP={1:range(1,7),2:range(7,12),3:range(12,16)}[PART]
import importlib,glob
FIGS={}
for f in glob.glob(W+'figs/fig_t*.py'):
    n=int(re.findall(r'\d+',os.path.basename(f))[0]); FIGS[n]=importlib.import_module(os.path.basename(f)[:-3]).FIGS
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def frame(piece,t,out): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(0.1,t)),'-i',piece,'-frames:v','1',out],check=True)
pages=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file://'+W+'sc/scene.html'); pg.evaluate("Promise.all(['40px Fig','40px FigS','40px FigB','40px Bri'].map(f=>document.fonts.load(f))).then(()=>1)"); pg.wait_for_timeout(300)
    pg.evaluate("([p,s])=>init(p,s)",[{'mode':'cover','dark':True,'title':TITOLO,'materia':MATERIA,'img':'file://'+W+'img_t/Figurino_gonna_tubo_acquerello.png','items':[]},[[0,1]]])
    pg.evaluate("render(9)"); pg.screenshot(path=PI+'disp/cover.png'); br.close()
pages.append((PI+'disp/cover.png',f'{MATERIA}. {TITOLO}'))
def clip(nm,txt,back=0.8):
    f=PI+nm+'.mp4'
    if not os.path.exists(f): return
    o=PI+f'disp/{nm}.png'; frame(f,dur(f)-back,o); pages.append((o,txt))
if PART>1:
    prev=range(1,7) if PART==2 else range(7,12)
    clip('SPI0_P'+str(PART),'Ripasso della Parte precedente')
    for k in prev: clip(f'SPI{k}',[t for t in T if t['n']==k][0]['titolo']+'. '+[t for t in T if t['n']==k][0]['rip'][0])
for n in TOP:
    t=[x for x in T if x['n']==n][0]
    S=json.load(open(W+f's/T{n}.json'))['states']; by={}
    for s in S: by.setdefault(os.path.basename(s['png'])[:3],[]).append(s)
    for k,ss in sorted(by.items()): pages.append((ss[-1]['png'],' '.join(x['txt'] for x in ss)))
    ORD1=['T1_dietro','T1_davanti','T1_sagoma_dietro','T1_sagoma_davanti','T1_cintura','T1_mappa_vv2','T1_sagoma_vv2','T1_strisce']
    FL=FIGS[n] if n!=1 else sorted(FIGS[1],key=lambda F:ORD1.index(F['slug']))
    for F in FL:
        st,fr,say=F['build'](); clip('F_'+F['slug'],F['title']+'. '+' '.join(re.sub('<[^>]+>','',x['chip']) for x in st),1.5)
    clip(f'AN{n}',t['titolo']+'. '+t['an']); clip(f'PIL{n}',t['titolo']+'. '+' '.join(x[0] for x in t['p']))
if PART==1: clip('GLO1','Glossario. '+' '.join(a+': '+s for a,v,s in GLOS1)); clip('RIP_1','Ripasso finale. '+' '.join(t['rip'][0] for t in T[:6]))
elif PART==2: clip('GLO2a','Glossario. '+' '.join(a+': '+s for a,v,s in GLOS2[:4])); clip('RIP_2','Ripasso finale. '+' '.join(t['rip'][0] for t in T[6:11]))
else:
    clip('GLO2b','Glossario. '+' '.join(a+': '+s for a,v,s in GLOS2[4:])); clip('RIP_3','Ripasso finale. '+' '.join(t['rip'][0] for t in T[11:])); clip('VERIFICA','Verifica finale. Serve almeno l\'ottanta per cento di risposte giuste.')
c=canvas.Canvas(PI+f'Dispensa_Laboratori_Lez3_Parte{PART}_A4.pdf',pagesize=landscape(A4)); pw,ph=landscape(A4)
for png,txt in pages:
    c.drawImage(ImageReader(png),0,(ph-pw*9/16)/2,width=pw,height=pw*9/16)
    t=c.beginText(20,ph-30); t.setTextRenderMode(3); t.setFont('Helvetica',8)
    for l in textwrap.wrap(txt,150): t.textLine(l)
    c.drawText(t); c.showPage()
c.setTitle(f'{MATERIA} · {TITOLO} · Parte {PART}'); c.save(); print(len(pages),'pagine')
