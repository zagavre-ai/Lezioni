# Scene del prof. Tagli: solo rumori e interiezioni isolate (Mm, Hello, So, Um, «Що»). Le parole del prof non si toccano.
# Card = frasi intere del prof (refusi di trascrizione corretti: Wernicke, Broca, esterne).
CUT = [(190.8, 191.6), (592.3, 593.5), (668.2, 669.1), (696.3, 698.2), (1038.0, 1038.9), (1050.6, 1051.6), (1058.0, 1059.0)]
INTRO = (0.7, 39.6)   # sopra la copertina (< 3 min)
T = []
def S(arg, tag, a, b, titolo, cards, acc):
    T.append(dict(arg=arg, tag=tag, a=a, b=b, titolo=titolo, cards=cards, acc=acc))
S(1,'s1',43.9,138.4,"Il linguaggio verbale come specificità umana",
  ["Caratteristica esclusiva: il linguaggio verbale è una prerogativa dell'uomo che lo distingue da tutti gli altri animali.",
   "Basi biologiche: la produzione e la comprensione dei messaggi sono possibili grazie a organi specifici, in particolare la laringe e il cervello.",
   "Definizione di lingua: il linguaggio verbale costituisce la base del sistema di parole che definiamo «lingua»."],
  [(43.9,-1),(46.0,0),(72.0,1),(101.1,2),(115.5,0),(122.5,1),(131.5,2)])
S(1,'s2',140.9,296.9,"Umani e animali: somiglianze e differenze",
  ["Uso di strumenti: non è una prerogativa umana; molte specie animali usano elementi esterni (ramoscelli, pietre, bastoni) per pulirsi, difendersi o procurarsi il cibo.",
   "Intelligenza e pensiero produttivo: i mammiferi sanno risolvere problemi complessi tramite la creatività (es. castori che costruiscono dighe o macachi che lavano le patate).",
   "Il successo evolutivo di Homo sapiens: legato a un cervello non più grande, ma più ricco di connessioni neuronali e biologicamente «programmato» per parlare."],
  [(140.9,-1),(142.9,2),(173.4,0),(182.8,1),(196.6,2),(235.7,0),(261.5,1),(275.4,2)])
S(1,'s3',299.9,347.7,"La laringe",
  ["Dal punto di vista fisiologico, l'evoluzione ci ha dotati di una laringe situata in una posizione più bassa rispetto agli scimpanzé.",
   "Questa conformazione, pur aumentando il rischio di soffocamento, poiché le vie respiratorie e digestive si incrociano, permette una modulazione dei suoni eccezionalmente fine che si stabilizza intorno ai due anni di età."],
  [(299.9,-1),(313.4,0),(334.3,1)])
S(1,'s4',348.2,373.7,"Il linguaggio nel cervello",
  ["All'interno del cervello, la gestione del linguaggio è affidata a due aree specifiche situate nell'emisfero sinistro.",
   "L'area di Broca, responsabile della produzione logica, della grammatica e della sintassi.",
   "L'area di Wernicke, deputata alla comprensione dei significati."],
  [(348.2,0),(355.9,1),(364.9,2)])
S(1,'s5',374.0,394.9,"Le lingue del mondo",
  ["Questo eccezionale apparato biologico supporta la straordinaria varietà delle lingue del mondo, il cui numero oscilla oggi tra le cinquemila e le settemila.",
   "Molte di queste lingue sono parlate da comunità ridotte e rischiano l'estinzione, mentre poche grandi lingue globali come l'inglese o lo spagnolo dominano lo scenario internazionale."],
  [(374.0,0),(383.5,1)])
S(2,'s6',396.7,437.3,"Lingue che convivono",
  ["La coesistenza di più lingue dà origine ai fenomeni del plurilinguismo e del bilinguismo.",
   "Il bilinguismo può essere una scelta culturale precoce, in cui i bambini apprendono contemporaneamente due lingue dai genitori, oppure può essere imposto da circostanze esterne, come accade per le seconde generazioni di immigrati.",
   "In entrambi i casi gli studiosi evidenziano notevoli vantaggi cognitivi e sociali che favoriscono l'apertura mentale e la conservazione delle minoranze linguistiche."],
  [(396.7,0),(412.6,1),(426.9,2)])
S(2,'s7',437.9,477.0,"Le caratteristiche del linguaggio verbale",
  ["I fonemi: i suoni minimi e privi di significato che compongono le parole (es. le lettere «a» e «b»).",
   "I morfemi: le unità minime dotate di significato (es. nella parola «gatti», la radice «gatt-» indica l'animale e la desinenza «-i» indica il plurale).",
   "Le parole e le frasi: combinazioni di morfemi che generano unità di significato più ampie e si uniscono in base a precise regole sintattiche."],
  [(437.9,-1),(449.6,0),(459.5,1),(469.1,2)])
S(2,'s8',478.9,506.5,"Denotazione, connotazione e il ruolo del contesto",
  ["Significato denotativo: il significato oggettivo di una parola, quello che si trova comunemente sul dizionario.",
   "Significato connotativo: sfumature di valore soggettivo, affettivo o culturale collegate a una parola.",
   "Importanza del contesto: elemento fondamentale per interpretare correttamente i messaggi e comprendere il reale significato delle frasi nel linguaggio parlato."],
  [(478.9,0),(489.9,1),(497.2,2)])
S(2,'s9',507.5,538.6,"Competenza linguistica e comunicativa",
  ["Competenza linguistica: capacità di produrre e comprendere frasi corrette dal punto di vista grammaticale.",
   "Competenza comunicativa: capacità di utilizzare il linguaggio in modo appropriato a seconda della situazione sociale e del contesto.",
   "Ambiti di applicazione: il linguaggio viene usato in svariati contesti della vita quotidiana, da quelli informali alle attività umane più complesse (poesia, giurisprudenza, politica)."],
  [(507.5,-1),(514.2,0),(520.2,1),(528.1,2)])
S(3,'s10',539.4,558.6,"Il fenomeno del bilinguismo e plurilinguismo",
  ["Plurilinguismo: condizione di un individuo (detto anche «poliglotta») che parla correttamente tre o più lingue.",
   "Bilinguismo: condizione di chi impara a parlare due lingue contemporaneamente fin dalla prima infanzia."],
  [(539.4,-1),(546.3,0),(553.9,1)])
S(3,'s11',559.0,580.1,"Forme e vantaggi del bilinguismo",
  ["Forme di bilinguismo: può derivare da una scelta culturale (genitori di nazionalità diversa) o essere imposto da circostanze esterne (seconde generazioni di immigrati).",
   "Vantaggi: comporta un arricchimento cognitivo, una maggiore apertura sociale e favorisce la conservazione delle minoranze linguistiche."],
  [(559.0,0),(570.3,1)])
S(4,'s12',582.0,639.7,"Le prime tappe del linguaggio",
  ["Nei primi mesi di vita si osservano le emissioni vocali e i suoni vegetativi, seguiti dalle vocalizzazioni.",
   "Verso i cinque-sei mesi inizia la lallazione, ovvero la ripetizione sistematica di sillabe come «baba» o «gaga».",
   "Tra i dodici e i diciotto mesi fanno la loro comparsa le olofrasi, ossia parole singole che esprimono il significato di un'intera frase."],
  [(582.0,-1),(606.3,0),(619.3,1),(628.0,2)])
S(4,'s13',640.0,667.95,"Dalle olofrasi alle regole",
  ["Tra i diciotto e i ventiquattro mesi si sviluppa il linguaggio telegrafico, caratterizzato da combinazioni di due o più parole prive di connettivi o verbi ausiliari.",
   "Entro i tre anni il vocabolario si espande esponenzialmente.",
   "Il bambino inizia ad applicare spontaneamente le regole grammaticali, incorrendo talvolta nell'iperregolarizzazione, come «aprito» invece di «aperto»."],
  [(640.0,0),(650.9,1),(654.5,2)])
S(4,'s14',669.1,764.6,"Ambiente e teorie",
  ["Tutto questo è molto importante perché si confronta e impara grazie all'ambiente circostante esterno.",
   "L'approccio comportamentista di Skinner sostiene che il linguaggio si apprenda per imitazione degli adulti e attraverso stimoli e rinforzi ambientali.",
   "Il linguista Noam Chomsky ha introdotto la teoria innatista: l'essere umano possiede un dispositivo innato per l'acquisizione del linguaggio (Language Acquisition Device)."],
  [(669.1,0),(722.0,1),(733.7,2)])
S(4,'s15',766.1,836.7,"Lo sviluppo del linguaggio e le principali teorie",
  ["Fasi dell'apprendimento: si sviluppa nei primi anni di vita passando dai suoni vegetativi alla lallazione, fino alla fase della «parola-frase» (olofrase) e alle combinazioni telegrafiche.",
   "Teoria di Skinner: sostiene che il linguaggio si apprenda per imitazione degli adulti e attraverso stimoli e rinforzi provenienti dall'ambiente esterno.",
   "Teoria di Chomsky: ipotizza l'esistenza di un programma biologico innato (dispositivo per l'acquisizione del linguaggio) che permette ai bambini di apprendere rapidamente le regole grammaticali."],
  [(766.1,-1),(770.4,0),(784.7,1),(794.3,2)])
S(5,'s16',838.2,875.9,"Le afasie",
  ["I disturbi centrali, noti come afasie, derivano da lesioni cerebrali.",
   "Il danno dell'area di Broca compromette la sintassi e la produzione fluida.",
   "Il danno all'area di Wernicke distrugge la comprensione dei significati, portando il soggetto a parlare in modo fluente ma privo di senso."],
  [(838.2,-1),(858.5,0),(863.5,1),(868.0,2)])
S(5,'s17',876.3,922.5,"Balbuzie, agnosie e deprivazione",
  ["Esistono poi disturbi legati alla sola produzione, come la balbuzie, o alla sola comprensione dei suoni e dei simboli, come le agnosie uditive e le asemie.",
   "Accanto alle cause organiche, la psicologia evidenzia il drammatico fenomeno della deprivazione linguistica, riscontrabile in contesti di estremo isolamento, grave disagio sociale o mancanza di cure parentali.",
   "I casi dei cosiddetti bambini selvaggi, cresciuti in totale solitudine o tra gli animali, dimostrano che l'essere umano privato dello stimolo relazionale e linguistico nei primi anni di vita subisce danni irreversibili."],
  [(876.3,0),(887.4,1),(901.0,2)])
S(5,'s18',922.7,1003.1,"Il linguaggio e lo sviluppo del cervello",
  ["Il linguaggio è figlio dello sviluppo corretto del cervello e allo stesso tempo stimola l'attività cognitiva.",
   "Il linguaggio è anche e soprattutto legato al nostro sviluppo cognitivo e al nostro sviluppo psicologico.",
   "Il linguaggio verbale non è solo una dotazione biologica, ma una facoltà che necessita della relazione con l'altro per potersi pienamente realizzare."],
  [(922.7,-1),(939.4,0),(953.5,1),(980.9,2)])
S(5,'s19',1005.9,1076.8,"I disturbi del linguaggio e la deprivazione",
  ["Disturbi centrali (afasie): causati da lesioni cerebrali; l'afasia di Broca compromette la sintassi, mentre l'afasia di Wernicke danneggia la comprensione dei significati.",
   "Disturbi di produzione e comprensione: includono la balbuzie (inceppamento nella produzione) e le agnosie uditive o asemie (incapacità di riconoscere suoni o segni).",
   "Deprivazione linguistica: condizioni non organiche dovute a isolamento o gravi carenze di cure (es. «bambini selvaggi»), che dimostrano l'importanza fondamentale della vita di relazione per lo sviluppo del linguaggio."],
  [(1005.9,-1),(1006.1,0),(1017.3,1),(1030.7,2)])
S(5,'s20',1077.4,1134.3,"Il ritorno alla psicologia",
  ["Siamo collegati all'altro e possiamo sviluppare un linguaggio compiuto solo se ci relazioniamo, se continuiamo a interagire.",
   "Il linguaggio è direttamente collegato all'attività cerebrale e cognitiva: se evoluta e sviluppata, l'attività cognitiva svilupperà a sua volta miglior linguaggio e miglior capacità relazionale.",
   "Il linguaggio ha degli aspetti psicologici da non sottovalutare."],
  [(1077.4,0),(1089.7,1),(1126.6,2)])
