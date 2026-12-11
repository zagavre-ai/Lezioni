import sys,re; sys.path.insert(0,'/tmp/w/build')
from runner import *
def Lx(x,s,i=0,bu=0,c=0): return dict(x=x,s=s,i=i,bu=bu,c=c)
def nd(id,k,x,w,lines,y=None,below=None,gap=50,t='b',cols=None): return dict(id=id,k=k,x=x,w=w,lines=lines,y=y,below=below,gap=gap,t=t,cols=cols)
MAPS={}
# --- MAPPA 1
l=Lx
MAPS['M1']=dict(k='MAPPA · FIBRE TESSILI E CLASSIFICAZIONE',nodes=[
 nd('r','pesca',560,800,[l('FIBRE TESSILI E CLASSIFICAZIONE',0)],y=100,t='r'),
 nd('h1','paglierino',60,520,[l('FIBRE TESSILI',1)],below='r',gap=55,t='h'),
 nd('h2','paglierino',700,520,[l('CLASSIFICAZIONE PER ORIGINE',2)],below='r',gap=55,t='h'),
 nd('h3','paglierino',1340,520,[l('TECNOFIBRE (MAN-MADE)',5)],below='r',gap=55,t='h'),
 nd('b1','celeste',60,520,[l('Sostanze filamentose o fusiformi con caratteristiche che consentono:',1),l('filatura',1,1,1),l('tessitura',1,1,1)],below='h1',gap=40),
 nd('b2','menta',700,520,[l('<b>Fibre naturali</b>',2),l('Animali',2,0,1),l('lana',2,1,1),l('peli animali',2,1,1),l('seta',2,1,1),l('Vegetali',3,0,1),l('cotone',3,1,1),l('lino',3,1,1),l('canapa',3,1,1),l('sisal',3,1,1),l('cocco',3,1,1),l('Minerali',4,0,1),l('amianto (oggi non utilizzato)',4,1,1)],below='h2',gap=40),
 nd('b3','menta',1340,520,[l('<b>Artificiali</b>',5),l('Viscosa',5,1,1),l('Acetato',5,1,1),l('Fibre proteiche',5,1,1),l('Fibra di vetro',5,1,1),l('<b>Sintetiche</b>',6),l('Poliestere',6,1,1),l('Poliammidi',6,1,1),l('Acrilico',6,1,1),l('Poliuretano',6,1,1)],below='h3',gap=40)],
 edges=[('r','h1'),('r','h2'),('r','h3'),('h1','b1'),('h2','b2'),('h3','b3')])
MAPS['M2']=dict(k='MAPPA · STRUTTURA CHIMICA DELLE FIBRE',nodes=[
 nd('r','pesca',560,800,[l('STRUTTURA CHIMICA DELLE FIBRE',0)],y=400,t='r'),
 nd('h1','paglierino',40,520,[l('NATURA POLIMERICA',1)],y=540,t='h'),
 nd('h2','paglierino',680,560,[l('TIPI DI POLIMERI',2)],y=540,t='h'),
 nd('h3','paglierino',1340,540,[l('STRUTTURA MOLECOLARE',3)],y=540,t='h'),
 nd('b1','celeste',40,520,[l('Le fibre sono costituite da:',1),l('macromolecole',1,1,1),l('monomeri',1,1,1),l('legami covalenti',1,1,1)],below='h1',gap=40),
 nd('b2','menta',680,560,[l('Omopolimeri',2),l('un solo tipo di monomero',2,1,1),l('Copolimeri',2),l('più monomeri diversi',2,1,1),l('casuali',2,1,1),l('a blocchi',2,1,1),l('innestati',2,1,1)],below='h2',gap=40),
 nd('b3','lilla',1340,540,[l('Polimeri lineari',3,0,1),l('Polimeri ramificati',3,0,1),l('Polimeri reticolati (tridimensionali)',3,0,1)],below='h3',gap=40),
 nd('h4','paglierino',380,540,[l('ORIENTAMENTO MOLECOLARE',4)],y=95,t='h'),
 nd('b4','menta',140,860,[l('Lino → molecole parallele, elevata resistenza',4,0,1),l('Cotone → struttura elicoidale, maggiore elasticità',4,0,1)],below='h4',gap=30),
 nd('h5','paglierino',1280,520,[l('ZONE DELLA FIBRA',5)],y=95,t='h'),
 nd('b5','lilla',1060,780,[l('<b>Zone cristalline</b>',5,0,0,0),l('tenacità',5,1,1,0),l('rigidità',5,1,1,0),l('stabilità chimica',5,1,1,0),l('<b>Zone amorfe</b>',5,0,0,1),l('elasticità',5,1,1,1),l('flessibilità',5,1,1,1),l('tingibilità',5,1,1,1)],below='h5',gap=30,cols=2)],
 edges=[('h4','b4'),('b4','r'),('h5','b5'),('b5','r'),('r','h1'),('r','h2'),('r','h3'),('h1','b1'),('h2','b2'),('h3','b3')])
MAPS['M3']=dict(k='MAPPA · PROPRIETÀ DELLE FIBRE TESSILI',nodes=[
 nd('r','pesca',380,860,[l('PROPRIETÀ DELLE FIBRE TESSILI',0)],y=420,t='r'),
 nd('h1','paglierino',40,560,[l('CARATTERI MORFOLOGICO-ORGANOLETTICI',1)],y=540,t='h'),
 nd('h2','paglierino',680,540,[l('CARATTERI FISICO-MECCANICI',2)],y=540,t='h'),
 nd('h3','paglierino',1260,600,[l('CARATTERI CHIMICI',3)],y=540,t='h'),
 nd('b1','celeste',40,560,[l(x,1,0,1) for x in ['Lunghezza','Finezza','Lucentezza','Mano','Morbidezza','Voluminosità']],below='h1',gap=30),
 nd('b2','menta',680,540,[l(x,2,0,1) for x in ['Igroscopicità','Stabilità termica','Comportamento alla combustione','Tenacità','Elasticità','Resilienza','Coibenza','Feltrabilità']],below='h2',gap=30),
 nd('b3','lilla',1260,600,[l(x,3,0,1) for x in ['Resistenza ad acidi','Resistenza a basi','Resistenza ai solventi','Reattività ai trattamenti chimici']],below='h3',gap=36),
 nd('h4','paglierino',1100,520,[l('CARATTERI FISIOLOGICI',4)],y=100,t='h'),
 nd('b4','menta',1040,640,[l(x,4,0,1) for x in ['Anallergicità','Sensazione di caldo/freddo','Comfort','Vestibilità']],below='h4',gap=30)],
 edges=[('h4','b4'),('b4','r'),('r','h1'),('r','h2'),('r','h3'),('h1','b1'),('h2','b2'),('h3','b3')])
MAPS['M4']=dict(k='MAPPA · ANALISI CHIMICHE ED ETICHETTATURA',nodes=[
 nd('r','pesca',360,1200,[l('ANALISI CHIMICHE ED ETICHETTATURA',0)],y=370,t='r'),
 nd('h1','paglierino',40,560,[l('SAGGI DI IDENTIFICAZIONE',1)],y=500,t='h'),
 nd('h2','paglierino',640,360,[l('ANALISI DELLA LIGNINA',2)],y=500,t='h'),
 nd('h3','paglierino',1040,840,[l('ETICHETTATURA TESSILE',3)],y=500,t='h'),
 nd('b1','celeste',40,560,[l('<b>Soda caustica</b>',1),l('Scioglie le fibre proteiche',1,1,1),l('<b>Acido solforico</b>',1),l('Scioglie quasi tutte le fibre',1,1,1),l('<b>Acido nitrico</b>',1),l('Colora la lana di giallo',1,1,1),l('<b>Reattivo di Schweitzer</b>',1),l('Scioglie seta e fibre vegetali',1,1,1),l('Non scioglie la lana',1,1,1)],below='h1',gap=30),
 nd('b2','menta',640,360,[l('Saggio iodosolforico',2,0,1),l('Fluoroglucina',2,0,1),l('Clor-ioduro di zinco',2,0,1)],below='h2',gap=36),
 nd('b3','lilla',1040,840,[l('<b>Obbligatoria</b>',3,0,0,0),l('Composizione fibrosa',3,1,1,0),l('Produttore o responsabile commerciale',3,1,1,0),l('<b>Tolleranze</b>',4,0,0,0),l('Generalmente tra il 2% e il 5%',4,1,1,0),l('<b>Regole</b>',4,0,0,1),l('Fibre in ordine decrescente di peso',4,1,1,1),l('Percentuali indicate',4,1,1,1),l('Divieto di usare nomi commerciali al posto delle fibre',4,1,1,1)],below='h3',gap=30,cols=2),
 nd('h4','paglierino',380,560,[l('ETICHETTA DI MANUTENZIONE',5)],y=100,t='h'),
 nd('b4','menta',380,560,[l('Lavaggio',5,0,1,0),l('Candeggio',5,0,1,0),l('Asciugatura',5,0,1,1),l('Stiratura',5,0,1,1)],below='h4',gap=24,cols=2),
 nd('h5','paglierino',1060,520,[l('MARCHI DI QUALITÀ',6)],y=100,t='h'),
 nd('b5','menta',1000,760,[l(x,6,0,1) for x in ['Pura Lana Vergine','Misto Lana Vergine','Certificazioni per seta, cotone e lino']],below='h5',gap=24)],
 edges=[('h4','b4'),('b4','r'),('h5','b5'),('b5','r'),('r','h1'),('r','h2'),('r','h3'),('h1','b1'),('h2','b2'),('h3','b3')])
MAPS['MF']=dict(k='MAPPA FINALE · LE FIBRE TESSILI',nodes=[
 nd('r','pesca',560,800,[l('LE FIBRE TESSILI',0)],y=200,t='r'),
 nd('a','celeste',30,340,[l('<b>Classificazione</b>',1),l('Origine: naturali e tecnofibre',1)],y=520),
 nd('b','menta',400,340,[l('<b>Struttura chimica</b>',2),l('Polimeri, zone cristalline e amorfe',2)],y=520),
 nd('c','paglierino',770,340,[l('<b>Proprietà</b>',3),l('Quattro categorie',3)],y=520),
 nd('d','lilla',1140,340,[l('<b>Saggi chimici</b>',4),l('Solubilità e colore',4)],y=520),
 nd('e','pesca',1510,380,[l('<b>Etichettatura</b>',5),l('Composizione obbligatoria',5)],y=520)],
 edges=[('r','a'),('r','b'),('r','c'),('r','d'),('r','e')])
def frasi_wav(wav,n,testi=None):
    d=durata(wav)
    for nb,dm in [(-38,0.3),(-34,0.25),(-30,0.2),(-28,0.15)]:
        r=subprocess.run(['ffmpeg','-hide_banner','-i',wav,'-af',f'silencedetect=n={nb}dB:d={dm}','-f','null','-'],capture_output=True,text=True).stderr
        st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',r)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
        if len(en)<len(st): en.append(d)
        if len(st)==0 or (len(st)==1 and st[0]<0.05 and en[0]>=d-0.05):  # tutto silenzio (segnaposto)
            if len(st)==1:
                L=testi and [len(x) for x in testi] or [1]*n; tot=sum(L); t=0;o=[]
                for l in L: o.append([t,t+d*l/tot]); t+=d*l/tot
                return o
            continue
        ints=[(a,b) for a,b in zip(st,en)]
        lead=ints[0][1] if ints and ints[0][0]<0.05 else 0.0
        fin=ints[-1][0] if ints and ints[-1][1]>=d-0.05 else d
        inn=[(a,b) for a,b in ints if a>lead+0.3 and b<fin-0.1 and not (a<0.05)]
        if len(inn)>=n-1:
            sel=sorted(sorted(inn,key=lambda x:x[0]-x[1])[:n-1])
            mids=[(a+b)/2 for a,b in sel]; bb=[lead]+mids+[fin]
            return [[bb[i],bb[i+1]] for i in range(n)]
    return None
def stima(testi,gap=0.5):
    t=0.3;o=[]
    for s in testi:
        du=max(len(s)/14.0,1.5); o.append([t,t+du]); t+=du+gap
    return o
def fai_mappa(mid,testi,wav,out,hold=4.0):
    T=frasi_wav(wav,len(testi)) if wav and os.path.exists(wav) else None
    if T is None: T=stima(testi)
    dur=T[-1][1]+hold
    m=MAPS[mid]; P=dict(k=m['k'],nodes=m['nodes'],edges=m['edges'],T=T)
    render(W+'/sc/map.html',P,dur,out,audio=[(wav,0,2.0)] if wav and os.path.exists(wav) else [])
    return dur,T
if __name__=='__main__':
    mid=sys.argv[1]; m=MAPS[mid]; ns=max(r['s'] for n in m['nodes'] for r in n['lines'])+1
    T=stima(['x'*40]*ns,0.5); P=dict(k=m['k'],nodes=m['nodes'],edges=m['edges'],T=T)
    render(W+'/sc/map.html',P,0,f'{W}/v/{mid}.png',still=T[-1][1]+1)
