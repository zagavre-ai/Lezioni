X4=[60,520,980,1440]; W4=420; X2=[60,990]; W2=870
Q={1:"Che cos'è il marketing e perché oggi viene considerato un'attività orientata alla creazione di valore per il cliente?",
2:"Che cos'è il mercato e quali tipi di mercato esistono?",
3:"Come cambiano mercato e consumatore oggi, e che cosa significa responsabilità sociale?",
4:"Spiega in che cosa consiste l'analisi del consumatore facendo riferimento al modello delle 6W.",
5:"Quali sono le principali strategie competitive che un'impresa può adottare per distinguersi dalla concorrenza?",
6:"Qual è la differenza tra marketing strategico e marketing operativo? Illustra anche le 4P del marketing mix.",
7:"Come si è sviluppata nel tempo la Maison Martin Margiela?",
8:"Che cosa si intende per ambiente di marketing e quali sono le principali differenze tra microambiente e macroambiente?",
9:"Che cosa comprende il microambiente e come si misura la forza competitiva?",
10:"Da quali forze è composto il macroambiente?"}
def node(id,k,x,y,w,step,par=None,html=None,items=None,intro=None,outro=None,h=None,cls=None):
    n=dict(id=id,k=k,x=x,y=y,w=w,step=step)
    if par: n['par']=par
    if cls: n['cls']=cls
    if h: n['h']=h
    if items:
        n['items']=items; n['intro']=intro; n['outro']=outro; n['act']=sorted(set([step]+[i[1] for i in items]))
    else: n['html']=html
    return n
def central(txt,x,w,y=184): return node('c','pes',x,y,w,0,html=txt,h=110,cls='c')
def head(i,txt,x,w,step,k='pag',y=336): return node('h%d'%i,k,x,y,w,step,par='c',html=txt,h=100,cls='h')
def det(i,k,x,w,step,y=460,**kw): return node('d%d'%i,k,x,y,w,step,par='h%d'%i,**kw)
def li(txts,step): return [(t,step) for t in txts]
def MAPS():
    m={}
    m[1]=[central('MARKETING: DEFINIZIONE E PRINCIPI',560,800),
     head(1,'Definizione di marketing',X4[0],W4,1),det(1,'cel',X4[0],W4,1,items=li(['creazione del prodotto','determinazione del prezzo','promozione','distribuzione di beni, servizi e idee'],1),intro='Il marketing è il processo di:',outro='Obiettivo: creare relazioni di scambio soddisfacenti.'),
     head(2,'Gestione integrata',X4[1],W4,2),det(2,'men',X4[1],W4,2,items=li(['offrire un prodotto adeguato','a un prezzo accettabile','nel canale idoneo'],2),intro='Il marketing coordina le leve operative per:'),
     head(3,'Centralità del cliente',X4[2],W4,3),det(3,'pag',X4[2],W4,3,html='Il cliente è il punto di riferimento di tutte le decisioni aziendali.'),
     head(4,'Miopia del marketing',X4[3],W4,4,k='lil'),det(4,'lil',X4[3],W4,4,html='Errore strategico: concentrarsi sui beni prodotti invece che sui benefici ricercati dal consumatore.')]
    m[2]=[central('MERCATO: DEFINIZIONI E TIPOLOGIE',560,800),
     head(1,'Definizione di mercato',X4[0],W4,1),det(1,'pag',X4[0],W4,1,html='Insieme degli acquirenti attuali e potenziali accomunati da uno specifico bisogno.'),
     head(2,'Mercato come luogo',X4[1],W4,2),det(2,'men',X4[1],W4,2,html='Spazio fisico o digitale dove avvengono le transazioni commerciali.'),
     head(3,'Mercato come insieme di persone',X4[2],W4,3),det(3,'pag',X4[2],W4,3,html='Aggregato di consumatori con bisogni omogenei → mercato obiettivo.'),
     head(4,'Mercato come settore',X4[3],W4,4,k='lil'),det(4,'lil',X4[3],W4,4,html='Insieme delle aziende che producono e offrono beni o servizi simili.')]
    m[3]=[central('MERCATO GLOBALE, CONSUMATORE ED ETICA',460,1000),
     head(1,'Driver del mercato globale',X4[0],W4,1),det(1,'cel',X4[0],W4,1,items=li(['globalizzazione','tecnologia','aumento della concorrenza','canali e-commerce'],1),intro='Il contesto competitivo è trasformato da:'),
     head(2,'Evoluzione del consumatore',X4[1],W4,2),det(2,'men',X4[1],W4,2,items=li(['confrontano prezzi e prodotti online','aumentano il proprio potere contrattuale'],2),intro='I clienti:'),
     head(3,'Responsabilità sociale',X4[2],W4,3),det(3,'pag',X4[2],W4,3,items=li(['obiettivi economici','tutela della comunità','protezione dell’ambiente','controllo della catena produttiva'],3),intro='Le imprese integrano:'),
     head(4,'Pratiche etiche',X4[3],W4,4,k='lil'),det(4,'lil',X4[3],W4,4,items=li(['controlli di sicurezza chimica','verifiche trasparenti','politiche come il fur free'],4),intro='La sostenibilità si attua tramite:')]
    m[4]=[central('ANALISI DEL CONSUMATORE — MODELLO DELLE 6W',460,1000,y=184),
     node('h1','pag',X2[0],336,W2,1,par='c',html='Principio dell’analisi',h=100,cls='h'),node('d1','cel',X2[0],460,W2,1,par='h1',html='Studia comportamenti, psicologia e azioni dei clienti prima, durante e dopo l’acquisto.'),
     node('h2','pag',X2[1],336,W2,2,par='c',html='Le 6W',h=100,cls='h'),node('d2','men',X2[1],460,W2,2,par='h2',items=[('<b>What</b> → oggetto dell’acquisto, prestazioni, opzioni',2),('<b>Who</b> → profilo dell’acquirente (età, sesso, occupazione, ruolo)',3),('<b>Where</b> → canale fisico o digitale scelto',4),('<b>Why</b> → motivazioni psicologiche, sociali, di prestigio',5),('<b>How</b> → modalità di acquisto (impulsiva, ponderata, promozionale)',6),('<b>When</b> → tempi, orari, giorni dell’acquisto',7)])]
    m[5]=[central('ANALISI DELLA CONCORRENZA E STRATEGIE COMPETITIVE',410,1100),
     node('h1','pag',X2[0],336,W2,1,par='c',html='Fasi dell’analisi',h=100,cls='h'),node('d1','cel',X2[0],460,W2,1,par='h1',items=li(['identificazione dei rivali diretti e indiretti','delimitazione del mercato','scelta della strategia competitiva'],1),intro='Comprende:'),
     node('h2','pag',X2[1],336,W2,2,par='c',html='Strategie competitive',h=100,cls='h'),node('d2','men',X2[1],460,W2,2,par='h2',items=[('<b>Leadership di costo</b> → contenimento costi, controllo uscite, eliminazione sprechi → prezzi bassi',2),('<b>Differenziazione</b> → offerta unica per stile, qualità, prestazioni',3),('<b>Concentrazione</b> (focalizzazione) → risorse indirizzate a una nicchia con esigenze omogenee',4)])]
    m[6]=[central('MARKETING STRATEGICO E OPERATIVO — LEVE DEL MARKETING MIX (4P)',360,1200),
     node('h1','pag',X2[0],336,W2,1,par='c',html='Marketing strategico',h=100,cls='h'),node('d1','cel',X2[0],460,W2,1,par='h1',items=li(['pianificazione di lungo periodo','ricerche di mercato','studio dei competitor','attività di CRM (gestione delle relazioni con i clienti)'],1),intro='Si occupa di:'),
     node('h2','pag',X2[1],336,W2,2,par='c',html='Marketing operativo',h=100,cls='h'),node('d2','men',X2[1],460,W2,2,par='h2',items=[('<b>Prodotto</b> → beni tangibili + servizi accessori',2),('<b>Prezzo</b> → corrispettivo richiesto al consumatore',3),('<b>Distribuzione</b> → attività logistiche e commerciali per rendere accessibile il bene',4),('<b>Promozione</b> → strumenti pubblicitari e comunicativi per stimolare le vendite',5)],intro='Traduce le decisioni strategiche in azioni concrete tramite le 4P:')]
    m[7]=[central('CASO AZIENDALE — MAISON MARTIN MARGIELA',410,1100),
     node('h1','pag',660,330,600,1,par='c',html='Marketing operativo',h=100,cls='h'),
     node('d1','cel',260,470,1400,1,par='h1',items=[('<b>1988</b> → fondazione del marchio (abiti decostruiti, etichette anonime)',1),('<b>1997</b> → introduzione della linea MM6',2),('<b>2000–2002</b> → primo monomarca a Tokyo, ingresso in Borsa, linea uomo, acquisizione da Diesel',3),('<b>2005–2012</b> → linea accessori, design d’interni a Parigi, collaborazione con H&amp;M',4),('<b>2014</b> → John Galliano direttore creativo, il nome cambia in Maison Margiela',5)])]
    m[8]=[central('AMBIENTE DI MARKETING: FATTORI INTERNI ED ESTERNI',410,1100),
     head(1,'Definizione di ambiente',X4[0],W4,1),det(1,'pag',X4[0],W4,1,html='Insieme delle forze controllabili e incontrollabili che influenzano la creazione di valore aziendale.'),
     head(2,'Fattori interni',X4[1],W4,2),det(2,'men',X4[1],W4,2,items=li(['struttura organizzativa','funzioni aziendali (marketing, commerciale, produzione, amministrazione)'],2),intro='Comprendono:'),
     head(3,'Marketing interno',X4[2],W4,3,k='lil'),det(3,'lil',X4[2],W4,3,html='Valorizza le risorse umane comunicando valori e aspettative → migliora il clima organizzativo.'),
     head(4,'Fattori esterni',X4[3],W4,4),det(4,'cel',X4[3],W4,4,items=li(['microambiente','macroambiente'],4),intro='Divisi in:')]
    m[9]=[central('MICROAMBIENTE — MODELLO DELLE 5 FORZE DI PORTER',410,1100),
     head(1,'Valuta',X4[0],W4,1),det(1,'cel',X4[0],W4,1,items=li(['intensità della concorrenza','potere dei fornitori','potere dei clienti','minaccia di nuovi entranti','presenza di beni sostitutivi'],1)),
     head(2,'Figure del microambiente',X4[1],W4,2),det(2,'men',X4[1],W4,2,items=li(['consumatori finali','utilizzatori industriali','fornitori','intermediari commerciali','concorrenti'],2)),
     head(3,'Intermediari',X4[2],W4,3),det(3,'pag',X4[2],W4,3,items=li(['Diretti → grossisti, dettaglianti','Indiretti → agenti, vettori di trasporto'],3)),
     head(4,'Misurazione della forza competitiva',X4[3],W4,4,k='lil',y=336),det(4,'lil',X4[3],W4,4,items=[('Quota di mercato assoluta → % vendite aziendali sul totale del settore',4),('Quota di mercato relativa → rapporto tra fatturato aziendale e quello del concorrente leader',5)])]
    m[10]=[central('MACROAMBIENTE',560,800),
     head(1,'Ambiente sociale e culturale',X4[0],W4,1),det(1,'men',X4[0],W4,1,items=li(['trend demografici','multiculturalità','movimenti di consumerismo e ambientalismo'],1),intro='Analizza:'),
     head(2,'Ambiente tecnologico',X4[1],W4,2),det(2,'cel',X4[1],W4,2,items=li(['nascita di nuovi mercati','accelerazione dell’obsolescenza','investimenti continui in R&amp;S (ricerca e sviluppo)'],2)),
     head(3,'Ambiente economico',X4[2],W4,3),det(3,'pag',X4[2],W4,3,items=li(['reddito disponibile','tasso di disoccupazione → influenza il potere d’acquisto'],3),intro='Condizionato da:'),
     head(4,'Ambiente politico-legislativo',X4[3],W4,4,k='lil'),det(4,'lil',X4[3],W4,4,items=li(['quadro normativo','leggi internazionali','pressioni dei movimenti etici'],4),intro='Riguarda:')]
    return m
