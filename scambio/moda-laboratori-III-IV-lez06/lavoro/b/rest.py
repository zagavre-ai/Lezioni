import sys; sys.path.insert(0,'/home/user/w/b')
from maps import *
def snap(k):
    f=f'{OUT}/snap_M{k}.png'
    if not os.path.exists(f): sh(['ffmpeg','-v','error','-y','-sseof','-1.5','-i',f'{OUT}/K_M{k}.mp4','-frames:v','1',f])
    return f
def cover1(page):
    d={'mode':'cover','dark':False,'title':'Tagli e piazzamento','img':img('IMG_COPERTINA'),'lines':[],'beats':[],'page':page,'teacher':False}
    return scena('K_COVER',d,vdur('A0_BENVENUTO')+0.6+1.4,voice='A0_BENVENUTO',sample=3)
def argomenti(page):
    b=beats('A0_ARGOMENTI')
    d={'mode':'cover','dark':False,'title':'Tagli e piazzamento','img':img('IMG_COPERTINA'),'ly':520,'lines':[L('<b>1</b> · '+TIT[0],1),L('<b>2</b> · '+TIT[1],2),L('<b>3</b> · '+TIT[2],3),L('<b>4</b> · '+TIT[3],4)],'beats':b,'page':page,'teacher':False}
    return scena('K_ARGOMENTI',d,vdur('A0_ARGOMENTI')+0.6+1.8,voice='A0_ARGOMENTI',sample=3)
GL=[('Sviluppo taglie','il metodo che declina un capo prototipo nelle diverse misure necessarie alla vendita'),('Piano taglie','stabilisce quali misure produrre in base al pubblico'),('Prototipo (radice del piano taglie)','la taglia da cui si parte'),('Aliquote','quote di spostamento, espresse in millimetri'),('Linee di start','gli assi di partenza, che non si muovono'),('Diritto filo (DF)','la direzione del filo del tessuto, a cui si fa sempre riferimento'),('Piazzamento','la disposizione delle sagome entro l’altezza utile del tessuto'),('Sfrido','lo scarto di tessuto'),('Verso','la presenza di motivi, contrasti di luce o pelo'),('Materasso','gli strati di tessuto stesi per il taglio'),('Monotaglia e pluritaglia','piazzamento di una sola taglia, oppure di due o più taglie insieme'),('Efficienza','il rapporto tra il tessuto usato per le sagome e lo scarto, in percentuale')]
def glossario(page):
    b=beats('Z_GLOSSARIO'); T=vdur('Z_GLOSSARIO')+0.6+2.5
    lines=[{'t':f'<b>{a}</b>: {c}','b':i+1,'p':i//3} for i,(a,c) in enumerate(GL)]
    d={'mode':'lines','dark':True,'paged':True,'tag':'GLOSSARIO','title':'Le parole della lezione','tsz':70,'tagTop':100,'ly':330,'lines':lines,'lsz':44,'gap':26,'beats':b,'page':page}
    return scena('K_GLOSS',d,T,voice='Z_GLOSSARIO',jingle='repaso',joff=0.0)
def ripasso(page):
    b=beats('Z_RIPASSO'); T=vdur('Z_RIPASSO')+0.6+2.5
    L4=[('<b>1 · Le taglie</b>: il piano taglie stabilisce le misure da produrre in base al pubblico, partendo dal prototipo',1),('<b>2 · Lo sviluppo taglie</b>: le aliquote, in millimetri, spostano i punti rispetto alle linee di start: metodo F, C o P',2),('<b>3 · Il piazzamento industriale</b>: le sagome nell’altezza utile del tessuto per ridurre lo sfrido, secondo verso e diritto filo',3),('<b>4 · Tipologie e tecniche</b>: combaciato o non combaciato, monotaglia o pluritaglia; a tratto, a matrice o computerizzato',4,5)]
    d={'mode':'lines','dark':True,'tag':'RIPASSO FINALE','title':'Argomento per argomento','tsz':70,'tagTop':100,'ly':330,'lines':[L(*x) for x in L4],'lsz':40,'beats':b,'page':page}
    return scena('K_RIPASSO',d,T,voice='Z_RIPASSO',jingle='repaso',joff=0.0)
def mappe4(page):
    b=beats('Z_MAPPE'); T=vdur('Z_MAPPE')+0.6+4.2
    d={'mode':'thumbs','dark':False,'label':'LE MAPPE DELLA LEZIONE','thumbs':[{'img':snap(k),'b':k} for k in (1,2,3,4)],'beats':b,'page':page}
    return scena('K_MAPPE4',d,T,voice='Z_MAPPE',sample=3)
def compiti_intro(page):
    d={'mode':'titolo','dark':True,'tag':'DA SVOLGERE','title':'Compiti','tsz':120,'tagTop':380,'lines':[],'beats':[],'page':page}
    return scena('K_COMPITI_INTRO',d,3.6,jingle='titolo',joff=0.2)
COMP=['Che cosa si intende per sviluppo taglie e quale funzione svolgono il piano taglie, le aliquote e le linee di start?','Descrivi i principali metodi di sviluppo taglie (metodo F, metodo C e metodo P) evidenziandone le differenze.','Che cos’è il piazzamento industriale e quali fattori devono essere considerati per ottenere un buon livello di efficienza e ridurre gli sprechi di tessuto?','Come vengono classificati i tessuti e i piazzamenti in base al verso del tessuto e al numero di taglie inserite nel piazzamento?']
def compiti(page):
    b=beats('Z_COMPITI'); T=vdur('Z_COMPITI')+0.6+3.0
    lines=[{'t':f'<b>{i+1}.</b> {c}','b':2+2*i,'b2':2+2*i} for i,c in enumerate(COMP)]
    lines.append({'t':'Svolgi i compiti qui sotto e premi <b>Consegna</b>: arrivano al docente nel tuo quaderno dei compiti.','b':9,'b2':9})
    d={'mode':'lines','dark':True,'tag':'COMPITI','title':'Lezione «Tagli e piazzamento»','tsz':60,'tagTop':80,'ly':250,'lines':lines,'lsz':38,'gap':16,'beats':b,'page':page}
    return scena('K_COMPITI',d,T,voice='Z_COMPITI')
def ritorno(page):
    f=f'{OUT}/K_RITORNO.mp4'
    d={'mode':'titolo','dark':True,'tag':'','title':'Ora torniamo dalla professoressa','tsz':76,'tagTop':380,'lines':[],'beats':[],'page':page}
    return scena('K_RITORNO',d,vdur('Z_RITORNO')+0.6+1.0,voice='Z_RITORNO')
def spiegone(page):
    b=beats('S_SPIEGONE'); T=vdur('S_SPIEGONE')+0.6+2.5
    sec=[{'b0':1,'tag':'PARTE PRECEDENTE · 1','title':TIT[0],'img':snap(1),'lines':[L('Sviluppo taglie e <b>piano taglie</b>',2),L('Giovane 40/42 · adulto 46 · robusto 50',3,5),L('+2 cm di altezza · 4 cm nelle semicirconferenze',6)]},
         {'b0':7,'tag':'PARTE PRECEDENTE · 2','title':TIT[1],'img':snap(2),'lines':[L('<b>Aliquote</b> in millimetri, <b>linee di start</b>',8),L('Metodo <b>F</b>, metodo <b>C</b>, metodo <b>P</b>',9),L('Scorporo a mano o con il software',10)]},
         {'b0':11,'tag':'PARTE PRECEDENTE · 3','title':TIT[2],'img':snap(3),'lines':[L('Sagome nell’<b>altezza utile</b>, meno <b>sfrido</b>',12),L('Verso: minore, intermedio, maggiore consumo',13),L('Cinque classi · diritto filo (DF)',14)]}]
    d={'mode':'sezioni','dark':False,'label':'RIPASSO DELLA PARTE PRECEDENTE','sections':sec,'beats':b,'page':page}
    return scena('K_SPIEGONE',d,T,voice='S_SPIEGONE',sample=3)
