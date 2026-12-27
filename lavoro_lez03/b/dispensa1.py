import sys,json,os,re,subprocess,glob
sys.path.insert(0,'/home/user/work/b')
from contenuti import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
from playwright.sync_api import sync_playwright
W='/home/user/work/'; PI=W+'p1/'; os.makedirs(PI+'disp',exist_ok=True)
def frame(piece,t,out):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',piece,'-frames:v','1',out],check=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
pages=[]  # (png, testo)
# copertina
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file://'+W+'sc/scene.html'); pg.evaluate("Promise.all(['40px Fig','40px FigS','40px FigB','40px Bri'].map(f=>document.fonts.load(f))).then(()=>1)"); pg.wait_for_timeout(300)
    pg.evaluate("([p,s])=>init(p,s)",[{'mode':'cover','dark':True,'title':TITOLO,'materia':MATERIA,'img':'file://'+W+'scambio/caputi/kit_caputi/esempi_acquerello/Figurino_gonna_tubo_acquerello.png','items':[]},[[0,1]]])
    pg.evaluate("render(9)"); pg.screenshot(path=PI+'disp/cover.png'); br.close()
pages.append((PI+'disp/cover.png',f'{MATERIA}. {TITOLO}'))
for n in range(1,7):
    t=[x for x in T if x['n']==n][0]
    S=json.load(open(W+f's/T{n}.json'))['states']; bysl={}
    for s in S:
        k=os.path.basename(s['png'])[:3]; bysl.setdefault(k,[]).append(s)
    for k,ss in sorted(bysl.items()): pages.append((ss[-1]['png'],' '.join(x['txt'] for x in ss)))
    if n==1:
        for nm,tt in (('FIG1_dietro','Il tracciato del dietro'),('FIG1_davanti','Il tracciato del davanti')):
            f=PI+nm+'.mp4'; o=PI+f'disp/{nm}.png'; frame(f,dur(f)-1.0,o); pages.append((o,tt))
    for nm,txt in ((f'AN{n}',t['titolo']+'. '+t['an']),(f'PIL{n}',t['titolo']+'. '+' '.join(x[0] for x in t['p']))):
        f=PI+nm+'.mp4'; o=PI+f'disp/{nm}.png'; frame(f,dur(f)-0.8,o); pages.append((o,txt))
for nm,txt in (('GLO1','Glossario. '+' '.join(a+': '+s for a,v,s in GLOS1)),('RIP','Ripasso finale. '+' '.join(t['rip'][0] for t in T[:6]))):
    f=PI+nm+'.mp4'; o=PI+f'disp/{nm}.png'; frame(f,dur(f)-0.8,o); pages.append((o,txt))
c=canvas.Canvas(PI+'Dispensa_Laboratori_Lez3_Parte1_A4.pdf',pagesize=landscape(A4)); pw,ph=landscape(A4)
for png,txt in pages:
    c.drawImage(ImageReader(png),0,(ph-pw*9/16)/2,width=pw,height=pw*9/16)
    t=c.beginText(20,ph-30); t.setTextRenderMode(3); t.setFont('Helvetica',8)
    import textwrap
    for l in textwrap.wrap(txt,150): t.textLine(l)
    c.drawText(t); c.showPage()
c.setTitle(f'{MATERIA} · {TITOLO} · Parte 1'); c.save()
print(len(pages),'pagine')
