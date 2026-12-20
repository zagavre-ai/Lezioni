# Dati della lezione psicologia-I-II-lez04 «La memoria» (tutto dal materiale del prof: slide PDF, trascrizione, mappe, xlsx)
TITOLO="LA MEMORIA"; MATERIA="PSICOLOGIA"
ARG=[("L'attenzione e le memorie di breve durata","attenzione · memoria sensoriale · breve termine · di lavoro"),
     ("La memoria a lungo termine","semantica · episodica · emozionale · procedurale · prospettica"),
     ("Gli studi sulla memoria, l'oblio e la memorizzazione","Ebbinghaus · Bartlett · oblio · fattori"),
     ("Le amnesie e la demenza di Alzheimer","amnesie · Alzheimer")]
# pezzi del docente: (id, inizio, fine) in secondi dell'originale (tagli nelle pause)
D={'D0':(0.0,67.95),'D1':(68.35,470.6),'D2':(471.45,729.0),'D3':(729.8,1300.45),'D4':(1302.4,1651.3)}
# slide: id -> (titolo, [(etichetta, testo)], parole chiave)
S={
'S1a':("Introduzione alla memoria e all'attenzione",[
 ("Attività di base della mente:"," il pensiero è reso possibile da percezione (raccoglie i dati esterni), attenzione e memoria."),
 ("Il ruolo dell'attenzione:"," permette di selezionare gli stimoli utili per evitare di disperdere le energie mentali."),
 ("Limite dell'attenzione:"," non è illimitata; il soggetto deve decidere come distribuirla per non disturbare l'attività principale.")],
 ["Percezione","Attenzione","Memoria","Stimoli"]),
'S1b':("Introduzione alla memoria e all'attenzione",[
 ("Definizione di memoria:"," è preposta alla conservazione e al recupero dei dati (sensazioni, idee, immagini, eventi) nel momento del bisogno."),
 ("Primi studi scientifici:"," compiuti dagli psicologi Ebbinghaus e Bartlett.")],
 ["Memoria","Conservazione","Recupero","Ebbinghaus","Bartlett"]),
'S1c':("La memoria a breve termine e di lavoro",[
 ("Memoria sensoriale:"," agisce come una fotografia istantanea, trattenendo informazioni visive o acustiche per un tempo brevissimo (non supera i due secondi)."),
 ("Memoria a breve termine:"," registra dati sul momento (es. numeri di telefono), dura circa 30 secondi e ha una capacità limitata a circa 7 unità o «pezzi» di informazione.")],
 ["Memoria sensoriale","Fotografia istantanea","30 secondi","7 pezzi"]),
'S1d':("La memoria a breve termine e di lavoro",[
 ("Sottogruppi della memoria a breve termine:"," si divide in memoria fonologica (informazioni verbali/acustiche) e memoria visuo-spaziale (forme e posizioni)."),
 ("Memoria di lavoro (Working Memory):"," teoria di Baddeley e Hitch; mantiene e manipola temporaneamente le informazioni per eseguire compiti complessi come calcoli o risoluzione di problemi.")],
 ["Fonologica","Visuo-spaziale","Memoria di lavoro","Baddeley e Hitch"]),
'S2a':("La memoria a lungo termine",[
 ("Definizione:"," è il contenitore dei ricordi veri e propri che in teoria non si dimenticano mai e richiedono meno energia per il recupero."),
 ("Memoria semantica:"," registra le nozioni generali sul mondo (es. formule chimiche o dati geografici)."),
 ("Memoria episodica:"," conserva i ricordi personali e gli episodi vissuti.")],
 ["Lungo termine","Semantica","Episodica"]),
'S2b':("La memoria a lungo termine",[
 ("Memoria emozionale:"," trattiene i ricordi legati a momenti significativi dal punto di vista emotivo (sia piacevoli sia dolorosi)."),
 ("Memoria procedurale:"," registra le sequenze di operazioni necessarie a compiere azioni (es. suonare il pianoforte o avviare l'auto)."),
 ("Memoria prospettica:"," rivolta al futuro; funge da «agenda interna» per ricordarci le azioni da compiere in seguito.")],
 ["Emozionale","Procedurale","Prospettica","Agenda interna"]),
'S3a':("Gli studi di Ebbinghaus e Bartlett",[
 ("Hermann Ebbinghaus"," studiò la memorizzazione di sillabe senza senso."),
 ("Scoprì che l'oblio"," è rapidissimo nelle prime ore dopo la memorizzazione e poi si stabilizza."),
 ("Dimostrò che l'apprendimento distribuito"," (in più momenti) è più efficace di quello massivo.")],
 ["Ebbinghaus","Sillabe senza senso","Oblio","Apprendimento distribuito"]),
'S3b':("Gli studi di Ebbinghaus e Bartlett",[
 ("Scoprì l'effetto seriale:"," si ricordano meglio gli elementi iniziali e finali di una lista."),
 ("Frederic Bartlett"," studiò la memoria usando materiali dotati di significato (es. fiabe)."),
 ("Dimostrò che la memoria"," è un processo creativo e di ricostruzione.")],
 ["Effetto seriale","Bartlett","Materiali con significato","Ricostruzione"]),
'S3c':("Gli studi di Ebbinghaus e Bartlett",[
 ("Nel rievocare una storia,"," i soggetti tendono ad accorciarla, semplificarla e adattarla ai propri schemi mentali e culturali.")],
 ["Bartlett","Ricostruzione","Schemi mentali"]),
'S3d':("L'oblio e i fattori della memorizzazione",[
 ("Il concetto di oblio:"," è la perdita dei ricordi; in Psicologia è considerato fisiologico e necessario per fare spazio a nuove informazioni.")],
 ["Oblio","Fisiologico","Nuove informazioni"]),
'S3e':("L'oblio e i fattori della memorizzazione",[
 ("Attivazione emotiva:"," il giusto grado di interesse o preoccupazione aiuta a fissare i ricordi, ma un'ansia eccessiva riduce la capacità di concentrazione."),
 ("Organizzazione del materiale:"," le informazioni ben ordinate, strutturate o raggruppate per categorie (es. liste della spesa divise per reparti) si ricordano più facilmente."),
 ("Ausili mnemonici:"," uso di agende, calendari o biglietti post-it per supportare la mente.")],
 ["Attivazione emotiva","Organizzazione","Ausili mnemonici"]),
'S3f':("Chi non riesce a dimenticare",[
 ("Esistono casi rarissimi"," di individui totalmente privi della capacità fisiologica di dimenticare."),
 ("La sindrome ipertimesica (super memoria autobiografica):"," chi ne è affetto ricorda nel dettaglio ogni singolo giorno della propria vita, ed è un pesante carico psicologico.")],
 ["Super memoria autobiografica","Sovraccarico emotivo"]),
'S4a':("Le disfunzioni della memoria: le amnesie",[
 ("Definizione:"," l'amnesia è una perdita parziale o totale della memoria dovuta a patologie, distinta dalla semplice dimenticanza."),
 ("Cause organiche:"," traumi cranici, intossicazioni (alcol, droghe, farmaci), invecchiamento o malattie degenerative."),
 ("Amnesia retrograda:"," mancato ricordo degli eventi precedenti al trauma.")],
 ["Amnesia","Cause organiche","Retrograda"]),
'S4b':("Le disfunzioni della memoria: le amnesie",[
 ("Amnesia anterograda:"," incapacità di ricordare gli eventi successivi al trauma."),
 ("Amnesia retroanterograda:"," colpisce entrambi i periodi."),
 ("Cause psichiche (amnesia psicogena):"," dovuta a forti stati di agitazione emotiva o eventi stressanti; non presenta cause organiche e le funzioni cerebrali restano intatte.")],
 ["Anterograda","Retroanterograda","Psicogena"]),
'S4c':("La demenza di Alzheimer",[
 ("L'Alzheimer:"," è la demenza senile più diffusa, descritta per la prima volta da Alois Alzheimer nel 1906. È un processo degenerativo che distrugge le cellule cerebrali."),
 ("Invecchiamento normale e patologia:"," dai 60 anni c'è un naturale calo della memoria a breve termine che non compromette la vita sociale; le demenze senili sono invece patologie che deteriorano le facoltà intellettive.")],
 ["Alzheimer","Demenza senile","Degenerativa"]),
'S4d':("La demenza di Alzheimer",[
 ("Fase iniziale:"," grave perdita della memoria a breve termine, afasia (difficoltà con le parole), confusione e disorientamento."),
 ("Progressione:"," incapacità di orientarsi nel tempo e nello spazio, agnosia (mancato riconoscimento di persone, cose e luoghi familiari)."),
 ("Fase finale:"," perdita totale dell'autosufficienza e necessità di assistenza costante.")],
 ["Afasia","Agnosia","Disorientamento","Autosufficienza"]),
'S5':("Conclusioni",[
 ("Ricordate"," gli studi di Ebbinghaus e Bartlett e la distinzione tra memoria a lungo termine, di lavoro e a breve termine."),
 ("La memoria è fondamentale"," quando si fa psicologia o psicoanalisi: un paziente senza memoria è un paziente senza storia."),
 ("Come si fa a scavare"," se non c'è memoria? Sono le basi fondamentali del corso.")],
 ["Memoria","Psicologia","Psicoanalisi"]),
}
# eventi di sincronia: per pezzo, [(t_originale, id_slide, indice_card_acceso o None)]
EV={
'D1':[(68.35,'S1a',None),(80.7,'S1a',0),(140.2,'S1a',1),(188.7,'S1a',2),(208.2,'S1b',0),(243.6,'S1a',1),(291.7,'S1a',2),(296.5,'S1b',0),(305.3,'S1b',1),
      (315.0,'S1c',None),(327.6,'S1c',0),(362.8,'S1c',1),(401.9,'S1d',0),(423.4,'S1d',1)],
'D2':[(471.45,'S2a',None),(479.2,'S2a',0),(592.7,'S2a',1),(618.0,'S2a',2),(632.1,'S2b',0),(645.0,'S2b',1),(667.0,'S2b',2),
      (698.9,'S2a',1),(703.0,'S2a',2),(710.3,'S2b',0),(716.5,'S2b',1)],
'D3':[(729.8,'S3a',None),(765.3,'S3a',0),(784.9,'S3a',1),(858.9,'S3a',2),(881.6,'S3b',0),(943.6,'S3a',0),(961.1,'S3a',1),(968.9,'S3a',2),(975.0,'S3b',0),
      (1003.8,'S3b',1),(1023.4,'S3b',2),(1032.3,'S3c',0),(1082.3,'S3d',0),(1149.4,'S3e',0),(1187.6,'S3e',1),(1208.4,'S3e',2),(1224.8,'S3f',0),(1246.9,'S3f',1)],
'D4':[(1302.4,'S4a',None),(1324.8,'S4a',0),(1392.6,'S4a',1),(1412.7,'S4a',2),(1423.8,'S4b',0),(1432.3,'S4b',1),(1442.7,'S4b',2),
      (1475.2,'S4c',0),(1491.0,'S4c',1),(1516.8,'S4d',0),(1532.7,'S4d',1),(1552.8,'S4d',2),(1559.5,'S4c',0),(1600.2,'S5',None),(1602.5,'S5',0),(1618.1,'S5',1),(1632.4,'S5',2)],
}
PILLOLA_ARG=[0,1,2,3]
# quiz: 5 domande per argomento, solo dal materiale (slide e parlato del prof); la prima risposta è la corretta (poi si mescolano)
Q=[
[("Qual è il compito principale dell'attenzione?","Selezionare gli stimoli utili ed evitare di disperdere le energie mentali",["Registrare tutti gli stimoli senza escluderne nessuno","Conservare i ricordi per tutta la vita","Pianificare le azioni future"]),
 ("Per quanto tempo circa dura la memoria a breve termine?","Circa 30 secondi",["Meno di un secondo","Circa 30 minuti","Tutta la vita"]),
 ("Quanti «pezzi» di informazione contiene in media la memoria a breve termine?","Circa 7",["Circa 2","Circa 30","Un numero illimitato"]),
 ("Che cosa distingue la memoria di lavoro dalla memoria a breve termine?","Manipola temporaneamente le informazioni per eseguire compiti complessi",["Dura per tutta la vita","Registra solo stimoli olfattivi","Funziona solo di notte"]),
 ("Che cosa succede agli stimoli che l'attenzione non seleziona?","Restano sullo sfondo, non vengono del tutto cancellati",["Vengono cancellati definitivamente","Passano subito nella memoria a lungo termine","Diventano ricordi procedurali"])],
[("Che cos'è la memoria a lungo termine?","Il contenitore dei ricordi stabili, che in teoria non si dimenticano mai",["Una fotografia che dura meno di un secondo","Un magazzino che dura circa 30 secondi","Una memoria che funziona solo per i numeri"]),
 ("Quale memoria conserva le nozioni generali sul mondo, come le formule chimiche?","La memoria semantica",["La memoria episodica","La memoria procedurale","La memoria prospettica"]),
 ("Quale memoria conserva gli episodi personali vissuti?","La memoria episodica",["La memoria semantica","La memoria sensoriale","La memoria di lavoro"]),
 ("Quale memoria trattiene i ricordi legati a momenti significativi dal punto di vista emotivo?","La memoria emozionale",["La memoria procedurale","La memoria semantica","La memoria prospettica"]),
 ("Quale memoria ci ricorda le azioni da compiere in futuro, come un'agenda interna?","La memoria prospettica",["La memoria episodica","La memoria emozionale","La memoria sensoriale"])],
[("Che cosa studiò Hermann Ebbinghaus?","La memorizzazione di sillabe senza senso",["Le fiabe di culture diverse","I sintomi dell'Alzheimer","I ricordi emotivi"]),
 ("Che cosa afferma l'effetto seriale?","Di una lista si ricordano meglio gli elementi iniziali e finali",["Si ricordano meglio gli elementi centrali","Si ricorda solo l'ultimo elemento","Si ricorda tutta la lista allo stesso modo"]),
 ("Secondo Bartlett, che cos'è la memoria?","Un processo creativo e di ricostruzione",["Una registrazione fedele e passiva","Una raccolta di sillabe senza senso","Un meccanismo esclusivamente biologico"]),
 ("Perché in Psicologia l'oblio è considerato fisiologico?","Perché serve a fare spazio a nuove informazioni",["Perché è sempre il segno di una malattia","Perché dipende solo dall'età","Perché cancella le conoscenze importanti"]),
 ("Quale tra questi è un fattore che favorisce la memorizzazione?","L'organizzazione del materiale in modo ordinato e per categorie",["Un'ansia molto elevata","Studiare tutto in un'unica sessione intensiva","Evitare agende e promemoria"])],
[("Che cos'è l'amnesia?","Una perdita parziale o totale della memoria dovuta a patologie",["La normale dimenticanza di ogni giorno","Un naturale calo della memoria dopo i 60 anni","La capacità di ricordare ogni singolo giorno"]),
 ("Nell'amnesia anterograda, che cosa non si riesce a fare?","Ricordare gli eventi successivi al trauma",["Ricordare gli eventi precedenti al trauma","Ricordare il proprio nome","Riconoscere i volti familiari"]),
 ("Che cosa caratterizza l'amnesia psicogena?","Forti stati di agitazione emotiva senza cause organiche",["Un trauma cranico","Una malattia degenerativa","Un'intossicazione da alcol"]),
 ("Che cos'è l'afasia?","La difficoltà a formulare e comprendere le parole",["Il mancato riconoscimento dei volti","La perdita totale dell'autosufficienza","La perdita dei ricordi precedenti al trauma"]),
 ("Chi descrisse per la prima volta la demenza di Alzheimer, e quando?","Alois Alzheimer, nel 1906",["Hermann Ebbinghaus, nel 1906","Frederic Bartlett, nel 1906","Alan Baddeley, nel 1906"])]]
