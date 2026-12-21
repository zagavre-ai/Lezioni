import sys,json,os
sys.path.insert(0,'/home/user/w/b')
import scenes,mappe
from scenes import *
Q=json.load(open(W+'dati/quiz.json'))
RIGHE={ # voce: righe a schermo (parole del materiale della prof), una per tratto di voce
 'A1_APPROF':['Il reparto riceve le sagome, divise per colore o taglia, e gli accessori','Con i pezzi: scheda tecnica, capo campione e scheda del ciclo di confezione','Si comincia dai particolari: tasche, cinture e passanti','Poi si preparano il davanti e il dietro, con un eventuale stiro','Si chiude con l\'assemblaggio: il prodotto finito'],
 'A2_APPROF':['Punto di cucitura: il filo tra due penetrazioni dello stesso ago','Sei classi: la prima cifra del codice dice la classe','Punto più lungo = qualità più scadente: meno elastico, meno resistente','Ma si risparmiano tempo di lavorazione e filo','Densità: righello millimetrato o contapunti; tratto di due o più centimetri, poi si divide'],
 'A2_INS_CLASSI':['Classe 100: punto a catenella semplice, un solo filo','Classe 200: effetto a mano, funzione ornamentale','Classe 300: punto annodato, il più utilizzato','Classe 400: punto a catenella doppia, resistente ed elastico','Classe 500: sopraggitto, evita lo sfilacciamento','Classe 600: punto piatto di copertura, maglieria'],
 'A2_INS_CUCITURE':['Pulitura dei margini: blocca i fili del taglio vivo','Unione di strati: legata o chiusa, aperta, a incastro','Impunture: cuciture ornamentali','A riva: 2-3 mm dalla linea di unione · a piedino: fino a 5 mm'],
 'A3_APPROF':['Base piana: la più comune, punti di classe 300 e 400','Braccio (base cilindrica): maniche e gambe','Braccio rovesciato: perpendicolare all\'operatore','Colonna: forme tridimensionali, come le calzature','Monoblocco: compatta, bordi con punti di classe 400 e 500'],
 'A3_INS_AUTOMAZIONE':['Unità automatiche: lavorazioni standardizzate, grandi volumi','L\'addetto: prepara, attiva il ciclo, controlla, ritira il pezzo','Tasche a filetto e a toppa, passanti e fascioni','Asole e attaccatura dei bottoni','Bordatori: fettucce sbieche fino a 10 cm · orlatori: da 0,7 cm a 2-3 cm'],
 'A4_APPROF_CERNIERA':['Il labbro copre i dentini','Labbro da 1,5 cm: entità di cucitura di 2 cm sul lato della copertura','Cucitura d\'unione, margini aperti stirati','Cerniera appoggiata dal rovescio: cucitura a riva sulla fettuccia','Sul diritto: labbro piegato e impuntura a 1,5 cm'],
 'A4_APPROF_ORLI':['O1: piegatura semplice · sopraggitto punto 501 + impuntura punto 301','O2: piegatura doppia · 1 cm + 2 cm · impuntura a circa 1,8 cm','O3: sottopunto · catenella invisibile, punto 103','O4: bordato · striscia alta 4 volte il bordo meno 3 mm'],
 'A4_APPROF_ASOLE':['Lunghezza = diametro del bottone + spessore + 2 mm','Distanza tra le asole: dima o distanziatura automatica','A1 e A2: con occhiello, tessuti pesanti','A3 e A4: senza occhiello, tessuti di medio peso','A5: tessuti leggeri e camiceria · A6: in tessuto, capi di alta qualità'],
 'A5_APPROF':['Prima: sopraggitto sul fascione e striscia dei passanti','Sopraggitto dei fianchi, riprese cucite e stirate','Fianco sinistro, cerniera a due labbra da 0,5 cm, fianco destro','Orlo a sottopunto, passanti, fascione, travette, asola e bottone','Stiro finale a vapore e collaudo con metro e tabella misure'],
 'A5_INS_QUALITA':['Cucirino scelto in base al tessuto e al prodotto','Ago più grosso per i jeans, più sottile per seta e sintetiche','Punti irregolari o salti di punto: si cambia l\'ago','Tensione corretta e costante · affrancatura a inizio e fine','Fili volanti sul diritto: difetto molto grave']}
def righe_scene(pid,voce,titolo,img=None,tag='APPROFONDIAMO'):
    rows=RIGHE[voce]; s=split_sents(TESTO[voce]); d=vdur(voce)
    st=sent_times(voce,s,0.9); k=len(rows)
    ts=[st[min(len(s)-1,int(j*len(s)/k))] for j in range(k)]
    steps=[[a,(ts[i+1] if i+1<k else 0.9+d)+0.1] for i,a in enumerate(ts)]
    D={'kind':'linee','tag':tag,'title':titolo,'lines':rows,'steps':steps,'img':img,'imgw':620,'imgT':[0.6,0],'fs':40,'w':(1060 if img else 1740)}
    au=vox_ev(voce,0.9)+[(J('titolo'),0.1,-8)]
    return scene(pid,D,0.9+d+1.4,au,au,[0]+[x[0] for x in steps])
IMG=lambda n:(W+'vox/img/'+n+'.png') if os.path.exists(W+'vox/img/'+n+'.png') else None
def quiz5(a):
    out=[]
    for k,q in enumerate(Q[a-1]['domande']):
        wrong=[o for o in q['opzioni'][1:]]; pos=(k*2+a)%3; opts=wrong[:pos]+[q['opzioni'][0]]+wrong[pos:]
        out.append(scenes.quiz(f'Q{a}_{k+1}',k+1,5,q['domanda'],opts,pos)); 
    return out
if __name__=='__main__':
    what=sys.argv[1:]
    for w in what:
        if w=='titoli':
            for i,t in enumerate(['Il confezionamento industriale','Punti di cucitura e cuciture','Macchine da cucire e automazione','I componenti standardizzati','Il ciclo di confezione e la qualità'],1): titolo(f'TIT_A{i}',t)
        if w=='quiz':
            for a in range(1,6): quiz5(a)
        if w=='pillole':
            for a,t in zip(range(1,6),['Il confezionamento industriale','Punti di cucitura e cuciture','Macchine da cucire e automazione','I componenti standardizzati','Il ciclo di confezione e la qualità']):
                linee(f'PIL_A{a}','RIPASSIAMO',t,f'A{a}_PILLOLA',lines=split_sents(TESTO[f'A{a}_PILLOLA'])[1:],jingle='repaso')
        if w=='approf':
            T={'A1_APPROF':('Dal reparto al capo finito','IMG_REPARTO'),'A2_APPROF':('Il punto di cucitura','IMG_PUNTI'),'A2_INS_CLASSI':('Le sei classi dei punti',None),'A2_INS_CUCITURE':('Le cuciture per funzione',None),'A3_APPROF':('Le macchine da cucire industriali','IMG_MACCHINE'),'A3_INS_AUTOMAZIONE':('Le unità automatiche e gli accessori','IMG_TAGLIACUCI'),'A4_APPROF_CERNIERA':('La cerniera con un labbro','IMG_CERNIERA'),'A4_APPROF_ORLI':('Quattro orli',  'IMG_ORLO'),'A4_APPROF_ASOLE':('La lunghezza dell\'asola','IMG_ASOLA'),'A5_APPROF':('Una gonna sfoderata, passo per passo','IMG_CICLO'),'A5_INS_QUALITA':('Una confezione di qualità','IMG_AGO_CUCIRINO')}
            for v,(t,im) in T.items(): righe_scene('AP_'+v,v,t,img=IMG(im) if im else None)
        if w=='mappe':
            for a in ['A1','A2','A3','A5','FIN']: mappe.mappa('MAP_'+a,a)
        if w=='fine':
            glossario('GLOSS'); linee('RIPASSO','RIPASSO FINALE','Ripasso, argomento per argomento','RIPASSO_FINALE',fs=38,jingle='repaso'); compiti('COMPITI'); titolo_n('COMPITI_INTRO','Compiti',3.5,'titolo')
            verifica('VER')
        if w=='spiegone':
            pg=[('Il confezionamento industriale',[0,1,2,3],W+'out/MAP_A1.png'),('Punti di cucitura e cuciture',[4,5,6,7],W+'out/MAP_A2.png'),('Macchine da cucire e automazione',[8,9,10],W+'out/MAP_A3.png')]
            spiegone('SPIEGONE',pages=pg)
