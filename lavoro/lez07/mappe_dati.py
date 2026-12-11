import json
MAT='Chimica applicata e nobilitazione dei materiali per i prodotti della moda'
K='MAPPA'
def S(x): return ['s',x]
def I(x): return ['i',x]
def L(*x): return [I(a) for a in x]
M=[]
# ---------- MAPPA 1
M.append(dict(id=1,kicker='MAPPA · FIBRE SINTETICHE',domanda='Che cosa sono le fibre sintetiche e come si ottengono i polimeri?',nodi=[
 dict(id='c',k='c',col='pesca',x=560,y=450,w=800,h=110,t='POLIMERI E FIBRE SINTETICHE'),
 dict(id='t',k='h',col='pag',x=60,y=170,w=420,h=70,t='TERMINOLOGIA',da='c'),
 dict(id='t2',col='men',x=60,y=290,w=700,t='Le «resine sintetiche» comprendono fibre e materie plastiche',da='t'),
 dict(id='m',k='h',col='pag',x=1090,y=170,w=520,h=70,t='MEZZI OPERATIVI',da='c'),
 dict(id='m2',col='men',x=1090,y=300,w=420,t=L('In blocco','In soluzione','In emulsione','In sospensione'),da='m'),
 dict(id='f',k='h',col='pag',x=60,y=640,w=480,h=70,t='FIBRE SINTETICHE',da='c'),
 dict(id='f2',col='cel',x=60,y=730,w=520,t=L('Compaiono tra anni ’30 e ’40','Derivano da polimeri sintetici ottenuti dal petrolio'),da='f'),
 dict(id='p',k='h',col='pag',x=690,y=640,w=520,h=70,t='POLIMERIZZAZIONE',da='c'),
 dict(id='p2',col='men',x=640,y=730,w=560,t=L('Omopolimerizzazione','Monomeri uguali','Copolimerizzazione','Monomeri diversi'),da='p'),
 dict(id='o',k='h',col='pag',x=1300,y=640,w=560,h=70,t='MODALITÀ DI CONCATENAZIONE',da='c'),
 dict(id='o2',col='lil',x=1250,y=730,w=610,t=[S('Poliaddizione'),I('Nessuna perdita di atomi'),I('Catene di carbonio'),S('Policondensazione'),I('Produzione di sottoprodotti'),I('Presenza di O e N nella catena')],da='o'),
]))
# ---------- MAPPA 2
M.append(dict(id=2,kicker='MAPPA · POLIOLEFINE E POLIVINILICHE',domanda='Quali sono le fibre poliolefiniche e poliviniliche?',nodi=[
 dict(id='c',k='c',col='pesca',x=260,y=160,w=800,h=100,t='POLIOLEFINE E POLIVINILICHE'),
 dict(id='a',k='h',col='pag',x=1160,y=150,w=700,h=70,t='ALCOL POLIVINILICO (KURALON)',da='c',lato=1),
 dict(id='a2',col='lil',x=1160,y=245,w=700,t=L('Idrofilo','Facilmente tingibile','Utilizzato in mischia con cotone e lino'),da='a'),
 dict(id='o',k='h',col='pag',x=60,y=420,w=420,h=56,t='POLIOLEFINE',da='c'),
 dict(id='o2',col='cel',x=60,y=500,w=880,t=dict(cols=[[S('Polietilene (Politene)'),I('Parzialmente cristallino'),I('Inerte'),I('Resistente agli acidi'),S('Polipropilene'),I('Atattico'),I('Sindiotattico'),I('Isotattico (Meraklon, Moplen)')],[S('Caratteristiche'),I('Leggero'),I('Idrorepellente'),I('Molto tenace'),S('Poliisobutilene (Vistanex)'),I('Proprietà elastiche'),I('Isolante elettrico')]]),da='o'),
 dict(id='v',k='h',col='pag',x=970,y=420,w=470,h=56,t='FIBRE POLIVINILICHE',da='c'),
 dict(id='v2',col='men',x=970,y=500,w=470,t=[I('Basate sul radicale vinile (CH₂=CH-)'),S('PVC'),I('Movil'),I('Leavin'),S('Copolimeri'),I('Vinyon'),I('Saran'),I('Vinyon N')],da='v'),
 dict(id='f',k='h',col='pag',x=1470,y=420,w=390,h=56,t='POLIFLUOROETILENE',da='c'),
 dict(id='f2',col='men',x=1470,y=500,w=390,t=[S('(Teflon / Algoflon)'),I('Inerte chimicamente'),I('Ininfiammabile'),I('Resistente da -70°C a +280°C')],da='f'),
]))
# ---------- MAPPA 3
M.append(dict(id=3,kicker='MAPPA · ACRILICHE, POLIESTERI E POLIAMMIDI',domanda='Quali sono le fibre acriliche, i poliesteri e le poliammidi?',nodi=[
 dict(id='c',k='c',col='pesca',x=500,y=150,w=730,h=120,t='ACRILICHE, POLIESTERI E POLIAMMIDI'),
 dict(id='r',k='h',col='pag',x=60,y=150,w=380,h=58,t='ALTRE RESINE',da='c',lato=1),
 dict(id='r2',col='men',x=60,y=230,w=380,t=L('Poliuretaniche','Epossidiche','Policarbonati'),da='r'),
 dict(id='r_',k='h',col='pag',x=1300,y=150,w=380,h=58,t='ARAMMIDI',da='c',lato=1),
 dict(id='r_2',col='lil',x=1210,y=230,w=650,t=[I('Kevlar · Nomex'),S('Proprietà'),I('Resistenza meccanica elevatissima'),I('Ininfiammabilità')],da='r_'),
 dict(id='a',k='h',col='pag',x=60,y=440,w=560,h=56,t='FIBRE ACRILICHE',da='c'),
 dict(id='a2',col='cel',x=60,y=516,w=660,t=[S('Monomero base'),I('Acrilonitrile'),S('Classificazione'),I('Acriliche (>85% acrilonitrile)'),I('Modacriliche (35-85% acrilonitrile)'),S('Proprietà'),I('Simili alla lana'),I('Resistenti agli agenti atmosferici'),I('Solubili in dimetilformammide calda')],da='a'),
 dict(id='e',k='h',col='pag',x=750,y=440,w=500,h=56,t='POLIESTERI (PET)',da='c'),
 dict(id='e2',col='men',x=750,y=516,w=500,t=[S('Produzione'),I('Acido tereftalico'),I('Glicole etilenico'),S('Marchi'),I('Terital · Dacron · Terylene'),S('Caratteristiche'),I('Alta tenacità'),I('Bassa igroscopicità'),I('Pilling'),I('Testurizzazione frequente')],da='e'),
 dict(id='n',k='h',col='pag',x=1280,y=440,w=580,h=56,t='POLIAMMIDI (NYLON)',da='c'),
 dict(id='n2',col='lil',x=1280,y=516,w=580,t=[S('Nylon 6,6'),I('Acido adipico + esametilendiammina'),S('Nylon 6'),I('Da caprolattame'),S('Caratteristiche'),I('Elevata resistenza'),I('Ottima abrasione')],da='n'),
]))
# ---------- MAPPA 4
M.append(dict(id=4,kicker='MAPPA · ANALISI E RICONOSCIMENTO',domanda='Come si analizzano e si riconoscono le fibre sintetiche?',nodi=[
 dict(id='c',k='c',col='pesca',x=260,y=150,w=1400,h=80,t='ANALISI E RICONOSCIMENTO DELLE FIBRE SINTETICHE'),
 dict(id='m',k='h',col='pag',x=60,y=300,w=560,h=56,t='ANALISI MICROSCOPICA',da='c'),
 dict(id='m2',col='cel',x=60,y=376,w=560,t=[S('Acriliche'),I('Fibre spesso ritorte'),I('Puntinature evidenti'),S('Poliesteri'),I('Filamenti molto fini'),I('Gialli con ZnCl₂'),S('Poliammidi'),I('Regolari e sottili'),I('Colore giallo-oro con ZnCl₂')],da='m'),
 dict(id='q',k='h',col='pag',x=650,y=300,w=520,h=56,t='ANALISI QUALITATIVE',da='c'),
 dict(id='q2',col='men',x=650,y=376,w=530,t=[S('Saggio alla fiamma'),I('Fiamma verde-azzurra → presenza di cloro'),S('Saggio acrilonitrile'),I('Precipitato rosso-arancio'),S('Punto di fusione'),I('Nylon 6 → 215°C'),I('Nylon 6,6 → 250°C')],da='q'),
 dict(id='z',k='h',col='pag',x=1210,y=300,w=650,h=56,t='ANALISI QUANTITATIVE',da='c'),
 dict(id='z2',col='lil',x=1210,y=376,w=650,t=[S('(solubilità selettiva)'),S('Dimetilformammide calda'),I('Scioglie acriliche e modacriliche'),S('Acido acetico glaciale'),I('Scioglie poliammidi, acetato e poliuretaniche'),S('Acido solforico 75%'),I('Scioglie fibre cellulosiche e poliammidiche'),S('Solfuro di carbonio + acetone'),I('Scioglie le poliviniliche')],da='z'),
]))
for m in M:
    m['materia']=MAT; m['pagina']=m['id']
json.dump(M,open('mappe.json','w'),ensure_ascii=False,indent=1)
