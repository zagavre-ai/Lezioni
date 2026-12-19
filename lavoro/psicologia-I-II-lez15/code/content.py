# contenuti della lezione: solo dal materiale del prof
TITOLO="La ricerca nelle scienze umane: principi e procedure"
ARGS=["Introduzione alla ricerca","Le tecniche dirette: osservazione e inchiesta","Le tecniche indirette e il metodo sperimentale"]
SLIDES={ # pagina pdf: (titolo, kicker, parole chiave)
 2:("Introduzione alla ricerca","01 · Introduzione alla ricerca",["ricerca","metodologia","problema","ipotesi","verifica"]),
 3:("L'origine della ricerca: il problema","01 · Introduzione alla ricerca",["problema","fatti concreti","questioni teoriche","oggetti teorici"]),
 4:("Il percorso della ricerca e la formulazione dell'ipotesi","01 · Introduzione alla ricerca",["ipotesi","guida preliminare","formulazione"]),
 5:("Lo scopo della ricerca e l'oggettività","01 · Introduzione alla ricerca",["verifica empirica","condivisibilità","oggettività","verificabile","ripetibile"]),
 6:("La molteplicità delle prospettive di indagine","02 · Le tecniche dirette",["pluralità di discipline","pluralità di procedure","tecniche dirette","tecniche indirette"]),
 7:("L'osservazione (tecnica diretta)","02 · Le tecniche dirette",["osservazione","ambiente naturale","ambiente artificiale","partecipante","non partecipante"]),
 8:("L'inchiesta: popolazione e campionamento (tecnica diretta)","02 · Le tecniche dirette",["inchiesta","popolazione","campione","campionamento"]),
 9:("Il questionario e l'intervista (tecniche dirette)","02 · Le tecniche dirette",["questionario","domande chiuse","domande aperte","intervista"]),
 10:("Le tecniche indirette: i test e i questionari autodescrittivi","03 · Tecniche indirette e metodo sperimentale",["test","test proiettivi","questionari autodescrittivi","scala di valutazione"]),
 11:("L'esperimento e il metodo sperimentale","03 · Tecniche indirette e metodo sperimentale",["variabile indipendente","variabile dipendente","gruppo sperimentale","gruppo di controllo","doppio cieco"]),
}
# eventi: (secondo nell'originale, pagina, indice card o None)
EV={
'D1a':[(141.4,2,0),(165,2,1),(178,2,2),(194,3,0),(200,3,2),(222,3,3),(350,2,0),(360,2,1),(382,2,2),(410,2,3),(424,3,0),(431,3,1),(450,3,2),(489,3,3)],
'D1b':[(519.2,4,0),(534,5,0),(548,5,2),(679,4,0),(786,4,1),(807,4,2),(846,5,0),(855,5,1),(867,5,2)],
'D2a':[(906.4,6,0),(969,6,1),(985,6,2),(1006,7,0),(1015,7,1),(1036,7,2),(1054,7,3),(1117,8,0),(1151,8,1),(1160,8,2),(1175,9,0),(1191,9,1)],
'D2b':[(1214.8,6,None),(1219,6,0),(1247,6,1),(1254,6,2),(1268,7,0),(1278,7,1),(1295,7,2),(1333,7,3),(1382,8,0),(1393,8,1),(1405,8,2),(1418,9,0),(1450,9,1)],
'D3a':[(1465,10,None),(1477,10,0),(1494,10,1),(1532,10,2),(1572,11,0),(1588,11,1),(1601,11,2),(1620,11,3),(1650,10,None),(1652,10,0),(1666,10,1),(1717,10,2)],
'D3b1':[(1728.1,11,0),(1772,11,1),(1820,11,2),(1871,11,3)],
'D3b2':[(1931,11,'x')],
}
APPROF={ # nome voce: (kicker, titolo, [(marcatore, testo card)])
 'A1_APPROF':("Approfondimento","Dal problema all'oggettività",[
  ("Un esempio di problema","Il processo a Adolf Eichmann (1961) spinge Stanley Milgram a studiare l'influenza dell'autorità sul comportamento morale."),
  ("Il problema è","Problema: una situazione di mancanza, o un fattore critico, che richiede una soluzione."),
  ("Poi c'è l'ipotesi","Ipotesi: un'idea che guida il ricercatore e serve per cominciare."),
  ("Può essere confermata","Confermata o confutata: in entrambi i casi la ricerca produce conoscenza."),
  ("Infine l'oggettività","Oggettiva: verificabile e ripetibile da altri studiosi.")]),
 'A2_APPROF':("Approfondimento","L'osservazione in quattro mosse",[
  ("L'osservazione è il punto","Punto di partenza di ogni ricerca: raccogliere informazioni con i propri occhi o con strumenti di supporto."),
  ("Può avvenire in ambiente naturale","Ambiente naturale: vita quotidiana. Ambiente artificiale: laboratorio con specchi unidirezionali."),
  ("L'osservatore può essere partecipante","Partecipante: si mescola ai soggetti. Non partecipante: non si mescola."),
  ("L'osservazione offre","Vantaggio: grande flessibilità. Svantaggi: pochi soggetti alla volta e comportamento alterato.")]),
 'A3_APPROF':("Approfondimento","Popolazione, campione, strumenti",[
  ("L'inchiesta interpella","Popolazione: insieme di soggetti accomunati da una certa proprietà."),
  ("Quando la popolazione","Campione: gruppo ridotto che riproduce in piccolo la popolazione."),
  ("Per estrarlo","Campionamento: casuale semplice, stratificato (per età o genere) e per quote."),
  ("Gli strumenti sono","Questionario: domande chiuse o aperte. Intervista: colloquio faccia a faccia.")]),
 'A4_APPROF':("Approfondimento","Le tecniche indirette",[
  ("Quando non è possibile","Dati usati come indizi, quando non si può raccogliere dati in modo diretto."),
  ("La principale è il test","Test: strumento standardizzato che misura un tratto mentale o comportamentale."),
  ("Ci sono test di intelligenza","Tipi di test: intelligenza, attitudinali, diagnostici, di personalità."),
  ("Tra i test proiettivi","Test proiettivi: le macchie di inchiostro di Rorschach, da interpretare liberamente."),
  ("Rientrano nelle tecniche","Questionari autodescrittivi: scale di atteggiamento di tipo Likert.")]),
 'A5_APPROF':("Approfondimento","Il metodo sperimentale",[
  ("Il metodo sperimentale è","Lo strumento più rigoroso per stabilire relazioni di causa ed effetto."),
  ("La variabile indipendente","Variabile indipendente: il fattore manipolato dallo sperimentatore."),
  ("La variabile dipendente","Variabile dipendente: il fenomeno di cui si misurano i cambiamenti."),
  ("I soggetti sono divisi","Due gruppi omogenei: sperimentale (manipolato) e di controllo (termine di paragone)."),
  ("Per tutelare","Validità: doppio cieco ed esperimento di copertura.")]),
}
PILL={ # voce: (titolo, [(marcatore, riga)])
 'RIP_T1':("Ripasso rapido: l'introduzione alla ricerca",[("Primo","Ogni ricerca prende avvio da un problema."),("Secondo","I problemi sono fatti concreti o questioni teoriche."),("Terzo","Tre momenti: analisi del problema, ipotesi, verifica."),("Quarto","L'ipotesi è l'idea che guida il ricercatore."),("Quinto","Oggettivo: verificabile e ripetibile da altri.")]),
 'RIP_T2':("Ripasso rapido: le tecniche dirette",[("Primo","Osservazione: ambiente naturale o artificiale, partecipante o non."),("Secondo","Flessibile, ma può alterare il comportamento dei soggetti."),("Terzo","Inchiesta: una popolazione, attraverso un campione."),("Quarto","Campionamento: casuale semplice, stratificato, per quote."),("Quinto","Questionario: domande chiuse o aperte. Intervista: faccia a faccia.")]),
 'RIP_T3':("Ripasso rapido: tecniche indirette e metodo sperimentale",[("Primo","Tecniche indirette: dati usati come indizi; il test è standardizzato."),("Secondo","I questionari autodescrittivi misurano gli atteggiamenti."),("Terzo","Il metodo sperimentale stabilisce relazioni di causa ed effetto."),("Quarto","Variabile indipendente manipolata, dipendente misurata; gruppo di controllo."),("Quinto","Doppio cieco ed esperimento di copertura tutelano la validità.")]),
}
GLOSS=[("Ipotesi","l'idea che guida il ricercatore e che deve essere verificata."),("Oggettività","affermazioni verificabili e ripetibili da altri studiosi."),("Osservazione","raccolta di informazioni sulla realtà con i propri occhi o strumenti di supporto."),("Popolazione","insieme di soggetti accomunati da una certa proprietà."),("Campione","gruppo ridotto che riproduce in piccolo la popolazione."),("Variabile indipendente","il fattore manipolato dallo sperimentatore."),("Variabile dipendente","il fenomeno di cui si misurano i cambiamenti."),("Gruppo di controllo","non subisce variazioni e serve da termine di paragone.")]
RIPFIN=[("Introduzione alla ricerca","Ogni ricerca nasce da un problema, formula un'ipotesi e la verifica con procedure rigorose."),("Osservazione e inchiesta","Osservazione: ambiente naturale o artificiale, partecipante o non partecipante. Inchiesta: popolazione, campione, questionario e intervista."),("Tecniche indirette e esperimento","Test e questionari autodescrittivi. Variabile indipendente e dipendente, gruppo sperimentale e gruppo di controllo.")]
QUIZ={
 1:("Quiz 1 · Introduzione alla ricerca",[
  ("Che cosa è, per la ricerca, un «problema»?","Una situazione di mancanza o un fattore critico che richiede una soluzione","Una domanda a cui nessuno potrà mai rispondere","Un errore commesso dal ricercatore","Una lite tra studiosi di discipline diverse","Ogni indagine nasce sempre da un problema, ovvero da una situazione di «mancanza»."),
  ("Quali sono i tre momenti fondamentali di ogni ricerca?","Analisi del problema, formulazione di un'ipotesi, verifica dell'ipotesi","Raccolta dei fondi, stampa, pubblicazione","Osservazione, premio, archiviazione","Lettura, copiatura, memorizzazione","Tre momenti fondamentali: l'analisi del problema, la formulazione di un'ipotesi e la verifica."),
  ("Nelle scienze umane la ricerca nasce spesso…","da fattori critici che colpiscono i ricercatori, come il processo Eichmann per Milgram","soltanto da emergenze sanitarie come le pandemie","soltanto dalla richiesta di un finanziatore","mai da problemi concreti","La ricerca nasce da fattori critici, come l'esperimento di Milgram stimolato dal processo Eichmann."),
  ("L'ipotesi è…","l'idea che guida il ricercatore, anticipando cosa cercare e in quale direzione procedere","il risultato finale e definitivo della ricerca","l'elenco dei libri consultati","una legge già dimostrata da tutti","L'ipotesi è l'idea che guida il ricercatore."),
  ("Un'affermazione è «oggettiva» quando…","è verificabile e ripetibile da altri studiosi","è definitiva e non si può discutere","è sostenuta da un'autorità","è condivisa da una sola persona","Produrre affermazioni «verificabili e ripetibili» da altri studiosi.")]),
 2:("Quiz 2 · Le tecniche dirette",[
  ("L'osservazione in ambiente artificiale avviene…","in laboratori attrezzati, per esempio con specchi unidirezionali","nei contesti di vita quotidiana","soltanto per iscritto","senza alcun osservatore","Ambiente artificiale: laboratori attrezzati con specchi unidirezionali."),
  ("Che cos'è l'osservazione partecipante?","L'osservatore si mescola ai soggetti condividendone la vita","L'osservatore guarda da lontano senza farsi vedere","L'osservatore fa domande scritte","L'osservatore usa solo strumenti di registrazione","Partecipante: l'osservatore si mescola ai soggetti condividendone la vita."),
  ("Quale svantaggio presenta l'osservazione?","Rischia di alterare il comportamento dei soggetti osservati","Costa sempre troppo","Non permette mai di usare gli occhi","Funziona solo in laboratorio","Non permette di indagare su troppi soggetti e rischia di alterare il comportamento."),
  ("Che cos'è il campione?","Un gruppo ridotto che riproduce in piccolo le caratteristiche della popolazione","L'intera popolazione di riferimento","Il primo soggetto intervistato","L'elenco delle domande","Il campione riproduce in piccolo le caratteristiche dell'intera popolazione."),
  ("L'intervista è…","un colloquio faccia a faccia tra ricercatore e soggetto, strutturato o non strutturato","un elenco scritto di domande a risposta autonoma","un test standardizzato di intelligenza","un esperimento con gruppo di controllo","L'intervista consiste in un colloquio faccia a faccia, strutturata o non strutturata.")]),
 3:("Quiz 3 · Tecniche indirette e metodo sperimentale",[
  ("Che cos'è il test in psicologia?","Uno strumento standardizzato volto a misurare un tratto mentale o comportamentale","Una domanda posta a voce","Un'osservazione in ambiente naturale","Un gruppo di controllo","Il test è uno strumento standardizzato volto a misurare un determinato tratto."),
  ("Quale tra questi è un test proiettivo?","Il test delle macchie di inchiostro di Rorschach","Un test di intelligenza","Un questionario a risposta chiusa","Un'intervista strutturata","Test proiettivi, come il celebre test di Rorschach."),
  ("Che cos'è la variabile indipendente?","Il fattore manipolato dallo sperimentatore","L'effetto misurato alla fine","Il gruppo di controllo","Il campione di soggetti","La variabile indipendente è il fattore manipolato dallo sperimentatore."),
  ("Che funzione ha il gruppo di controllo?","Non subisce variazioni e serve come termine di paragone","Subisce la manipolazione della variabile indipendente","Sceglie le domande dell'esperimento","Raccoglie i dati al posto del ricercatore","Il gruppo di controllo non subisce variazioni e funge da termine di paragone."),
  ("Che cosa evita la tecnica del doppio cieco?","Che i preconcetti di soggetti e ricercatori alterino i risultati","Che l'esperimento duri troppo","Che i soggetti siano troppi","Che si usi il gruppo di controllo","Doppio cieco: né i soggetti né gli sperimentatori sanno chi è nel gruppo sperimentale.")]),
}
COMP_ORD=["Primo compito","Secondo compito","Terzo compito","Quarto compito"]
