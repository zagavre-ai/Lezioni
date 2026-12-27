import json,re
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
from PIL import Image
P='/home/user/lez02/p3/'
M=json.load(open(P+'slides/manifest.json'));C=json.load(open('cards_P3.json'));V={r['nome']:r['testo'] for r in json.load(open('testi_voci.json'))}
src=open('pezzi.js').read()
def lst(name):
    m=re.search('const '+name+r'=\{(.*?)\};\s*\n',src,re.S);d={}
    for mm in re.finditer(r'(C\d):\[(.*?)\]\s*[,}]?\s*(?=C\d:|$)',m.group(1),re.S): d[mm.group(1)]=re.findall(r'"((?:[^"\\]|\\.)*)"',mm.group(2))
    return d
FACTS=lst('FACTS');RIP=lst('RIP')
T=json.load(open('titles_P3.json'))
W,H=landscape(A4);c=canvas.Canvas(P+'out/Dispensa_Tecnologie_Lez2_Parte3_A4.pdf',pagesize=(W,H))
c.setTitle('Preparazione, parte II');c.setAuthor('Centro Studi Telesio')
def page(png,text):
    im=Image.open(png);w=W;h=w*im.height/im.width
    if h>H: h=H;w=h*im.width/im.height
    x=(W-w)/2;y=(H-h)/2
    c.drawImage(ImageReader(png),x,y,w,h)
    t=c.beginText(20,H-30);t.setTextRenderMode(3);t.setFont('Helvetica',8)
    for line in text.split('\n'): t.textLine(line)
    c.drawText(t);c.showPage()
MAT="Tecnologie dei materiali e dei processi produttivi e organizzativi della moda"
PZ='/home/user/lez02/p2/pz/'
page(P+'COVD.png',"Preparazione, parte II\n"+MAT+"\n"+"\n".join(T.values()))
page(P+'SP0.png',"Ripasso. Quello che abbiamo visto nella parte precedente")
for f,txt in [('P_B1_6',"Le fibre man-made e la filatura"),('P_B2_7',"Le fibre artificiali cellulosiche"),('P_B3_7',"Le fibre artificiali minori e a base minerale"),('P_B4_7',"Le fibre sintetiche"),('P_B5_7',"Le innovazioni nelle fibre man-made")]:
    page(PZ+f+'.png',"Ripasso. "+txt)
for i,k in enumerate(['C1','C2','C3','C4','C5'],1):
    page(P+f'T{i}.png',f"Argomento {i}\n{T[k]}")
    seen=set();cards=C[k]['cards']
    sl={}
    for s in M[k]['states']: sl.setdefault(s['slide'],[]).append(s)
    for sn,sts in sl.items():
        idx=[int(re.search(r'_(\d+)\.png',s['png']).group(1)) for s in sts]
        page(sts[0]['png'],T[k]+"\n"+"\n".join(cards[j]['testo'] for j in idx))
    # approfondimento: bg + img + card finali
    bg=Image.open(P+f'pz/ANbg_{k}.png').convert('RGB');imgn={'C1':'IMG_P3_macchine','C2':'IMG_P3_laboratorio','C3':'IMG_P3_sicurezza','C4':'IMG_P3_laboratorio_sicurezza','C5':'IMG_P3_fibre_animali'}[k]
    im=Image.open(P+f'img/{imgn}.png').convert('RGB').resize((1000,562));bg.paste(im,(80,250));ov=Image.open(P+f'pz/AN_{k}_3.png').convert('RGBA');bg.paste(ov,(0,0),ov);bg.save(P+f'pz/ANfin_{k}.png')
    page(P+f'pz/ANfin_{k}.png',"Lo sapevi? "+T[k]+"\n"+"\n".join(FACTS[k]))
    page(P+f'pz/P_{k}_{len(RIP[k])+1}.png',"Ripasso. "+T[k]+"\n"+"\n".join(RIP[k]))
GLT=json.load(open('glossario_testi.json'))
for n,t in [(4,'Glossario. Cellulosa, linter, mercerizzazione, sanforizzazione'),(8,'Glossario. Man-made, filiera, fiocco, rayon'),(11,'Glossario. Apriballe, reattivo di Schweitzer, luce di Wood'),(13,'Glossario. Sostanza, miscela, prodotto; frasi H e frasi P')]:
    page(P+f'pz/GL_{n}.png',t+'\n'+GLT[str(n)])
for n,t in [(5,'Ripasso finale. Prima parte: le fibre vegetali'),(10,'Ripasso finale. Seconda parte: le fibre man-made'),(15,'Ripasso finale. Terza parte: macchine, analisi, sicurezza')]:
    page(P+f'pz/RF_{n}.png',t)
page(P+'pz/VER.png',"Verifica finale. Per superarla serve almeno l'80% di risposte corrette")
page(P+'pz/CI.png',"Compiti")
CT=json.load(open(P+'compiti.json'))
for i,e in enumerate(CT['esercizi'],1): page(P+f'pz/CP_{i}.png',f"Compito {i}. "+e['testo'])
page(P+'pz/CP_F.png',"Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.")
c.save();print('pagine',c.getPageNumber()-1)
