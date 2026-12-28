import sys,os,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
import pieces,plan,vox
from pieces import *
IMG=SC+'img/'
def im(n):
    p=IMG+n+'.png'; return 'file://'+p if os.path.exists(p) else None
TXT={v['nome']:v['testo'] for v in json.load(open(SC+'wt_voci/scambio/alb-alimentazione-III-IV-lez05/testi_voci.json'))}
def vf(n): return n
def have(n): return os.path.exists(VOX+"/"+n+".wav")
TOP=['La carne: struttura e macellazione','La classificazione della carne','Conservazione, salumi e carne processata','Valore nutrizionale e sostenibilità della carne','I prodotti ittici: rischi, classificazione e freschezza','Molluschi, crostacei e conservazione']
P1,P2=plan.P1,plan.P2
def pg(k): return P1.get(k) or P2.get(k)
APIMG={'AP1_1':('A1_APPROF_1','IMG_MUSCOLO'),'AP1_2':('A1_APPROF_2','IMG_MACELLAZIONE_TAVOLA'),
 'AP2_1':('A2_APPROF_1','IMG_BOVINI_ETA'),'AP2_2':('A2_APPROF_2','IMG_TAGLI_BOVINO'),
 'AP3_1':('A3_APPROF_1','IMG_CONSERVAZIONE_CARNE'),'AP3_2':('A3_APPROF_2','IMG_SALUMI'),'AP3_3':('A3_APPROF_3','IMG_CARNE_PROCESSATA|IMG_SALUMI'),
 'AP4_1':('A4_APPROF_1','IMG_NUTRIENTI_CARNE|IMG_COPERTINA'),'AP4_2':('A4_APPROF_2','IMG_CARNE_SOSTENIBILE'),
 'AP5_1':('A5_APPROF_1','IMG_RISCHI_ITTICI|IMG_PESCE_FRESCO'),'AP5_2':('A5_APPROF_2','IMG_PESCE_FRESCO'),
 'AP6_1':('A6_APPROF_1','IMG_CONSERVAZIONE_PESCE|IMG_PESCE_FRESCO'),'AP6_2':('A6_APPROF_2','IMG_MOLLUSCHI')}
def pickimg(s):
    for n in s.split('|'):
        p=IMG+n+'.png'
        if os.path.exists(p): return p
def cap(s): return s[0].upper()+s[1:]
def pillola(n,name,title):
    t=TXT[name]; parts=re.split(r'\s(?:Uno|Due|Tre|Quattro|Cinque|Sei):\s',' '+t.split('. ',1)[1] if False else t)
    head=parts[0]; rows=[cap(x.strip()) for x in parts[1:]]
    return rows
def run(only=None):
    # approfondimenti
    for k,(vn,im_) in APIMG.items():
        if only and k not in only: continue
        if not have(vn): continue
        tag='LO SAPEVI?' if vn=='A3_APPROF_3' else 'APPROFONDIMENTO'
        text=TXT[vn]
        if text.startswith('Lo sapevi? '): text=text[len('Lo sapevi? '):] if False else text
        pieces.approf(k,pickimg(im_),text,vf(vn),tag=tag)
        print('ok',k,flush=True)
    # pillole
    for n,name in ((1,'A1_PILLOLA_CARNE'),(2,'A2_PILLOLA_CLASSIFICAZIONE'),(3,'A3_PILLOLA_CONSERVAZIONE'),(4,'A4_PILLOLA_NUTRIZIONE'),(5,'A5_PILLOLA_ITTICI'),(6,'A6_PILLOLA_MOLLUSCHI')):
        if only and 'PIL%d'%n not in only: continue
        rows=pillola(n,name,TOP[n-1])
        pieces.rows_voice('PIL%d'%n,'RIPASSO',TOP[n-1],rows,vf(name),pg('PIL%d'%n),jingle='repaso.wav',sm=(sum(len(x) for x in rows)>430))
        print('ok PIL',n,flush=True)
    # mappe
    for n,vn in ((1,'MAPPA_1'),(2,'MAPPA_2'),(3,'MAPPA_3'),(4,'MAPPA_4'),(5,'MAPPA_5')):
        if only and 'M%d'%n not in only: continue
        if not have(vn): continue
        pieces.mappa('M%d'%n,'M%d'%n,vf(vn),pg('M%d'%n)); print('ok M',n,flush=True)
if __name__=='__main__':
    run(sys.argv[1:] or None)
