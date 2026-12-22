from voci import V
SUB='Tecnico Sistema Moda · III e IV anno'
ARGS=[('Le allacciature','ARGOMENTO 1'),('I colletti','ARGOMENTO 2'),('Le maniche e i polsini','ARGOMENTO 3'),('Gli spacchi e le tasche','ARGOMENTO 4'),('I cicli di confezione','ARGOMENTO 5')]
KEYS={1:['asola','bottone','sormonto','dima','rinforzo'],2:['sopracolletto','sottocolletto','solino','vela','termoadesivo'],3:['sopramanica','sottomanica','cupola','polsino','gemelli'],4:['spacco','paramontura','sormonto','toppa','filetto'],5:['ciclo di confezione','fasi numerate','schizzo','intelaggio','rullini']}
# ---- chips degli inserti: (frase ancora nella voce, testo)
INS={
'A1_APPR':('APPROFONDIMENTO','Perché l\'asola è più lunga del bottone?','IMG_ALLACCIATURA',[
 ('la lunghezza dell\'asola supera','L\'asola supera il diametro del bottone di <b>circa 3 mm</b>'),
 ('Nella camiceria le asole','<b>Camiceria</b>: asole verticali'),
 ('il sormonto esterno','Sormonto esterno <b>1,5 cm</b>, interno il doppio: <b>3 cm</b>'),
 ('Nel capospalla le asole','<b>Capospalla</b>: asole orizzontali, sormonti più ampi'),
 ('perché devono permettere','L\'intera asola si esegue sul sormonto, evitando la fodera'),
 ('In fabbrica si usano','Rinforzi preformati e <b>dime</b>, cioè le mascherine di posizione')]),
'A2_APPR1':('APPROFONDIMENTO','Le parti del colletto','IMG_COLLETTO',[
 ('Il sopracolletto è','<b>Sopracolletto</b>: la parte visibile all\'esterno'),
 ('Il sottocolletto è','<b>Sottocolletto</b>: la parte interna, nascosta'),
 ('Molti modelli hanno anche il solino','<b>Solino</b>: la sezione che fascia il collo'),
 ('e la vela','<b>Vela</b>: la parte che si ripiega su se stessa'),
 ('I colletti da camiceria','<b>Camiceria</b>: colletti montanti oppure piatti'),
 ('Quelli da capospalla','<b>Capospalla</b>: quasi sempre montanti')]),
'A2_APPR2':('APPROFONDIMENTO','Come si taglia il rinforzo del colletto?','IMG_COLLETTO',[
 ('Con la sbozzatura','<b>Sbozzatura</b>, per tessuti instabili o scivolosi: rettangolo più grande, stabilizzato col termoadesivo, poi si rifila'),
 ('Oppure con la semisbozzatura','<b>Semisbozzatura</b>: rettangolo a misura del termoadesivo, guida per la cucitura'),
 ('Il tracciato del termoadesivo','Termoadesivo: al netto delle cuciture, oppure <b>+2–4 mm</b> sul bordo esterno'),
 ('così l\'adesivo','L\'adesivo resta protetto nella cucitura e non si stacca con i lavaggi')]),
'A2_APPR3':('APPROFONDIMENTO','Tre modi per attaccare il colletto','IMG_COLLETTO',[
 ('Primo, in due tempi','<b>In due tempi</b> (camiceria): sopracolletto cucito con il capo a rovescio, poi sottocolletto ribattuto sul diritto'),
 ('Secondo, insaccata','<b>Insaccata</b> (capospalla, con paramontura): il colletto resta prigioniero nel sacco tra i due strati'),
 ('Terzo, con striscia sbieca','<b>Con striscia sbieca</b> (colletti piatti): si cuce e si ribatte; con il bordatore, in un solo passaggio')]),
'A3_APPR':('APPROFONDIMENTO','Due maniche, due costruzioni','IMG_MANICA',[
 ('Nella camiceria la manica','<b>Camiceria</b>: un solo pezzo, cupola bassa'),
 ('la linea unisce','Linea diretta dal sottobraccio al polsino'),
 ('Nel capospalla la manica','<b>Capospalla</b>: sopramanica e sottomanica'),
 ('forma anatomica','Forma anatomica, proiettata verso il davanti'),
 ('Qui la cupola','Cupola più alta e maggiore lentezza: comfort e vestibilità'),
 ('Esistono poi maniche particolari','Maniche particolari: <b>chimono</b> e <b>raglan</b>')]),
'A3_INS':('APPROFONDIMENTO','Il polsino','IMG_POLSINO',[
 ('Il polsino semplice','<b>Semplice</b>: un rettangolo di tessuto'),
 ('Il polsino doppio','<b>Doppio</b> (per i gemelli): stessa lunghezza, altezza doppia'),
 ('La parte terminale','Parte terminale: quadrata, arrotondata o smussata'),
 ('Le cuciture sono','Cuciture: <b>0,7 cm</b> sulle parti arrotondate o smussate, <b>1 cm</b> sulle zone lineari'),
 ('Il rinforzo termoadesivo','Rinforzo termoadesivo: al netto delle cuciture, oppure <b>+3 mm</b>')]),
'A4_APPR':('APPROFONDIMENTO','Lo spacco: tre tipologie','IMG_SPACCO',[
 ('Lo spacco è un\'apertura','<b>Spacco</b>: apertura limitata che facilita il passo'),
 ('Lo spacco vis à vis parallelo','<b>Vis à vis parallelo</b>: piegatura e orlo al fondo di <b>4 cm</b>'),
 ('Lo spacco vis à vis scostato','<b>Vis à vis scostato</b>: scostatura 1,5–2 cm; paramontura e orlo <b>4 cm</b>'),
 ('Lo spacco sormontato','<b>Sormontato</b>: sormonto <b>4 cm</b>, scostamento <b>2,5 cm</b>')]),
'A4_INS':('APPROFONDIMENTO','Le tasche','IMG_TASCA',[
 ('Le tasche esterne','Esterne: a <b>toppa</b>. Interne, a scomparsa: a <b>filetto</b>'),
 ('Il fondo è sempre','Il fondo è sempre leggermente arrotondato'),
 ('Le cuciture sono di un centimetro','Cuciture: <b>1 cm</b> sui tratti lineari, <b>0,7 cm</b> sulle parti arrotondate'),
 ('Se il tessuto è a quadri','Tessuti a quadri o righe: tasca piazzata e tagliata in <b>sbieco</b>'),
 ('Per le tasche rotonde','Tasche rotonde: servono le <b>dime</b>, per rotondità uguali')]),
'A5_APPR':('APPROFONDIMENTO','Che cos\'è un ciclo di confezione?','IMG_CICLO',[
 ('È una serie di lavorazioni','Lavorazioni coordinate per assemblare un capo finito'),
 ('Il lavoro è diviso in fasi','Fasi <b>numerate</b>, ciascuna con metodo e tempo rigorosi'),
 ('ogni fase ha quattro elementi','Ogni fase: descrizione, schizzo, attrezzature, tempo in <b>centesimi di minuto</b>'),
 ('Possono esserci anche micro-azioni','Micro-azioni: prelievo e scarico dei componenti'),
 ('Le istruzioni usano','Linguaggio codificato: sigle brevi e poche parole chiave')]),
'A5_INS':('APPROFONDIMENTO','Camicia e giacca a confronto','IMG_CICLO',[
 ('La camicia classica da uomo','<b>Camicia</b>: cotone o misto cotone, taschino, sei bottoni, colletto in due pezzi'),
 ('I fianchi si chiudono','Fianchi: cucitura <b>all\'inglese</b> (doppio incastro), alta qualità'),
 ('La giacca femminile segue','<b>Giacca femminile</b>: ciclo sartoriale di serie'),
 ('interfodere termoadesive','Interfodere termoadesive; crine e plastron con punto mosca'),
 ('maniche in due pezzi','Maniche in due pezzi, con rullini e spalline'),
 ('la fodera finita','Fodera finita con punti a mano')]),
}
for k,(a,t,i,ch) in INS.items():
    for ph,_ in ch: assert ph in V[k], (k,ph)
PILL={ # nome voce -> [(ancora, riga)]
'A1_PILLOLA':[('Uno:','La standardizzazione definisce procedure costanti e riduce tempi e costi'),('Due:','Le allacciature aprono e chiudono il capo: asole e bottoni sul centro davanti'),('Tre:','L\'asola è più lunga del bottone di circa 3 mm'),('Quattro:','Camiceria: asole verticali, sormonto esterno 1,5 cm, interno 3 cm'),('Cinque:','Capospalla: asole orizzontali e sormonti più ampi')],
'A2_PILLOLA':[('Uno:','Il colletto: sopracolletto (visibile) e sottocolletto (nascosto)'),('Due:','Il solino fascia il collo; la vela si ripiega su se stessa'),('Tre:','Camiceria: montanti o piatti. Capospalla: quasi sempre montanti'),('Quattro:','Cuciture da 0,7 a 1 cm; sui bordi arrotondati la misura minore'),('Cinque:','Attaccatura: in due tempi, insaccata o con striscia sbieca')],
'A3_PILLOLA':[('Uno:','Camiceria: manica in un solo pezzo, cupola bassa'),('Due:','Capospalla: sopramanica e sottomanica, cupola più alta, maggiore lentezza'),('Tre:','Maniche particolari: chimono e raglan'),('Quattro:','Polsino semplice: parte terminale quadrata, arrotondata o smussata. Doppio: per i gemelli'),('Cinque:','Ribattitura e impuntura evitano le ondulazioni')],
'A4_PILLOLA':[('Uno:','Lo spacco è un\'apertura limitata che facilita il passo'),('Due:','Tre tipologie: vis à vis parallelo, vis à vis scostato, sormontato'),('Tre:','Nei vis à vis piegatura e orlo al fondo sono di 4 cm'),('Quattro:','Tasche esterne: a toppa. Tasche interne: a filetto'),('Cinque:','Cuciture delle tasche: 1 cm sui tratti lineari, 0,7 cm sulle parti arrotondate')],
'A5_PILLOLA':[('Uno:','Il ciclo di confezione divide il lavoro in fasi numerate'),('Due:','Ogni fase: descrizione, schizzo, attrezzature, tempo in centesimi di minuto'),('Tre:','Camicia: adesivatura, montaggio del corpo, fianchi con cucitura all\'inglese'),('Quattro:','Giacca: interfodere termoadesive, crine, plastron, rullini, spalline'),('Cinque:','I linguaggi codificati usano sigle brevi e poche parole chiave')]}
for k,ls in PILL.items():
    for ph,_ in ls: assert ph in V[k],(k,ph)
QUIZ={
1:[("Qual è il vantaggio principale della standardizzazione dei processi?",["Ridurre i tempi di produzione e abbattere i costi","Aumentare i tempi di controllo di ogni capo","Eliminare le macchine dalla confezione"],0),
   ("Di quanto la lunghezza dell'asola supera il diametro del bottone?",["Circa 3 cm","Circa 3 mm","Non deve superarlo"],1),
   ("Nell'allacciatura da camiceria, quanto è il sormonto esterno?",["3 cm","5 cm","1,5 cm"],2),
   ("Come sono le asole nell'allacciatura da capospalla?",["Generalmente orizzontali","Generalmente verticali","Sempre oblique"],0),
   ("A cosa servono le dime?",["A stirare le cuciture","A posizionare correttamente i componenti","A tagliare il tessuto in sbieco"],1)],
2:[("Come si chiama la parte del colletto visibile dall'esterno quando il capo è indossato?",["Sottocolletto","Solino","Sopracolletto"],2),
   ("Quale sezione del colletto fascia direttamente il collo?",["Solino","Vela","Sottocolletto"],0),
   ("Come sono quasi esclusivamente i colletti per il capospalla?",["Piatti","Montanti","Alla coreana"],1),
   ("Quale attaccatura lascia il colletto prigioniero tra il diritto del tessuto e la paramontura?",["In due tempi","Con striscia sbieca","Insaccata"],2),
   ("Per i bordi arrotondati del colletto, quale misura di cucitura si preferisce?",["La misura minore, 0,7 cm","La misura maggiore, 1 cm","2 cm"],0)],
3:[("Come è realizzata la manica da camiceria?",["In due parti, con cupola alta","In un unico pezzo, con cupola bassa","In tre pezzi, con spalline"],1),
   ("Come si chiamano le due parti della manica da capospalla?",["Sopramanica e sottomanica","Solino e vela","Cupola e giromanica"],0),
   ("Quale polsino si usa con i gemelli?",["Polsino semplice quadrato","Polsino smussato","Polsino doppio"],2),
   ("Quanto è la cucitura sulle parti arrotondate o smussate del polsino?",["1 cm","0,7 cm","3 mm"],1),
   ("Perché nel ciclo del polsino contano la ribattitura e l'impuntura?",["Per evitare ondulazioni antiestetiche","Per accorciare il polsino","Per eliminare il termoadesivo"],0)],
4:[("Che cos'è lo spacco?",["Una chiusura con asole e bottoni","Un rinforzo termoadesivo","Un'apertura limitata che facilita il passo"],2),
   ("Nello spacco vis à vis parallelo, quanto sono piegatura e orlo al fondo?",["4 cm","1 cm","2,5 cm"],0),
   ("Quale spacco ha il sormonto consigliato di 4 cm?",["Vis à vis parallelo","Vis à vis scostato","Sormontato"],2),
   ("Come si dividono le tasche?",["Solo a filetto","Esterne (a toppa) e interne o a scomparsa (a filetto)","In rotonde e quadrate"],1),
   ("Con tessuti a quadri o righe, come si piazza spesso la tasca?",["In sbieco","In dritto filo","In trama"],0)],
5:[("Come il ciclo di confezione suddivide il lavoro?",["In due sole fasi","In fasi senza ordine","In una sequenza di fasi numerate"],2),
   ("In che unità è calcolato il tempo di una fase?",["Ore","Centesimi di minuto","Decimi di secondo"],1),
   ("Quale cucitura dei fianchi è sinonimo di alta qualità nella camicia classica?",["All'inglese, o a doppio incastro","Lineare semplice","Punto catenella a un filo"],0),
   ("Che cosa stabilizza l'ingresso delle tasche a doppio filetto nella giacca?",["Una fettuccia sbieca pesante","Il filo di ferro","Una striscia adesiva in dritto filo"],2),
   ("Nell'intelaggio della giacca, che cosa si unisce al plastron?",["Il crine","La fodera","Il rullino"],0)]}
VERIFICA=None  # dal file Excel
