# Mappe della prof (10), ridisegnate. Ogni passo = una voce MAPn_k (testo parlato) e i riquadri che compaiono.
# col: h=intestazione (None=senza), leaf=testo, b=elenco, c=colore (ce=celeste,pa=paglierino,me=menta,li=lilla,pe=pesca)
M={}
M[9]=dict(q="Che cos'è il sistema moda e quali sono le sue componenti?",
 center="SISTEMA MODA E COMPONENTI FONDAMENTALI",
 extras=[dict(side='R',h="STILE PERSONALE",leaf="Espressione dell'identità individuale che combina marchi e prodotti diversi, oltre le singole mode.",c='li',
   say="Stile personale: espressione dell'identità individuale che combina marchi e prodotti diversi, oltre le singole mode.")],
 cols=[dict(h="STRUTTURA SUDDIVISA IN:",c='ce',b=["Settore della moda → produzione materiale","Servizi per la moda → valore immateriale","Distribuzione → canali di vendita"],
   say="Struttura suddivisa in: settore della moda, produzione materiale; servizi per la moda, valore immateriale; distribuzione, canali di vendita."),
  dict(h="AMBITO DEL SISTEMA MODA",c='pa',leaf="Esteso dall'abbigliamento femminile di fascia alta a:",b=["calzature","pelletteria","accessori","cosmetica","arredo","locali"],
   say="Ambito del sistema moda: esteso dall'abbigliamento femminile di fascia alta a calzature, pelletteria, accessori, cosmetica, arredo e locali."),
  dict(h="CICLO DELLA MODA",c='pe',leaf="Tre fasi:",b=["1. Introduzione → stile per pochi","2. Gradimento → picco di popolarità","3. Declino → sostituzione o scomparsa"],
   say="Ciclo della moda, in tre fasi: prima, introduzione, uno stile per pochi; seconda, gradimento, il picco di popolarità; terza, declino, sostituzione o scomparsa.")],
 csay="Sistema moda e componenti fondamentali.")
M[1]=dict(q="Quali sono i servizi e le associazioni del comparto moda?",
 center="SERVIZI E ASSOCIAZIONI DEL COMPARTO MODA",
 extras=[dict(side='R',h="SERVIZI DEDICATI AL COMPARTO MODA",leaf="Insieme di attività che comprendono:",b=["servizi creativi","comunicazione ed editoria specializzata","gestione clienti","consulenza gestionale"],c='li',
   say="Servizi dedicati al comparto moda: insieme di attività che comprendono servizi creativi, comunicazione ed editoria specializzata, gestione clienti e consulenza gestionale.")],
 cols=[dict(h="CAMERA NAZIONALE DELLA MODA",c='ce',leaf="Istituzione che raggruppa le maison più prestigiose e organizza le sfilate stagionali.",
   say="Camera Nazionale della Moda: istituzione che raggruppa le maison più prestigiose e organizza le sfilate stagionali."),
  dict(h="SISTEMA MODA ITALIA",c='pa',leaf="Associazione tessile che tutela e rappresenta i comparti di tessile, abbigliamento, maglieria e accessori.",
   say="Sistema Moda Italia: associazione tessile che tutela e rappresenta i comparti di tessile, abbigliamento, maglieria e accessori."),
  dict(h="ASSOCIAZIONI SPECIALIZZATE",c='me',b=["Assocalzaturifici → settore calzature","AIMPES (Associazione Pellettieri Italiani) → pelletteria","Assomoda → agenti e distributori"],
   say="Associazioni specializzate: Assocalzaturifici, per il settore calzature; AIMPES, cioè Associazione Pellettieri Italiani, per la pelletteria; Assomoda, per agenti e distributori.")],
 csay="Servizi e associazioni del comparto moda.")
M[3]=dict(q="Che cos'è la creatività tecnologica del Made in Italy?",
 center="MADE IN ITALY E CREATIVITÀ TECNOLOGICA",extras=[],
 cols=[dict(h="VALORI DEL MADE IN ITALY",c='ce',leaf="Patrimonio d'immagine fondato su:",b=["estetica","artigianalità","autenticità territoriale","cultura","varietà"],
   say="Valori del Made in Italy: patrimonio d'immagine fondato su estetica, artigianalità, autenticità territoriale, cultura e varietà."),
  dict(h="CREATIVITÀ TECNOLOGICA",c='pa',leaf="Sintesi tra:",b=["effetto Rinascimento (patrimonio artistico-culturale)","tecnologia delle PMI, cioè piccole e medie imprese (flessibilità e innovazione a costi contenuti)"],
   say="Creatività tecnologica: sintesi tra l'effetto Rinascimento, cioè il patrimonio artistico-culturale, e la tecnologia delle piccole e medie imprese, con flessibilità e innovazione a costi contenuti."),
  dict(h="AMBITI DI COLLABORAZIONE",c='pe',leaf="Integrazione tra industria e creatività nei settori di:",b=["design e modellistica","produzione","distribuzione","comunicazione"],
   say="Ambiti di collaborazione: integrazione tra industria e creatività nei settori di design e modellistica, produzione, distribuzione e comunicazione.")],
 csay="Made in Italy e creatività tecnologica.")
M[2]=dict(q="Com'è fatto il consumatore target dei prodotti italiani?",
 center="CONSUMATORE TARGET",extras=[],
 cols=[dict(h="PROFILO CARATTERIZZATO DA:",c='me',b=["status socio-economico elevato","competenza d'acquisto","curiosità stilistica","disponibilità economica","attenzione al benessere"],
   say="Profilo caratterizzato da: status socio-economico elevato, competenza d'acquisto, curiosità stilistica, disponibilità economica e attenzione al benessere.")],
 csay="Consumatore target.")
M[5]=dict(q="Come si organizzano le aziende e i distretti industriali?",
 center="ORGANIZZAZIONE AZIENDALE E DISTRETTI INDUSTRIALI",extras=[],
 cols=[dict(h="IMPRESA INTEGRATA",c='ce',leaf="Struttura ad insourcing con elevato controllo sulle fasi produttive. Svantaggi: costi alti e rigidità organizzativa.",
   say="Impresa integrata: struttura ad insourcing con elevato controllo sulle fasi produttive. Svantaggi: costi alti e rigidità organizzativa."),
  dict(h="RETE DI IMPRESE E OUTSOURCING",c='pa',leaf="Modello flessibile di PMI (piccole e medie imprese) coordinate da una casa-madre con esternalizzazione delle fasi a basso margine.",
   say="Rete di imprese e outsourcing: modello flessibile di piccole e medie imprese coordinate da una casa-madre, con esternalizzazione delle fasi a basso margine."),
  dict(h="DISTRETTO INDUSTRIALE",c='pe',leaf="Concentrazione geografica circoscritta di PMI (piccole e medie imprese) altamente specializzate e integrate nel territorio.",
   say="Distretto industriale: concentrazione geografica circoscritta di piccole e medie imprese altamente specializzate e integrate nel territorio.")],
 csay="Organizzazione aziendale e distretti industriali.")
M[4]=dict(q="Quali sono i vantaggi industriali del sistema moda?",
 center="VANTAGGI INDUSTRIALI",extras=[],
 cols=[dict(h="IL SISTEMA MODA FAVORISCE:",c='me',b=["attrazione aziendale","sviluppo di competenze","collaborazione con enti di ricerca","diffusione delle informazioni","tutela dell'occupazione artigiana"],
   say="Il sistema moda favorisce: attrazione aziendale, sviluppo di competenze, collaborazione con enti di ricerca, diffusione delle informazioni e tutela dell'occupazione artigiana.")],
 csay="Vantaggi industriali.")
M[6]=dict(q="Chi sono i terzisti e i façonisti, e che cos'è la subfornitura?",
 center="TERZISTI, FAÇONISTI E SUBFORNITURA",
 extras=[dict(side='L',h="CRITERI DI SELEZIONE DEI SUBFORNITORI",leaf="Basati su:",b=["rispetto dei tempi di consegna","qualità del prodotto","prezzo praticato"],c='me',
   say="Criteri di selezione dei subfornitori, basati su rispetto dei tempi di consegna, qualità del prodotto e prezzo praticato."),
  dict(side='R',h="CONTRATTO DI SUBFORNITURA",leaf="Accordo produttivo per realizzare lavorazioni su materie prime o semilavorati secondo le direttive del committente.",c='li',
   say="Contratto di subfornitura: accordo produttivo per realizzare lavorazioni su materie prime o semilavorati secondo le direttive del committente.")],
 cols=[dict(h="TERZISTI",c='ce',leaf="Realizzano il capo finito in autonomia.",say="Terzisti: realizzano il capo finito in autonomia."),
  dict(h="FAÇONISTI",c='pa',leaf="Svolgono lavorazioni accessorie o di finissaggio.",say="Façonisti: svolgono lavorazioni accessorie o di finissaggio."),
  dict(h="TIPOLOGIE DI SUBFORNITURA",c='pe',b=["Lavorazione conto terzi → materiali forniti dal committente","Prodotto su commessa → materiali scelti dal subfornitore"],
   say="Tipologie di subfornitura: lavorazione conto terzi, con materiali forniti dal committente; prodotto su commessa, con materiali scelti dal subfornitore.")],
 csay="Terzisti, façonisti e subfornitura.")
M[8]=dict(q="Che cos'è la filiera del tessile-abbigliamento?",
 center="FILIERA TESSILE-ABBIGLIAMENTO",extras=[],
 cols=[dict(h="CONCETTO DI FILIERA",c='ce',leaf="Percorso coordinato di trasformazione delle materie prime fino alla distribuzione dei prodotti finiti sul mercato.",
   say="Concetto di filiera: percorso coordinato di trasformazione delle materie prime fino alla distribuzione dei prodotti finiti sul mercato."),
  dict(h="SETTORE DELLE FIBRE",c='pa',leaf="Produzione di fibre naturali e chimiche con standard garantiti (es. certificazione Pura Lana Vergine dell'I.W.S., cioè International Wool Secretariat).",
   say="Settore delle fibre: produzione di fibre naturali e chimiche con standard garantiti, per esempio la certificazione Pura Lana Vergine dell'I.W.S., cioè International Wool Secretariat."),
  dict(h="SETTORE TESSILE",c='pe',leaf="Trasformazione delle fibre tramite:",b=["filatura","tessitura ortogonale o a maglia","nobilitazione (candeggio, tintura, finissaggio)"],
   say="Settore tessile: trasformazione delle fibre tramite filatura, tessitura ortogonale o a maglia, e nobilitazione, cioè candeggio, tintura e finissaggio.")],
 csay="Filiera tessile-abbigliamento.")
M[7]=dict(q="Quali sono le tipologie aziendali e i filoni del settore abbigliamento?",
 center="TIPOLOGIE AZIENDALI E SETTORE ABBIGLIAMENTO",extras=[],
 cols=[dict(h="TIPOLOGIE AZIENDALI",c='ce',leaf="L'offerta si articola in:",b=["grandi imprese industriali","catene di distribuzione","case di moda","PMI (piccole e medie imprese)","subfornitori"],
   say="Tipologie aziendali: l'offerta si articola in grandi imprese industriali, catene di distribuzione, case di moda, piccole e medie imprese e subfornitori."),
  dict(h="SETTORE ABBIGLIAMENTO",c='pe',leaf="Trasformazione dei tessuti in abiti nei tre filoni:",b=["uomo","donna","bambino"],
   say="Settore abbigliamento: trasformazione dei tessuti in abiti nei tre filoni, uomo, donna e bambino.")],
 csay="Tipologie aziendali e settore abbigliamento.")
M[10]=dict(q="Che cos'è il fast fashion e come si collocano i modelli di attività delle imprese?",
 center="FAST FASHION",
 extras=[dict(side='R',h="TIMING E FIERE",leaf="Le fiere regolano la scansione temporale delle collezioni, promuovono prodotti e orientano le tendenze.",c='li',
   say="Timing e fiere: le fiere regolano la scansione temporale delle collezioni, promuovono prodotti e orientano le tendenze.")],
 cols=[dict(h=None,c='ce',leaf="Proposta continua di mini-collezioni ad alta rotazione con cicli logistici molto veloci (es. Zara: ciclo operativo in 5 settimane).",
   say="Fast fashion: proposta continua di mini-collezioni ad alta rotazione, con cicli logistici molto veloci; per esempio Zara, con un ciclo operativo di cinque settimane."),
  dict(h="IMPRESE DEL PROGRAMMATO",c='pa',leaf="Produzione su logica pull:",b=["due collezioni stagionali","lead time 3-4 mesi","time to market 9-10 mesi"],
   say="Imprese del programmato: produzione su logica pull, con due collezioni stagionali, lead time di tre, quattro mesi e time to market di nove, dieci mesi."),
  dict(h="PRONTO MODA E SEMIPROGRAMMATO",c='pe',b=["Pronto moda → logica push, time to market 20 giorni - 2 mesi","Semiprogrammato → riassortimenti flash"],
   say="Pronto moda e semiprogrammato: il pronto moda segue una logica push, con time to market da venti giorni a due mesi; il semiprogrammato prevede riassortimenti flash.")],
 csay="Fast fashion.")
# argomento -> mappe
PER_ARG={1:[9,1],2:[3,2],3:[5,4,6],4:[8],5:[7],6:[],7:[10]}
def voci():
    out=[]
    for n,m in M.items():
        out.append({'nome':f'MAP{n}_0','testo':f"{m['q']} {m['csay']}"})
        k=1
        for e in m['extras']: out.append({'nome':f'MAP{n}_{k}','testo':e['say']}); k+=1
        for c in m['cols']: out.append({'nome':f'MAP{n}_{k}','testo':c['say']}); k+=1
    return out
if __name__=='__main__':
    v=voci(); print(len(v)); print(sum(len(x['testo']) for x in v))
