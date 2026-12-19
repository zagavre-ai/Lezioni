# -*- coding: utf-8 -*-
TITOLO="Il mondo del lavoro"
MATERIA="Psicologia"
ARGS=["Il lavoro: definizione e tipologie","La rivoluzione industriale e la divisione del lavoro","I modelli produttivi: da Taylor a Toyota","Il lavoro oggi: società postindustriale e Industria 5.0"]
ARGS_TITOLO=["Definizione e tipologie di lavoro","La rivoluzione industriale e la divisione del lavoro","I modelli produttivi: da Taylor a Toyota","Il lavoro oggi"]
# carte (testo identico alle slide del prof; refusi corretti: «covid-19» -> «Covid-19»)
S2=["Il concetto di lavoro: è una realtà che cambia nel tempo ed è studiata da molte discipline, tra cui la storia, la filosofia e l’economia.",
"Attività solo umana: è un’azione intenzionale per produrre beni o servizi adatti a soddisfare bisogni.",
"La differenza con gli animali: gli animali usano ciò che offre la natura, mentre l’uomo produce da sé i propri mezzi di sostentamento fin dalla nascita dell’agricoltura.",
"Il pensiero di Karl Marx: l’uomo realizza la propria natura e si distingue dagli animali solo quando inizia a lavorare per sopravvivere e scambiare prodotti."]
S3=["Lavoro manuale: richiede principalmente l’uso di energie e abilità fisiche.",
"Lavoro intellettuale: si basa soprattutto sull’impiego delle facoltà mentali.",
"Mestiere: è un’attività lavorativa perlopiù manuale, che si impara con la pratica e il tirocinio.",
"Professione: è un’attività lavorativa intellettuale; quando non dipende da un capo viene definita “libera” professione.",
"Autonomo o dipendente: il lavoro autonomo si svolge senza vincoli di subordinazione, mentre il lavoro dipendente si compie sotto la direzione di un datore di lavoro."]
S4=["Dalla bottega alla fabbrica: prima della rivoluzione industriale il lavoro era agricolo o artigianale; con la nascita delle fabbriche si diffonde l’uso delle macchine, aumenta la produzione e cresce il numero di operai.",
"L’analisi di Adam Smith: è il primo a teorizzare la divisione del lavoro; frammentare la produzione in operazioni semplici permette di aumentare la produttività, come dimostra il suo famoso esempio della fabbrica di spilli.",
"La critica di Karl Marx: denuncia gli effetti negativi della frammentazione; il lavoro diventa ripetitivo e provoca l’alienazione dell’operaio, che perde la visione dell’intero processo e la propria creatività."]
S5=["Il taylorismo (organizzazione scientifica): Frederick Taylor propone di separare il lavoro manuale da quello intellettuale; i dirigenti pianificano le azioni migliori, mentre gli operai devono solo eseguirle cronometrando i tempi.",
"Il fordismo e la catena di montaggio: Henry Ford applica le idee di Taylor introducendo la catena di montaggio; l’oggetto si muove su un nastro trasportatore e l’operaio compie sempre lo stesso gesto ripetitivo, portando alla produzione di massa standardizzata.",
"I limiti dei modelli: questi sistemi tolgono stimoli ai lavoratori, causano monotonia e creano tensioni tra operai e imprenditori."]
S6=["Il modello Renault (automazione): introduce i robot nelle fabbriche per svolgere i compiti più meccanici e ripetitivi, cambiando la figura dell’operaio che diventa un controllore e programmatore dei macchinari.",
"Il modello Toyota (azzeramento degli sprechi): inventa il sistema just in time; si produce solo ciò che richiede il mercato per eliminare i costi di magazzino, puntando sulla qualità e sulla collaborazione di tutto il personale per correggere subito gli errori."]
S7=["La società postindustriale: oggi la maggior parte dei lavoratori è impiegata nel settore dei servizi (terziario) e non più nelle fabbriche.",
"La digitalizzazione delle aziende: i documenti cartacei diventano digitali e i processi interni sfruttano la tecnologia per essere più efficienti.",
"Lo smart working: è una modalità flessibile di lavoro che si è diffusa soprattutto dopo la pandemia di Covid-19; permette di lavorare fuori dalla sede aziendale gestendo meglio i propri tempi."]
S8=["Il programma Digital Europe: l’Unione Europea stanzia fondi per guidare la trasformazione digitale introducendo l’intelligenza artificiale e la sicurezza informatica.",
"Industria 5.0: va oltre la tecnologia e si basa su tre pilastri: sostenibilità (tecnologie non inquinanti), centralità dell’uomo (le macchine fanno i lavori pesanti e l’uomo fa i compiti creativi) e resilienza (capacità di superare le crisi)."]
S9=["L’Agenda 2030 dell’ONU: programma globale che prevede 17 obiettivi per il futuro; gli obiettivi 8, 9 e 12 parlano di lavoro sostenibile, capace di garantire occupazione senza danneggiare l’ambiente.",
"L’economia circolare: modello economico che punta a ridurre drasticamente gli sprechi e i rifiuti immettendo nuovamente gli scarti nel ciclo produttivo attraverso le 4 “R”: riduzione, riutilizzo, riciclo e recupero."]
N_A2=["La rivoluzione industriale: avviata nella seconda metà del Settecento, in Gran Bretagna."]
N_A3=["Il Novecento: l’organizzazione del lavoro adotta teorie scientifiche e modelli produttivi rigidi, per massimizzare l’efficienza."]
N_A4=["Attenzione ai cambiamenti, attenzione alle frustrazioni del lavoro che adesso non esistono più, magari.","Una lezione a metà tra psicologia ed educazione civica."]
# schermate: (titolo slide, etichetta, carte, [parole chiave], t0, t1, [(indice carta, t_acc, t_spegni)])
KW_S2a=["lavoro","attività intenzionale","beni o servizi","bisogni"]
SCREENS={
'A1':[("Introduzione e definizione di lavoro",S2[0:2],["lavoro","attività solo umana","beni o servizi","bisogni"],62.8,137.4,[(0,62.8,92.8),(1,92.8,137.4)]),
      ("Introduzione e definizione di lavoro",S2[2:4],["agricoltura","Karl Marx","produrre i propri mezzi"],137.4,279.9,[(0,137.4,188.0),(1,188.0,279.9)]),
      ("Tipologie di lavoro, mestiere e professione",S3[0:3],["lavoro manuale","lavoro intellettuale","mestiere","tirocinio"],279.9,384.0,[(0,302.2,311.4),(1,311.4,373.2),(2,373.2,384.0)]),
      ("Tipologie di lavoro, mestiere e professione",S3[3:5],["professione","libera professione","lavoro autonomo","lavoro dipendente"],384.0,496.6,[(0,384.0,430.1),(1,430.1,496.6)])],
'A2':[("La rivoluzione industriale e la divisione del lavoro",N_A2,["rivoluzione industriale","Gran Bretagna","Settecento"],496.7,537.3,[(0,496.7,537.3)]),
      ("La rivoluzione industriale e la divisione del lavoro",S4,["fabbrica","divisione del lavoro","Adam Smith","Karl Marx"],537.3,682.8,[(0,537.3,565.6),(1,565.6,599.1),(2,599.1,682.8)])],
'A3':[("I modelli di Taylor e Ford",N_A3,["Novecento","Stati Uniti","efficienza"],684.5,704.8,[(0,684.5,704.8)]),
      ("I modelli di Taylor e Ford",S5[0:2],["taylorismo","fordismo","catena di montaggio","cronometro"],704.8,867.9,[(0,704.8,767.9),(1,767.9,867.9)]),
      ("I modelli di Taylor e Ford",S5[1:3],["produzione di massa","monotonia","tensioni"],867.9,902.6,[(1,867.9,902.6)]),
      ("L’evoluzione nei modelli produttivi (Renault e Toyota)",S6,["automazione","robot","just in time","qualità"],902.6,1054.0,[(0,904.6,974.2),(1,974.2,1054.0)])],
'A4':[("Il lavoro oggi (società postindustriale e digitale)",S7,["terziario","digitalizzazione","smart working"],1055.9,1230.6,[(0,1060.5,1104.7),(1,1104.7,1117.2),(2,1117.2,1230.6)]),
      ("L’Industria 5.0 e le nuove sfide",S8,["Digital Europe","sostenibilità","centralità dell’uomo","resilienza"],1230.6,1353.0,[(0,1245.5,1265.2),(1,1265.2,1353.0)]),
      ("Ecologia ed economia circolare",N_A4,["ecologia","economia circolare"],1353.0,1398.1,[(0,1356.8,1383.2),(1,1383.2,1398.1)]),
      ("Ecologia ed economia circolare",S9,["Agenda 2030","ONU: Organizzazione delle Nazioni Unite","economia circolare","4 R"],1398.1,1535.0,[(0,1398.1,1453.4),(1,1453.4,1535.0)])]}
PIECES={'INTRO':(0.7,62.1),'A1':(62.8,496.3),'A2':(496.7,682.5),'A3':(684.5,1053.7),'A4':(1055.9,1534.3)}
QUIZ={
1:[("Che cosa distingue il lavoro umano da quello degli animali?","È un’attività intenzionale volta a produrre beni o servizi",["Si svolge sempre all’aria aperta","Non richiede mai facoltà mentali","Serve solo al consumo immediato"]),
 ("Che cos’è un mestiere?","Un’attività perlopiù manuale che si impara con la pratica e il tirocinio",["Un’attività intellettuale che richiede un esame di Stato","Un lavoro svolto sempre sotto un capo","Un’attività senza alcuna pratica"]),
 ("Quando una professione viene definita «libera»?","Quando non dipende da un capo",["Quando è svolta solo all’aperto","Quando è manuale","Quando non richiede studi"]),
 ("Che cosa caratterizza il lavoro dipendente?","Si compie sotto la direzione di un datore di lavoro",["Si svolge senza vincoli di subordinazione","Non prevede mai una retribuzione","Si basa solo sul rischio d’impresa"]),
 ("Che cosa hanno iniziato a fare gli esseri umani con la nascita dell’agricoltura?","Produrre da sé i propri mezzi di sostentamento",["Consumare solo ciò che offre l’ambiente","Smettere di creare riserve","Dipendere di più dal clima"])],
2:[("Dove e quando comincia la rivoluzione industriale?","In Gran Bretagna, nella seconda metà del Settecento",["Negli Stati Uniti, all’inizio del Novecento","In Giappone, a metà Ottocento","In Francia, nel Seicento"]),
 ("Che cosa teorizza Adam Smith?","La divisione del lavoro, che aumenta la produttività",["La catena di montaggio","Il just in time","L’alienazione dell’operaio"]),
 ("Quale esempio famoso usa Adam Smith?","La fabbrica di spilli",["La catena di montaggio delle automobili","La bottega del fabbro","Il telaio tessile"]),
 ("Che cosa denuncia Karl Marx a proposito del lavoro di fabbrica?","Il lavoro ripetitivo provoca l’alienazione dell’operaio",["Il lavoro di fabbrica è troppo poco ripetitivo","Le macchine aumentano la creatività","La produttività è troppo bassa"]),
 ("Che cosa cambia con la rivoluzione industriale?","Si passa dal lavoro agricolo o artigianale al lavoro di fabbrica con le macchine",["Si torna al lavoro agricolo","Spariscono le fabbriche","Diminuisce il numero di operai"])],
3:[("Che cosa propone Frederick Taylor?","Di separare il lavoro manuale da quello intellettuale",["Di eliminare le macchine","Di produrre solo su richiesta","Di far lavorare tutti da casa"]),
 ("Che cosa introduce Henry Ford?","La catena di montaggio",["Il just in time","Lo smart working","I robot industriali"]),
 ("Quale limite hanno il taylorismo e il fordismo?","Tolgono stimoli ai lavoratori e causano monotonia",["Non permettono la produzione di massa","Aumentano troppo la creatività","Eliminano ogni tensione in fabbrica"]),
 ("Che cosa introduce il modello Renault?","I robot nelle fabbriche per i compiti più meccanici e ripetitivi",["La catena di montaggio","Il cronometro","Lo smart working"]),
 ("In che cosa consiste il just in time del modello Toyota?","Si produce solo ciò che richiede il mercato",["Si produce il più possibile","Si lavora solo di notte","Si eliminano i controlli di qualità"])],
4:[("In quale settore lavora oggi la maggior parte dei lavoratori nella società postindustriale?","Nel settore dei servizi (terziario)",["Nell’agricoltura","Nelle grandi fabbriche","Nell’artigianato"]),
 ("Che cos’è lo smart working?","Una modalità flessibile di lavoro, anche fuori dalla sede aziendale",["Un lavoro svolto solo in fabbrica","Un lavoro senza alcuna tecnologia","Un lavoro con orari rigidi in sede"]),
 ("Quali sono i tre pilastri dell’Industria 5.0?","Sostenibilità, centralità dell’uomo e resilienza",["Velocità, profitto e standardizzazione","Cronometro, catena e magazzino","Terziario, agricoltura e artigianato"]),
 ("Che cosa significa resilienza?","Capacità di superare le crisi",["Capacità di produrre di più","Capacità di lavorare da casa","Capacità di ridurre i rifiuti"]),
 ("Quali sono le quattro R dell’economia circolare?","Riduzione, riutilizzo, riciclo e recupero",["Ricerca, rete, ritmo e ricavo","Rifiuto, rottura, rinvio e rimborso","Rivoluzione, regola, ruolo e ricambio"])]}
# glossario (termine, definizione) in 3 pagine
GLOSS=[[("Lavoro","attività intenzionale, solo umana, per produrre beni o servizi"),("Mestiere","attività perlopiù manuale, che si impara con la pratica e il tirocinio"),("Professione","attività intellettuale; se non dipende da un capo è una libera professione"),("Lavoro autonomo","senza vincoli di subordinazione"),("Lavoro dipendente","sotto la direzione di un datore di lavoro")],
 [("Divisione del lavoro","la produzione è frammentata in operazioni semplici"),("Alienazione","l’operaio perde la visione dell’insieme e la propria creatività"),("Taylorismo","organizzazione scientifica del lavoro"),("Fordismo","catena di montaggio")],
 [("Just in time","si produce solo ciò che richiede il mercato"),("Terziario","il settore dei servizi"),("Smart working","lavoro flessibile, anche fuori dalla sede aziendale"),("Economia circolare","gli scarti rientrano nel ciclo produttivo")]]
GLOSS_VOICE_SPLIT=["Glossario","Divisione del lavoro","Just in time"]
RIPASSO=["Il lavoro è un’attività umana intenzionale, che può essere manuale o intellettuale, autonoma o dipendente.","Con la rivoluzione industriale nascono la fabbrica e la divisione del lavoro, sostenuta da Adam Smith e criticata da Karl Marx.","Dal taylorismo e dal fordismo fino all’automazione di Renault e al just in time di Toyota.","Oggi il lavoro è digitale e dei servizi, e guarda all’Industria 5.0 e all’economia circolare."]
PILLOLE={1:["Il lavoro è un’attività intenzionale, solo umana, per produrre beni o servizi","Per Karl Marx l’uomo realizza la propria natura lavorando","Il lavoro può essere manuale o intellettuale","Il mestiere si impara con la pratica; la professione richiede studi","Autonomo: senza subordinazione. Dipendente: sotto un datore di lavoro"],
2:["Prima: lavoro agricolo o artigianale","Poi: fabbriche, macchine, più produzione","Adam Smith: la divisione del lavoro aumenta la produttività","Karl Marx: il lavoro ripetitivo porta all’alienazione","L’operaio perde la visione dell’insieme e la creatività"],
3:["Taylor: il lavoro manuale è separato da quello intellettuale","Ford: catena di montaggio e produzione di massa","Limiti: monotonia e tensioni tra operai e imprenditori","Renault: i robot; l’operaio controlla e programma","Toyota: just in time, si produce solo ciò che il mercato richiede"],
4:["Società postindustriale: prevale il settore dei servizi, il terziario","Digitalizzazione e smart working: lavoro flessibile","Industria 5.0: sostenibilità, centralità dell’uomo, resilienza","Agenda 2030 dell’ONU (Organizzazione delle Nazioni Unite): obiettivi 8, 9 e 12","Economia circolare: le 4 R, riduzione, riutilizzo, riciclo, recupero"]}
COMPITI=["Che cosa si intende per lavoro come attività esclusivamente umana, qual è il pensiero di Karl Marx al riguardo e quali sono le principali distinzioni tra lavoro manuale, lavoro intellettuale, mestiere, professione, lavoro autonomo e lavoro dipendente?",
"In che modo la rivoluzione industriale trasformò il lavoro dalla bottega alla fabbrica e quali furono le posizioni opposte di Adam Smith e Karl Marx riguardo alla divisione del lavoro e ai suoi effetti sugli operai?",
"Quali sono le caratteristiche e i limiti dell’organizzazione scientifica del lavoro di Taylor e della catena di montaggio di Ford, e come si evolvettero successivamente i modelli produttivi con le innovazioni introdotte da Renault e Toyota?",
"Quali sono i tratti distintivi del lavoro nella società postindustriale e digitale (incluso lo smart working), quali sono i tre pilastri dell’Industria 5.0 e in che modo l’economia circolare e l’Agenda 2030 promuovono un modello produttivo sostenibile?"]
