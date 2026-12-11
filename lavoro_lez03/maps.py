import json
def L(*items):
    out=[]
    for i in items:
        if isinstance(i,tuple): out.append(list(i))
        else: out.append(['li',i])
    return out
def node(id,x,y,w,h,col,lines,step,role=None,delay=0): return dict(id=id,x=x,y=y,w=w,h=h,col=col,lines=lines,step=step,role=role,delay=delay)
M={}
# ---- MAPPA 1
M[1]=dict(kicker='MAPPA · ORIGINE, CICLO VITALE E STRUTTURA DELLA SETA',voce='MAP1',nodes=[
 node('C',560,505,800,150,'p',['Origine, ciclo vitale e struttura della seta'],0,'cen'),
 node('hS',80,690,540,64,'y',['Seta'],1,'head'),
 node('bS',80,775,540,250,'m',L('Fibra proteica animale','Prodotta dal Bombyx mori','Il baco si nutre di foglie di gelso (Morus alba)'),1,delay=0.9),
 node('hC',690,690,540,64,'y',['Ciclo vitale'],2,'head'),
 node('bC',690,775,540,180,'c',[['','Uova → Larva → Mute →'],['','Bozzolo → Crisalide → Farfalla']],2,delay=0.9),
 node('hB',1300,690,540,64,'y',['Bozzolo'],3,'head'),
 node('bB',1300,775,540,250,'c',L('Costruito in circa 4 giorni','Filamento continuo lungo 800-1500 m'),3,delay=0.9),
 node('hM',80,125,700,64,'y',['Caratteristiche molecolari'],4,'head'),
 node('bM',80,205,800,230,'m',L('Struttura a fogli pieghettati (β-cheratina)','Carattere anfoterico','Assenza di ponti disolfuro','Elasticità inferiore rispetto alla lana'),4,delay=0.9),
 node('hX',1000,125,700,64,'y',['Composizione chimica'],5,'head'),
 node('bX',1000,205,840,285,'m',[['li','Fibroina (70-80%)'],['sub','Parte fibrosa insolubile'],['li','Sericina (20-28%)'],['sub','Sostanza gommosa'],['sub','Solubile in acqua calda']],5,delay=0.9)],
 edges=[['C','hS'],['hS','bS'],['C','hC'],['hC','bC'],['C','hB'],['hB','bB'],['C','bM'],['bM','hM'],['C','bX'],['bX','hX']])
# ---- MAPPA 2
M[2]=dict(kicker='MAPPA · PROPRIETÀ DELLA SETA',voce='MAP2',nodes=[
 node('C',560,130,800,150,'p',['Proprietà della seta'],0,'cen'),
 node('hE',80,380,560,70,'y',['Proprietà estetiche'],1,'head'),
 node('bE',80,470,560,400,'m',L('Elevata lucentezza','Colore dal bianco-giallastro al bruno','Mano morbida e cascante (seta cotta)','Craquant (fruscio caratteristico)'),1,delay=0.9),
 node('hT',680,380,560,70,'y',['Proprietà tecniche'],2,'head'),
 node('bT',680,470,560,400,'c',L('Finezza: 14-20 µm','Notevole tenacità','Resistenza superiore alla lana','Igroscopicità fino al 30%','Ottima coibenza termica'),2,delay=0.9),
 node('hS',1280,380,560,70,'y',['Sensibilità'],3,'head'),
 node('bS',1280,470,560,300,'l',L('Danni da luce solare','Sensibile agli ossidanti forti','Sensibile alla candeggina'),3,delay=0.9)],
 edges=[['C','hE'],['hE','bE'],['C','hT'],['hT','bT'],['C','hS'],['hS','bS']])
# ---- MAPPA 3
M[3]=dict(kicker='MAPPA · PRODUZIONE INDUSTRIALE E FINISSAGGIO',voce='MAP3',nodes=[
 node('C',560,490,800,145,'p',['Produzione industriale e finissaggio'],0,'cen'),
 node('hT',80,665,540,64,'y',['Trattamenti iniziali'],1,'head'),
 node('bT',80,745,540,285,'c',L('Stufatura','Cernita dei bozzoli','Eliminazione dei bozzoli difettosi'),1,delay=0.9),
 node('hE',690,665,540,64,'y',['Estrazione del filo'],2,'head'),
 node('bE',690,745,540,285,'c',L('Macerazione','Scopinatura','Trattura'),2,delay=0.9),
 node('hK',1300,665,540,64,'y',['Cascami'],3,'head'),
 node('bK',1300,745,540,290,'m',[['li','Strusa, banco, strazza'],['lab','Utilizzati per:'],['li','Schiappe'],['li','Bourette']],3,delay=0.9),
 node('hG',1000,125,700,64,'y',['Sgommatura'],4,'head'),
 node('bG',1000,205,840,275,'m',[['lab','Seta cruda'],['sub','Lavaggio leggero'],['lab','Seta souple'],['sub','Rimozione parziale della sericina'],['lab','Seta cotta'],['sub','Rimozione totale della sericina']],4,delay=0.9),
 node('hA',80,125,700,64,'y',['Carica'],5,'head'),
 node('bA',80,205,800,285,'l',[['li','Recupero del peso perso'],['li','Immersione in sali metallici'],['lab','Rischio'],['li','Devetrificazione'],['li','Fragilità delle fibre']],5,delay=0.9)],
 edges=[['C','hT'],['hT','bT'],['C','hE'],['hE','bE'],['C','hK'],['hK','bK'],['C','bG'],['bG','hG'],['C','bA'],['bA','hA']])
# ---- MAPPA 4
M[4]=dict(kicker='MAPPA · CLASSIFICAZIONI, ANALISI E MANUTENZIONE',voce='MAP4',nodes=[
 node('C',560,505,800,150,'p',['Classificazioni, analisi e manutenzione'],0,'cen'),
 node('hG',80,690,540,90,'y',['Classificazione geografica'],1,'head'),
 node('bG',80,805,540,230,'m',L('Giapponese','Cinese','Italiana','Indiana'),1,delay=0.9),
 node('hS',690,690,540,90,'y',['Sete selvatiche'],2,'head'),
 node('bS',690,805,540,230,'m',[['lab','Tussah'],['li','Larve non addomesticate'],['li','Fibre più grosse'],['li','Colore brunastro']],2,delay=0.9),
 node('hR',1300,690,540,90,'y',['Varietà rare'],3,'head'),
 node('bR',1300,805,540,230,'m',L('Bisso marino','Seta di ragno'),3,delay=0.9),
 node('hA',1000,125,780,64,'y',['Analisi di identificazione'],4,'head'),
 node('bA',1000,205,840,230,'c',L('Prova alla combustione','Reagenti chimici','Test tintoriali (rosso di rutenio)'),4,delay=0.9),
 node('hM',80,125,700,64,'y',['Manutenzione'],5,'head'),
 node('bM',80,205,860,285,'l',L('Detersivi neutri','Temperatura inferiore a 40 °C','Niente candeggina','Stiratura 100-150 °C','Conservazione lontano da luce e umidità'),5,delay=0.9)],
 edges=[['C','hG'],['hG','bG'],['C','hS'],['hS','bS'],['C','hR'],['hR','bR'],['C','bA'],['bA','hA'],['C','bM'],['bM','hM']])
def top(k,pairs):
    N={n['id']:n for n in M[k]['nodes']}
    for b,h,bh in pairs:
        N[b]['y']=125; N[b]['h']=bh; N[h]['y']=125+bh+14; N[h]['h']=64
    M[k]['edges']=[e for e in M[k]['edges'] if not (e[0]=='C' and e[1] in [p[0] for p in pairs]) and not (e[1] in [p[1] for p in pairs] and e[0] in [p[0] for p in pairs])]
    for b,h,bh in pairs: M[k]['edges']+= [['C',h],[h,b]]
top(1,[('bM','hM',230),('bX','hX',265)])
top(3,[('bG','hG',285),('bA','hA',245)])
top(4,[('bA','hA',170),('bM','hM',270)])
for n in M[3]['nodes']:
    if n['id']=='C': n['y']=500; n['h']=140
json.dump(M,open('/home/user/w/b/maps.json','w'),ensure_ascii=False)
print('ok')
