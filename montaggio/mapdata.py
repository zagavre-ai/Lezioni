# nodi: id,x,y,w,col,kind(c|h|b),rows[(stile,testo)],cols,m(frase della voce); archi: (da,lato,a,lato,quando_compare_il_nodo)
def N(id,x,y,w,col,kind,rows,m,cols=1): return dict(id=id,x=x,y=y,w=w,col=col,kind=kind,rows=rows,m=m,cols=cols)
M={}
M[1]=dict(q="Come si classifica la ristorazione e quali sono le sue tipologie?",voce='MAPPA_1',nodes=[
 N('c',70,330,760,'pesca','c',[('h','LA RISTORAZIONE: CLASSIFICAZIONE E TIPOLOGIE')],'Al centro'),
 N('a',60,640,520,'paglierino','h',[('h','Motivazioni di consumo')],'le motivazioni di consumo'),
 N('a2',60,730,520,'paglierino','b',[('t','Bisogno primario → lavoratori, studenti'),('t','Bisogno di piacere → socialità ed esperienza')],'il bisogno primario'),
 N('b',640,640,480,'paglierino','h',[('h','Macro-segmenti')],'i macro-segmenti'),
 N('b2',640,730,480,'paglierino','b',[('s','Commerciale'),('b','Clientela libera'),('b','Consumo volontario'),('s','Collettiva'),('b','Comunità definite'),('b','Servizio organizzato')],'La ristorazione commerciale ha'),
 N('d',1180,640,520,'celeste','h',[('h','Legge 287/1991')],'la legge duecentottantasette'),
 N('d2',1180,730,690,'celeste','b',[('t','Cat. 1 → pasti e bevande'),('t','Cat. 2 → bevande e gastronomia'),('t','Cat. 3 → somministrazione + intrattenimento'),('t','Cat. 4 → senza alcolici')],'Categoria uno'),
 N('e',900,130,640,'menta','h',[('h','Ristorazione commerciale')],'Infine la ristorazione commerciale'),
 N('e2',900,216,980,'menta','b',[('t',x) for x in "Tradizionale|Ristoranti|Trattorie|Osterie|Pizzerie|Agriturismi|Bistrot|Neoristorazione|Fast food|Self service|Pub e gastropub|Paninoteche|Kebab e crêperie|Ristoranti a tema|Etnici|Vegetariani|Salutistici|Eatertainment|Servizi moderni|Food delivery|Catering|Banqueting".split('|')],'tradizionale ristoranti',3),
],edges=[('c','b','a','t','a'),('c','b','b','t','b'),('c','b','d','t','d'),('a','b','a2','t','a2'),('b','b','b2','t','b2'),('d','b','d2','t','d2'),('c','t','e','l','e'),('e','b','e2','t','e2')])
M[2]=dict(q="Come funziona la ristorazione collettiva e quali sono i suoi sistemi di produzione?",voce='MAPPA_2',nodes=[
 N('c',480,470,760,'pesca','c',[('h','RISTORAZIONE COLLETTIVA E SISTEMI DI PRODUZIONE')],'Al centro'),
 N('a',60,700,520,'paglierino','h',[('h','Figure chiave')],'le figure chiave'),
 N('a2',60,780,520,'paglierino','b',[('b','Committente'),('b','Fornitore'),('b','Commissionari (utenti)')],'Il committente'),
 N('b',690,700,520,'paglierino','h',[('h','Caratteristiche')],'le caratteristiche'),
 N('b2',690,780,520,'paglierino','b',[('b','Utenza omogenea'),('b','Continuità del servizio'),('b','Sistematicità'),('b','Contratto')],'Utenza omogenea'),
 N('d',1300,700,560,'menta','h',[('h','Ambiti principali')],'gli ambiti principali'),
 N('d2',1300,780,560,'menta','b',[('b','Aziendale'),('b','Scolastica'),('b','Socio-sanitaria'),('b','Comunitaria'),('b','Viaggiante')],'Aziendale scolastica'),
 N('e',60,128,560,'celeste','h',[('h','Temperature critiche')],'le temperature critiche'),
 N('e2',60,208,560,'celeste','b',[('b','Caldo ≥ +65 °C'),('b','Refrigerazione +3 °C'),('b','Surgelazione −18 °C'),('b','Rigenerazione ≈ +80 °C')],'Caldo almeno'),
 N('f',1300,128,560,'menta','h',[('h','Sistemi di produzione')],'i sistemi di produzione'),
 N('f2',1300,208,560,'menta','b',[('s','Legame diretto'),('b','Cook & serve'),('b','Just in time'),('s','Legame differito'),('b','Veicolato'),('b','Cook & hold'),('b','Cook & chill'),('b','Cook & freeze')],'Il legame diretto'),
],edges=[('c','b','a','t','a'),('c','b','b','t','b'),('c','b','d','t','d'),('a','b','a2','t','a2'),('b','b','b2','t','b2'),('d','b','d2','t','d2'),('e2','b','c','t','e2'),('e','b','e2','t','e2'),('c','r','f2','l','f2'),('f','b','f2','t','f2')])
M[3]=dict(q="Che cosa sono catering e banqueting, e come si organizza un evento?",voce='MAPPA_3',nodes=[
 N('c',500,545,900,'pesca','c',[('h','CATERING, BANQUETING ED EVENTI')],'Al centro'),
 N('a',60,690,380,'paglierino','h',[('h','Catering')],'il catering'),
 N('a2',60,766,400,'paglierino','b',[('b','Solo somministrazione di cibo e bevande'),('b','Produzione centralizzata')],'Solo somministrazione'),
 N('b',600,690,420,'menta','h',[('h','Banqueting')],'il banqueting'),
 N('b2',440,766,700,'menta','b',[('b','Cibo + servizi accessori'),('b','Personale'),('b','Attrezzature'),('b','Allestimenti'),('s','Inside banqueting'),('b','Hotel e ristoranti'),('s','Outside banqueting'),('b','Ville, aziende, sedi congressuali')],'Cibo più servizi',2),
 N('d',1300,690,420,'celeste','h',[('h','Apertura attività')],"l'apertura dell'attività"),
 N('d2',1150,766,720,'celeste','b',[('b','Partita IVA'),('b','Registro imprese'),('b','SCIA'),('b','Autorizzazioni ASL'),('b','INPS e INAIL'),('b','Licenza alcolici'),('b','Abilitazione SAB')],'Partita IVA registro',2),
 N('e',1100,128,760,'celeste','h',[('h','Organizzazione evento')],"l'organizzazione dell'evento"),
 N('e2',1100,208,760,'celeste','b',[('s','Fase tecnica'),('b','Contatto · Preventivo · Contratto'),('s','Fase operativa'),('b','Acquisti · Preparazione · Trasporto · Allestimento'),('s','Fase amministrativa'),('b','Controllo costi e ricavi')],'La fase tecnica'),
 N('f',60,128,300,'menta','h',[('h','Buffet')],'il buffet'),
 N('f2',60,208,1000,'menta','b',[('s','Layout: lineare · doppio lineare · free flow · a isola'),('s','Consumo: in piedi · seduti · doppio servizio'),('s','Allestimento: verticalità · movimento · funzionalità')],'Il layout'),
],edges=[('c','b','a','t','a'),('c','b','b','t','b'),('c','b','d','t','d'),('a','b','a2','t','a2'),('b','b','b2','t','b2'),('d','b','d2','t','d2'),('e2','b','c','r','e2'),('e','b','e2','t','e2'),('f2','b','c','l','f2'),('f','b','f2','t','f2')])
M[4]=dict(q="Come cambiano eventi, colazioni e professioni nella ristorazione?",voce='MAPPA_4',nodes=[
 N('c',560,450,800,'pesca','c',[('h','EVENTI, COLAZIONI E NUOVE PROFESSIONI')],'Al centro'),
 N('a',60,640,500,'celeste','h',[('h','Colazioni')],'le colazioni'),
 N('a2',60,722,500,'celeste','b',[('s','Continentale'),('b','Pane'),('b','Burro'),('b','Marmellata'),('b','Salumi'),('b','Formaggi'),('s','Anglosassone'),('b','Bacon'),('b','Uova'),('b','Salsicce'),('b','Pancake'),('b','Waffle')],'La colazione continentale',2),
 N('b',640,640,480,'menta','h',[('h','Eventi')],'gli eventi'),
 N('b2',590,722,800,'menta','b',[('s','Coffee break'),('b','Bevande · pasticceria · salatini · tramezzini'),('s','Brunch'),('b','Tra colazione e pranzo · piatti dolci e salati'),('s','Cocktail party'),('b','Finger food · cocktail · consumo in piedi')],'Il coffee break'),
 N('d',1420,640,440,'paglierino','h',[('h','Nuove professioni')],'le nuove professioni'),
 N('d2',1420,722,440,'paglierino','b',[('b','Banqueting manager'),('b','Event planner'),('b','Wedding planner'),('b','Home chef'),('b','Personal chef')],'Banqueting manager event'),
 N('e',60,128,520,'lilla','h',[('h','Parità di genere')],'la parità di genere'),
 N('e2',60,208,860,'lilla','b',[('b','Certificazione UNI/PdR 125:2022'),('b','Parità salariale'),('b','Lady Chef (FIC)')],'la certificazione'),
 N('f',1240,128,520,'paglierino','h',[('h','Nuovi servizi')],'i nuovi servizi'),
 N('f2',1240,208,620,'paglierino','b',[('b','Food truck'),('b','Show cooking'),('b','Finger food')],'Food truck show'),
],edges=[('c','b','a','t','a'),('c','b','b','t','b'),('c','b','d','t','d'),('a','b','a2','t','a2'),('b','b','b2','t','b2'),('d','b','d2','t','d2'),('e2','b','c','t','e2'),('e','b','e2','t','e2'),('f2','b','c','t','f2'),('f','b','f2','t','f2')])
