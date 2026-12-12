import sys,os,json,re
sys.path.insert(0,'/home/user/work/build')
from lib import *
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
M=W+'/mat';D=OUT+'/consegna';PC=json.load(open(M+'/pieces_slides.json'));S=json.load(open(M+'/card_frasi.json'))
sh(['ffmpeg','-v','error','-y','-i',OUT+'/bg.mp4','-frames:v','1',OUT+'/bg0.png'])
BG=Image.open(OUT+'/bg0.png').convert('RGB')
TT={x['nome']:x['testo'] for x in json.load(open(W+'/scambio/moda-tecnologie-III-lez08/testi_voci.json'))}
ARG=['Classificare e denominare i tessuti','Tessuti con effetti minuti','Tessuti rigati e scozzesi','Tessuti traforati','Tessuti a pelo','Tessuti a coste, operati e jacquard','Leggeri, increspati, rustici ed elasticizzati']
pages=[]  # (PIL image, testo invisibile)
def blu(png):
    im=BG.copy();o=Image.open(png).convert('RGBA');im.paste(o,(0,0),o);return im
sc=OUT+'/sc/'
pages.append((blu(sc+'cop7.png'),f'{MATERIA}. Tessuti. '+' '.join(ARG)))
GL=TT['L8_GL'];RF=TT['L8_RFIN']
for k in range(1,8):
    pages.append((blu(sc+f'tit{k}.png'),f'Argomento {k}. {ARG[k-1]}'))
    for p in [p for p in PC if p['arg']==k]:
        for sl in p['slides']:
            pages.append((Image.open(sl['states'][0]).convert('RGB'),' '.join(S[i]['testo'] for i in sl['sents'])+f' {MATERIA}. Pagina {sl["pag"]}'))
        if p['insert_after']:
            im=Image.new('RGB',(1920,1080),'white');im.paste(Image.open(f'{OUT}/pz/appro{k}.mp4.bg.png'),(60,150))
            # tutte le frasi dell'approfondimento in una pagina
            from appro import frasi
            F=frasi(TT[f'L8_A{k}']);body=f'<div class="k">{esc(ARG[k-1].upper())}</div><div class="lab">LO SAPEVI?</div><div class="q on" style="top:190px;font-size:36px">{esc(" ".join(F))}</div>'
            pages.append(('AP',k,body,' '.join(F)))
    pages.append((blu(sc+f'pil{k}_x.png'),'Ripasso. '+TT[f'L8_R{k}']))
    pages.append((blu(sc+f'quiz{k}.png'),f'Quiz. {ARG[k-1]}. Cinque domande, serve almeno l\'ottanta per cento per continuare.'))
pages.append((blu(sc+'gl_-1.png'),'Glossario. '+GL.replace('Glossario. ','')))
pages.append((blu(sc+'rf_-1.png'),RF));pages.append((blu(sc+'ver.png'),'Verifica di sbarramento. Tredici domande, serve almeno l\'ottanta per cento per continuare.'))
# pagine approfondimento: render con CARD_CSS
import appro
out=[]
with R() as r:
    for pg in pages:
        if pg[0]=='AP':
            _,k,body,txt=pg
            c=r.shot(body,f'{OUT}/sc/dap{k}.png',True,appro.CARD_CSS)
            im=Image.new('RGB',(1920,1080),'white');im.paste(Image.open(f'{OUT}/pz/appro{k}.mp4.bg.png'),(60,150));o=Image.open(c).convert('RGBA');im.paste(o,(0,0),o);out.append((im,txt))
        else: out.append(pg)
os.makedirs(OUT+'/dsp',exist_ok=True)
PW,PH=842,595;c=canvas.Canvas(D+'/Tecnologie_Lez8_Dispensa.pdf',pagesize=(PW,PH))
c.setTitle('Tessuti');c.setSubject(MATERIA)
for n,(im,txt) in enumerate(out,1):
    p=f'{OUT}/dsp/{n:03d}.jpg';im.resize((1920,1080)).save(p,quality=90)
    h=PW*9/16;y=(PH-h)/2;c.drawImage(p,0,y,PW,h)
    # strato di testo invisibile
    t=c.beginText(20,PH-20);t.setTextRenderMode(3);t.setFont('Helvetica',8)
    for line in re.findall(r'.{1,150}(?:\s|$)',txt): t.textLine(line.strip())
    c.drawText(t);c.showPage()
c.save();print(len(out),'pagine')
