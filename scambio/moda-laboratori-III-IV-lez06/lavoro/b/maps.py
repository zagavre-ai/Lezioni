import sys; sys.path.insert(0,'/home/user/w/b')
from story import *
def B(t,b,bul=False): return {'t':t,'b':b,'bul':bul}
MAPS={
1:{'title':'Che cosa si intende per sviluppo taglie e quale funzione svolgono il piano taglie, le aliquote e le linee di start?','voice':'M1_MAPPA',
 'root':{'id':'r','text':'LE TAGLIE (GRADAZIONI)','cls':'pes','x':560,'y':225,'w':800,'b':0},
 'cols':[{'x':40,'w':430,'head':{'id':'h1','text':'DEFINIZIONE','cls':'pag','b':1},'det':{'id':'d1','cls':'pag','lines':[B('Metodo per sviluppare un capo prototipo (radice del piano) in diverse taglie destinate alla vendita.',1)]}},
  {'x':498,'w':430,'head':{'id':'h2','text':'PIANO TAGLIE','cls':'pag','b':2},'det':{'id':'d2','cls':'men','lines':[B('Stabilisce quali misure produrre in base al target.',2),B('Giovane',3,1),B('Prototipo 40/42',3,1),B('Piano 38-46',3,1),B('Adulto',4,1),B('Prototipo 46',4,1),B('Piano 44-50',4,1),B('Robusto',5,1),B('Prototipo 50',5,1),B('Piano 46-54',5,1)]}},
  {'x':956,'w':430,'head':{'id':'h3','text':'VARIAZIONI TECNICHE','cls':'pag','b':6},'det':{'id':'d3','cls':'cel','lines':[B('Scatti → incrementi precisi tra una taglia e l’altra',6,1),B('Semicirconferenze → scarto totale di 4 cm distribuito sui quarti del modello',7,1)]}},
  {'x':1414,'w':430,'head':{'id':'h4','text':'VINCOLI DI EQUILIBRIO','cls':'lil','b':8},'det':{'id':'d4','cls':'lil','lines':[B('Limitare lo sviluppo a poche taglie sopra e sotto il prototipo',8,1),B('Evitare difetti di vestibilità e proporzioni scorrette',8,1)]}}]},
2:{'title':'Descrivi i principali metodi di sviluppo taglie (metodo F, metodo C e metodo P) evidenziandone le differenze.','voice':'M2_MAPPA',
 'root':{'id':'r','text':'SVILUPPO TAGLIE: METODO OPERATIVO','cls':'pes','x':460,'y':225,'w':1000,'b':0},
 'cols':[{'x':60,'w':570,'head':{'id':'h1','text':'GEOMETRIA DELLO SPOSTAMENTO','cls':'pag','b':1},'det':{'id':'d1','cls':'cel','lines':[B('Asse X → larghezze',1,1),B('Asse Y → livelli e altezze',2,1),B('Tutti gli spostamenti devono rispettare il diritto filo',3,1)]}},
  {'x':675,'w':570,'head':{'id':'h2','text':'ELEMENTI CHIAVE','cls':'pag','b':4},'det':{'id':'d2','cls':'pag','lines':[B('Linee di Start',4),B('Assi fissi di riferimento',4,1),B('Punti di intersezione',5),B('Parti della sagoma che vengono spostate',5,1),B('Aliquote',6),B('Quote espresse in millimetri',6,1),B('Permettono di allargare o allungare il modello',6,1)]}},
  {'x':1290,'w':570,'head':{'id':'h3','text':'METODI PRINCIPALI','cls':'pag','b':7},'det':{'id':'d3','cls':'men','lines':[B('Metodo F',7),B('Centro fisso',7,1),B('Si sposta il fianco',7,1),B('Metodo C',8),B('Fianco fisso',8,1),B('Si sposta il centro',8,1),B('Metodo P (Proporzionale)',9),B('Sviluppo equilibrato rispetto alla mezzeria o alla ripresa',9,1)]}}]},
3:{'title':'Che cos’è il piazzamento industriale e quali fattori devono essere considerati per ottenere un buon livello di efficienza e ridurre gli sprechi di tessuto?','voice':'M3_MAPPA',
 'root':{'id':'r','text':'PIAZZAMENTO INDUSTRIALE E CLASSIFICAZIONE DEI TESSUTI','cls':'pes','x':360,'y':225,'w':1200,'b':0,'fs':42},
 'cols':[{'x':20,'w':345,'head':{'id':'h1','text':'OBIETTIVO DEL PIAZZAMENTO','cls':'pag','b':1},'det':{'id':'d1','cls':'cel','lines':[B('Disporre le sagome sul tessuto',1,1),B('Ridurre lo sfrido',1,1),B('Calcolare il consumo reale di tessuto',1,1)]}},
  {'x':385,'w':345,'head':{'id':'h2','text':'EFFICIENZA','cls':'pag','b':2},'det':{'id':'d2','cls':'men','lines':[B('Rapporto tra:',2),B('tessuto utilizzato',2,1),B('tessuto scartato',2,1),B('Calcolato automaticamente dai sistemi CAD',2)]}},
  {'x':750,'w':345,'head':{'id':'h3','text':'VARIABILI CRITICHE','cls':'pag','b':3},'det':{'id':'d3','cls':'pes','lines':[B('Verso del tessuto',3,1),B('Diritto filo',3,1),B('Altezza utile del tessuto',3,1),B('Lunghezza del materasso',3,1)]}},
  {'x':1115,'w':785,'head':{'id':'h4','text':'CLASSI DI TESSUTO','cls':'lil','b':4},'det':{'id':'d4','cls':'lil','cols2':True,'lines':[dict(B('Classe 1',5),c=0),dict(B('Doppio diritto',5,1),c=0),dict(B('Verso indifferente',5,1),c=0),dict(B('Classe 2',6),c=0),dict(B('Diritto e rovescio definiti',6,1),c=0),dict(B('Verso indifferente',6,1),c=0),dict(B('Classe 3',7),c=0),dict(B('Verso semiobbligato',7,1),c=0),dict(B('Classe 4',8),c=1),dict(B('Verso obbligato',8,1),c=1),dict(B('Disegni o pelo',8,1),c=1),dict(B('Classe 5',9),c=1),dict(B('Righe',9,1),c=1),dict(B('Scozzesi',9,1),c=1),dict(B('Stampe piazzate',9,1),c=1)]}}]},
4:{'title':'Come vengono classificati i tessuti e i piazzamenti in base al verso del tessuto e al numero di taglie inserite nel piazzamento?','voice':'M4_MAPPA',
 'root':{'id':'r','text':'TIPOLOGIE E TECNICHE DI PIAZZAMENTO','cls':'pes','x':460,'y':225,'w':1000,'b':0},
 'cols':[{'x':80,'w':780,'head':{'id':'h1','text':'CLASSIFICAZIONE OPERATIVA','cls':'pag','b':1},'det':{'id':'d1','cls':'cel','lines':[B('In base alle sagome',2),B('Combaciata (o baciata)',2,1),B('Non combaciata',2,1),B('In base alle taglie',3),B('Monotaglia',3,1),B('Pluritaglia',3,1)]}},
  {'x':1000,'w':840,'head':{'id':'h2','text':'PROCEDIMENTI DI ESECUZIONE','cls':'pag','b':4},'det':{'id':'d2','cls':'men','lines':[B('A tratto',5),B('Disegno diretto sul tessuto',5,1),B('Economico ma poco preciso',6,1),B('A matrice',7),B('Carta numerata e fotocopie',7,1),B('Consumi costanti',8,1),B('Computerizzato',9),B('Software CAD',9,1),B('Massima precisione',10,1),B('Riduzione dei tempi',10,1),B('Calcolo automatico dell’efficienza',10,1)]}}]}}
def mappa(k,page,final_only=False):
    m=dict(MAPS[k]); vn=m['voice']; b=beats(vn); T=vdur(vn)+0.6+4.2
    hy,dy=(395,525) if k==3 else (345,470)
    for c in m['cols']: c['hy']=hy; c['dy']=dy
    d={'mode':'mappa','dark':False,'label':'MAPPA DELL’ARGOMENTO %d'%k,'map':m,'beats':b,'page':page}
    return scena('K_M%d'%k,d,T,voice=vn,sample=3)
if __name__=='__main__':
    for k in (1,3):
        print(mappa(k,10+k))
