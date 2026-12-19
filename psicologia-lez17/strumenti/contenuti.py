# -*- coding: utf-8 -*-
# Contenuti della videolezione Psicologia · «Adolescenza: disturbi e dipendenze». Solo dal materiale del prof.
TITOLO = "Adolescenza: disturbi e dipendenze"
MATERIA = "PSICOLOGIA"
ARG = [  # titolo, etichetta slide (con sigla spiegata), chip del titolo
 dict(t="I disturbi del comportamento alimentare (DCA)", lab="DISTURBI DEL COMPORTAMENTO ALIMENTARE (DCA)", chip="DCA · anoressia · bulimia"),
 dict(t="Le «vecchie» dipendenze da sostanze", lab="DIPENDENZE DA SOSTANZE", chip="tolleranza · astinenza"),
 dict(t="Il gioco d'azzardo patologico (GAP)", lab="GIOCO D'AZZARDO PATOLOGICO (GAP)", chip="ludopatia · gioco online"),
 dict(t="La dipendenza da Internet (IAD)", lab="DIPENDENZA DA INTERNET (IAD)", chip="Goldberg · Young"),
 dict(t="Prevenzione e supporto per le dipendenze digitali", lab="PREVENZIONE E SUPPORTO", chip="famiglia · terapia · SerD"),
]
# --- slide del prof (testi del PDF, refusi corretti; max 3 card, ognuna una frase intera) ---
# card = (parte in grassetto, resto)
S = {
 's1':  dict(a=0, title="Introduzione e contesto attuale", cards=[
   ("I tre disagi dell'adolescenza:", " DCA, GAP e IAD (spiegati nella card 3) sono tre condizioni patologiche che colpiscono i giovani."),
   ("L'impatto del Covid-19:", " queste patologie si sono intensificate tra il 2020 e il 2022 a causa delle restrizioni sociali e della didattica a distanza (DAD)."),
   ("Le definizioni principali:", " DCA, disturbi del comportamento alimentare; GAP, gioco d'azzardo patologico (ludopatia); IAD, Internet addiction disorders (dipendenza da Internet)."),
 ], kw=["DCA","GAP","IAD","Covid-19","DAD"]),
 's2a': dict(a=0, title="I disturbi del comportamento alimentare (DCA)", cards=[
   ("Cosa sono:", " patologie accomunate da un'anomala relazione con il cibo."),
   ("I numeri in Italia:", " colpiscono circa 3 milioni di persone, in netta maggioranza donne."),
 ], kw=["DCA","relazione con il cibo","3 milioni"]),
 's2b': dict(a=0, title="Le forme più diffuse dei DCA", cards=[
   ("Anoressia nervosa:", " restrizione drastica del cibo dovuta alla fobia di ingrassare e a una visione distorta del corpo."),
   ("Bulimia nervosa:", " abbuffate incontrollabili seguite da comportamenti compensatori come il vomito indotto."),
   ("Disturbo da alimentazione incontrollata:", " abbuffate compulsive senza comportamenti di compensazione."),
 ], kw=["anoressia nervosa","bulimia nervosa","abbuffate","compensazione"]),
 's3a': dict(a=0, title="Cause e fattori di rischio nei DCA", cards=[
   ("La complessità del problema:", " l'insorgenza dipende da una combinazione di fattori diversi."),
   ("Fattori predisponenti:", " includono la vulnerabilità genetica e i modelli familiari."),
   ("Fattori socio-culturali:", " la pressione dei mass media, il mito della magrezza e le aspettative sociali legati al corpo femminile."),
 ], kw=["predisponenti","socio-culturali","mass media"]),
 's3b': dict(a=0, title="Cause e fattori di rischio nei DCA", cards=[
   ("Fattori precipitanti:", " eventi critici come le trasformazioni corporee dell'adolescenza."),
   ("Fattori perpetuanti:", " elementi che prolungano il disturbo, come la depressione o l'isolamento."),
 ], kw=["precipitanti","perpetuanti","depressione","isolamento"]),
 's4a': dict(a=0, title="Prevenzione e cura dei DCA", cards=[
   ("La gravità del fenomeno:", " causano circa 4000 vittime all'anno; sono la seconda causa di morte tra i 12 e i 25 anni."),
   ("I campanelli d'allarme:", " il perfezionismo, l'ossessione per lo studio e la cura maniacale del sé."),
 ], kw=["4000 vittime","12–25 anni","perfezionismo"]),
 's4b': dict(a=0, title="Prevenzione e cura dei DCA", cards=[
   ("Le trappole sul web:", " le community online «pro-ana» e «pro-mia» che incitano al digiuno e all'inganno."),
   ("La rete di cura:", " l'assistenza nazionale conta 108 strutture accreditate e si articola in quattro livelli di gravità (ambulatorio, centro diurno, trattamento residenziale e ricovero ospedaliero)."),
 ], kw=["pro-ana","pro-mia","4 livelli","108 strutture"]),
 's5a': dict(a=1, title="Le «vecchie» dipendenze da sostanze", cards=[
   ("Il concetto di dipendenza:", " legame di sottomissione psicologica o biologica a una sostanza che limita la libertà dell'individuo."),
   ("I sintomi principali:", " tolleranza, cioè la necessità di aumentare la quantità per avere gli stessi effetti; astinenza, cioè la sofferenza fisica e psicologica quando si interrompe l'uso."),
 ], kw=["dipendenza","tolleranza","astinenza"]),
 's5b': dict(a=1, title="Le «vecchie» dipendenze da sostanze", cards=[
   ("Le sostanze legali:", " tabacco e alcol (quest'ultimo molto diffuso tra i giovani in contesti di socialità)."),
   ("Le sostanze illegali:", " droghe vietate dalla legge (come cocaina, eroina, ecstasy), classificate in base alla loro pericolosità."),
 ], kw=["tabacco","alcol","cocaina","eroina","ecstasy"]),
 's6a': dict(a=2, title="Le «nuove» dipendenze: il gioco d'azzardo (GAP)", cards=[
   ("Una dipendenza comportamentale:", " non è legata a una sostanza ma a un comportamento incontrollabile."),
   ("Il gioco come malattia:", " il soggetto perde il controllo e investe denaro per rincorrere le perdite o cercare il rischio."),
 ], kw=["ludopatia","comportamento incontrollabile","rincorrere le perdite"]),
 's6b': dict(a=2, title="Le «nuove» dipendenze: il gioco d'azzardo (GAP)", cards=[
   ("I rischi nell'era digitale:", " la diffusione dei giochi online espone i giovani a un accesso anonimo e continuo."),
   ("I segnali di allarme:", " isolamento in camera, calo del rendimento scolastico, sbalzi d'umore e bugie sul denaro."),
 ], kw=["giochi online","accesso anonimo","bugie sul denaro"]),
 's7a': dict(a=3, title="La dipendenza da Internet (IAD)", cards=[
   ("Le origini del fenomeno:", " studiata dalla fine degli anni Novanta dagli studiosi Ivan Goldberg e Kimberly Young."),
   ("I meccanismi di base:", " presenta gli stessi sintomi delle altre dipendenze, inclusi l'assuefazione (più ore online) e l'astinenza (ansia quando si è disconnessi)."),
 ], kw=["Ivan Goldberg","Kimberly Young","assuefazione","astinenza"]),
 's7b': dict(a=3, title="Le tipologie specifiche della IAD", cards=[
   ("Cyberrelazionale:", " relazioni nate esclusivamente online, trascurando i contatti reali."),
   ("Gioco d'azzardo online:", " shopping compulsivo e scommesse in rete."),
 ], kw=["cyberrelazionale","gioco d'azzardo online"]),
 's7c': dict(a=3, title="Le tipologie specifiche della IAD", cards=[
   ("Gioco al computer:", " uso ossessivo di giochi di simulazione o di ruolo con identità fittizie."),
   ("Sovraccarico cognitivo:", " navigazione compulsiva alla ricerca continua di informazioni."),
 ], kw=["gioco al computer","sovraccarico cognitivo"]),
 's8a': dict(a=4, title="Prevenzione e supporto per le dipendenze digitali", cards=[
   ("Il ruolo dei genitori:", " osservare i comportamenti quotidiani dei figli per cogliere i disagi in tempo."),
   ("Le soluzioni terapeutiche:", " la psicoterapia cognitivo-comportamentale è lo strumento principale per modificare i comportamenti profondi."),
 ], kw=["genitori","psicoterapia cognitivo-comportamentale"]),
 's8b': dict(a=4, title="Prevenzione e supporto per le dipendenze digitali", cards=[
   ("I supporti per gli adulti:", " nei casi più gravi e negli adulti si può associare l'uso di psicofarmaci sotto stretto controllo medico."),
   ("L'aiuto pubblico:", " i servizi pubblici del sistema sanitario nazionale per le dipendenze (SerD) offrono informazioni, cure e riabilitazione gratuita."),
 ], kw=["psicofarmaci","controllo medico","SerD","gratuita"]),
}
# --- pezzi del prof: (inizio, fine) sul video originale; cue = (tempo originale, slide, card accesa o None) ---
INTRO = [(0.7, 81.2)]
BLOCCHI = [
 dict(pezzi=[(81.7, 878.3)], cue=[
   (81.7,"s1",None),(90.4,'s1',0),(132.3,'s1',1),(174.2,'s1',2),
   (223.1,'s2a',None),(237.0,'s2a',0),(295.5,'s2b',0),(346.1,'s2b',1),(377.0,'s2b',2),
   (399.3,'s1',None),(407.5,'s1',0),(413.5,'s1',1),(422.2,'s1',2),
   (446.0,'s2a',0),(453.0,'s2b',0),(463.2,'s2b',1),(469.4,'s2b',2),(480.8,'s2a',1),(489.0,'s2a',None),
   (599.0,'s3a',0),(601.2,'s3a',1),(608.6,'s3b',0),(621.8,'s3b',1),(627.3,'s3a',2),(645.9,'s3a',None),
   (655.1,'s4b',0),(682.5,'s4a',0),(689.3,'s4b',1),(717.5,'s4b',None),
   (758.1,'s3a',0),(766.9,'s3a',1),(779.2,'s3a',2),(789.9,'s3b',0),(797.2,'s3b',1),
   (804.7,'s4a',0),(815.2,'s4a',1),(833.0,'s4b',0),(868.6,'s4b',1)]),
 dict(pezzi=[(879.8,1046.2),(1376.58,1451.8)], cue=[
   (879.8,'s5a',None),(902.5,'s5b',0),(907.6,'s5b',1),(911.6,'s5a',1),(924.7,'s5a',None),
   (1376.58,'s5a',None),(1391.5,'s5a',0),(1405.6,'s5a',1),(1429.0,'s5b',0),(1445.6,'s5b',1)]),
 dict(pezzi=[(1047.4,1119.9),(1453.2,1479.4)], cue=[
   (1047.4,'s6a',None),(1058.4,'s6a',0),(1077.3,'s6b',0),(1098.2,'s6a',1),
   (1453.2,'s6a',0),(1460.2,'s6a',1),(1466.8,'s6b',0),(1473.5,'s6b',1)]),
 dict(pezzi=[(1133.5,1257.9),(1485.4,1527.8)], cue=[
   (1133.5,'s7a',None),(1139.0,'s7a',0),(1168.8,'s7a',1),(1195.9,'s7b',0),(1209.0,'s7b',1),(1218.6,'s7c',0),(1231.0,'s7c',1),
   (1485.4,'s7a',None),(1489.9,'s7a',0),(1495.9,'s7a',1),(1504.4,'s7b',0),(1512.4,'s7b',1),(1516.4,'s7c',0),(1522.8,'s7c',1)]),
 dict(pezzi=[(1258.6,1374.4),(1528.9,1684.6)], cue=[
   (1258.6,'s8a',None),(1299.5,'s8a',0),(1320.7,'s8a',1),(1336.8,'s8b',0),(1350.0,'s8b',1),
   (1528.9,'s8a',None),(1556.4,'s8a',0),(1568.7,'s8a',1),(1575.4,'s8b',0),(1581.6,'s8b',1),(1591.3,'s8b',None)]),
]
# --- approfondimenti animati (voce Kore), pillole, quiz ---
APPROF = {  # arg -> lista (nome voce, titolo, tipo)
 0: [("AP1a","Le tre forme a confronto","tabella"),("AP1b","I quattro livelli della rete di cura","scala")],
 1: [("AP2","Tolleranza e astinenza","ciclo")],
 2: [("AP3","La spirale del gioco","spirale")],
 3: [("AP4","Le quattro tipologie della IAD","tessere")],
 4: [("AP5","Chi può aiutare","catena")],
}
VOCI = {
 "BENV": "Benvenuti alla lezione di Psicologia. Oggi parliamo di adolescenza: disturbi e dipendenze. Il professore ci guida attraverso cinque argomenti: i disturbi del comportamento alimentare, le vecchie dipendenze da sostanze, il gioco d'azzardo patologico, la dipendenza da Internet, e la prevenzione e il supporto per le dipendenze digitali.",
 "AP1a": "Mettiamo a confronto le tre forme più diffuse dei disturbi del comportamento alimentare. Nell'anoressia nervosa si mangia pochissimo, per la paura di ingrassare e per una visione distorta del proprio corpo. Spesso manca la consapevolezza di quanto la malattia sia grave. Nella bulimia nervosa ci sono abbuffate incontrollabili. Seguono comportamenti compensatori per non aumentare di peso: il vomito autoindotto, l'abuso di lassativi o l'esercizio fisico estenuante. Nel disturbo da alimentazione incontrollata, in inglese binge eating disorder, ci sono le abbuffate ma senza metodi di compensazione. Per questo porta spesso al sovrappeso o all'obesità, con sentimenti di colpa e bassa autostima.",
 "AP1b": "Per curare i disturbi del comportamento alimentare, il sistema sanitario nazionale usa quattro livelli, in base alla gravità. Primo livello: il servizio ambulatoriale. Secondo livello: i centri diurni, con pasti assistiti. Terzo livello: il trattamento residenziale riabilitativo. Quarto livello, nei casi più acuti, con i parametri vitali compromessi: il ricovero ospedaliero con alimentazione artificiale. Più il disturbo è grave, più la cura è intensa. E ricorda: chiedere aiuto presto, anche prima del necessario, è sempre la scelta migliore.",
 "AP2": "Vediamo come funziona una dipendenza da sostanze. Prima c'è l'uso della sostanza. Con il tempo arriva la tolleranza: serve una quantità sempre maggiore per avere gli stessi effetti. Se l'uso si interrompe, compare l'astinenza: una sofferenza fisica e psicologica. L'interruzione può essere voluta, quando una persona decide di disintossicarsi, oppure forzata da altri, dai centri di assistenza o dalle famiglie. In ogni caso, è sempre meglio affidarsi ai professionisti. Tra i giovani, l'uso di queste sostanze nasce spesso dal desiderio di conformarsi al gruppo dei pari, per essere accettati.",
 "AP3": "Il gioco d'azzardo patologico è una spirale. All'inizio il giocatore perde la capacità di controllare l'impulso di giocare. Poi investe quantità crescenti di denaro, spesso all'insaputa della famiglia. Quando prova a smettere, compaiono ansia e irritabilità. Così la ricerca del rischio e della sfida prevale su qualsiasi logica di divertimento. Una volta si giocava a flipper nei bar. Oggi il gioco elettronico è sul cellulare: questo rende ancora più difficile accorgersi di chi sta soffrendo, e i giovani sono i più esposti.",
 "AP4": "La dipendenza da Internet ha quattro tipologie specifiche. La prima è la dipendenza cyberrelazionale: si sostituiscono i rapporti affettivi reali con amicizie virtuali. La seconda è il gioco d'azzardo online, che include i videogiochi e lo shopping compulsivo. La terza è la dipendenza da gioco al computer, con giochi di ruolo e di simulazione, in forma anonima e con identità fittizie. La quarta è il sovraccarico cognitivo, in inglese information overload: una navigazione compulsiva, alla costante ricerca di stimoli e di informazioni, che compromette la capacità decisionale.",
 "AP5": "Per prevenire e curare le dipendenze digitali serve un'alleanza educativa, che coinvolga la famiglia, la scuola, le associazioni e i mass media. Il primo passo sono i genitori e gli educatori, che colgono i campanelli d'allarme: perfezionismo, ossessione per il rendimento scolastico, isolamento nella propria stanza, cambiamenti improvvisi del comportamento e del sonno. Poi arriva la psicoterapia, in particolare quella cognitivo-comportamentale. Negli adulti si può aggiungere un trattamento con farmaci, sotto stretto controllo medico. Infine i servizi pubblici per le dipendenze, i SerD, offrono cure e riabilitazione gratuite.",
 "PILL": "Facciamo un riepilogo di quello che hai appena visto. Guarda lo schema e ripeti ad alta voce.",
}
SCHEMI = {  # arg -> righe (testo breve a schermo; la voce le dice in ordine)
 0: ["DCA: anomala relazione con il cibo","Anoressia nervosa: restrizione del cibo, fobia di ingrassare","Bulimia nervosa: abbuffate e comportamenti compensatori","Alimentazione incontrollata: abbuffate senza compensazione","Cause: predisponenti, socio-culturali, precipitanti, perpetuanti","Cura: 4 livelli, dall'ambulatorio al ricovero"],
 1: ["Dipendenza: legame di sottomissione a una sostanza","Tolleranza: servono dosi sempre maggiori","Astinenza: sofferenza fisica e psicologica","Sostanze legali: tabacco e alcol","Sostanze illegali: cocaina, eroina, ecstasy"],
 2: ["GAP: dipendenza comportamentale, non da sostanza","Il giocatore perde il controllo e rincorre le perdite","Rischio online: accesso anonimo e continuo","Segnali: isolamento, calo a scuola, sbalzi d'umore, bugie sul denaro"],
 3: ["IAD: dipendenza da Internet","Studiosi: Ivan Goldberg e Kimberly Young","Sintomi: assuefazione e astinenza","Quattro tipologie: cyberrelazionale, gioco d'azzardo online, gioco al computer, sovraccarico cognitivo"],
 4: ["Genitori ed educatori: osservano e colgono i segnali","Psicoterapia cognitivo-comportamentale","Adulti: psicofarmaci sotto controllo medico","SerD: servizi pubblici gratuiti per le dipendenze"],
}
VOCI.update({
 "S1": "Disturbi del comportamento alimentare: una relazione anomala con il cibo. Anoressia nervosa: restrizione del cibo e fobia di ingrassare. Bulimia nervosa: abbuffate e comportamenti compensatori. Alimentazione incontrollata: abbuffate senza compensazione. Le cause: fattori predisponenti, socio-culturali, precipitanti e perpetuanti. La cura: quattro livelli, dall'ambulatorio al ricovero.",
 "S2": "Dipendenza: un legame di sottomissione a una sostanza. Tolleranza: servono dosi sempre maggiori. Astinenza: sofferenza fisica e psicologica. Sostanze legali: tabacco e alcol. Sostanze illegali: cocaina, eroina ed ecstasy.",
 "S3": "Gioco d'azzardo patologico: una dipendenza comportamentale, non da sostanza. Il giocatore perde il controllo e rincorre le perdite. Online il rischio cresce: accesso anonimo e continuo. I segnali: isolamento, calo a scuola, sbalzi d'umore e bugie sul denaro.",
 "S4": "Dipendenza da Internet. Gli studiosi: Ivan Goldberg e Kimberly Young. I sintomi: assuefazione e astinenza. Quattro tipologie: cyberrelazionale, gioco d'azzardo online, gioco al computer e sovraccarico cognitivo.",
 "S5": "Genitori ed educatori osservano e colgono i segnali. La cura è la psicoterapia cognitivo-comportamentale. Per gli adulti, anche psicofarmaci, sotto controllo medico. E i SerD sono servizi pubblici e gratuiti per le dipendenze.",
 "GLOSS": "Ripassiamo le parole chiave. DCA: disturbi del comportamento alimentare. Anoressia nervosa: restrizione drastica del cibo per la fobia di ingrassare. Bulimia nervosa: abbuffate seguite da comportamenti compensatori. Pro-ana e pro-mia: community online che incitano al digiuno. Tolleranza: serve una dose sempre maggiore. Astinenza: sofferenza quando si interrompe l'uso. GAP: gioco d'azzardo patologico, detto anche ludopatia. IAD: Internet addiction disorders, cioè dipendenza da Internet. Sovraccarico cognitivo: navigazione compulsiva alla ricerca di informazioni. SerD: servizi pubblici per le dipendenze.",
 "MAPPA": "Ecco la mappa dei disagi adolescenziali. Al centro, i disagi adolescenziali. Primo ramo: DCA, disturbo del comportamento alimentare. I fattori scatenanti sono il perfezionismo e la cura maniacale di sé. Secondo ramo: GAP, gioco d'azzardo patologico, o ludopatia. I fattori scatenanti sono la voglia di rischiare e la scommessa su una vittoria dopo una perdita. Terzo ramo: IAD, dipendenza da Internet. Porta a navigazione compulsiva, isolamento e relazioni solo online.",
 "RIEP": "Ripassiamo insieme ciò che abbiamo imparato. Primo: i disturbi del comportamento alimentare, con le loro cause e i quattro livelli di cura. Secondo: le vecchie dipendenze da sostanze, con tolleranza e astinenza. Terzo: il gioco d'azzardo patologico, una dipendenza comportamentale. Quarto: la dipendenza da Internet e le sue quattro tipologie. Quinto: la prevenzione, con la famiglia, la psicoterapia e i servizi pubblici per le dipendenze.",
 "COMPITI": "Primo compito. Definisci i disturbi del comportamento alimentare, DCA, e descrivi le caratteristiche delle tre forme più diffuse: anoressia nervosa, bulimia nervosa e disturbo da alimentazione incontrollata, analizzando anche i principali fattori di rischio, i campanelli d'allarme, i pericoli legati al web e i livelli della rete di cura. Secondo compito. Spiega il concetto generale di dipendenza soffermandoti sui sintomi di tolleranza e astinenza, e confronta le caratteristiche delle vecchie dipendenze da sostanze, legali e illegali, con quelle delle nuove dipendenze comportamentali. Terzo compito. Analizza il fenomeno del gioco d'azzardo patologico, GAP, illustrando in che modo si manifesta come malattia, quali rischi comporta la diffusione del gioco online nell'era digitale e quali sono i principali segnali di allarme osservabili nei giovani. Quarto compito. Descrivi la dipendenza da Internet, IAD, indicando gli studiosi che l'hanno analizzata, i meccanismi di base. Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.",
})
GLOSSARIO = [("DCA","disturbi del comportamento alimentare"),("Anoressia nervosa","restrizione drastica del cibo per la fobia di ingrassare"),("Bulimia nervosa","abbuffate seguite da comportamenti compensatori"),("Pro-ana e pro-mia","community online che incitano al digiuno"),("Tolleranza","serve una dose sempre maggiore per lo stesso effetto"),("Astinenza","sofferenza fisica e psicologica quando si interrompe l'uso"),("GAP","gioco d'azzardo patologico (ludopatia)"),("IAD","Internet addiction disorders: dipendenza da Internet"),("Sovraccarico cognitivo","navigazione compulsiva alla ricerca di informazioni"),("SerD","servizi pubblici per le dipendenze")]
COMPITI = [
 "Definisci i disturbi del comportamento alimentare (DCA) e descrivi le caratteristiche delle tre forme più diffuse (anoressia nervosa, bulimia nervosa e disturbo da alimentazione incontrollata), analizzando anche i principali fattori di rischio, i campanelli d'allarme, i pericoli legati al web e i livelli della rete di cura.",
 "Spiega il concetto generale di dipendenza soffermandoti sui sintomi di tolleranza e astinenza, e confronta le caratteristiche delle vecchie dipendenze da sostanze (legali e illegali) con quelle delle nuove dipendenze comportamentali.",
 "Analizza il fenomeno del gioco d'azzardo patologico (GAP), illustrando in che modo si manifesta come malattia, quali rischi comporta la diffusione del gioco online nell'era digitale e quali sono i principali segnali di allarme osservabili nei giovani.",
 "Descrivi la dipendenza da Internet (IAD), indicando gli studiosi che l'hanno analizzata, i meccanismi di base",
]
# quiz: 5 domande per argomento (la prima risposta è la corretta; l'ordine si mescola alla consegna)
QUIZ = [
 [("Tra quali anni le restrizioni per il Covid-19 e la didattica a distanza hanno intensificato DCA, GAP e IAD?","Tra il 2020 e il 2022","Tra il 2010 e il 2012","Tra il 2025 e il 2027","Tra il 1998 e il 2000"),
  ("Quale caratteristica distingue l'anoressia nervosa?","Restrizione drastica del cibo per la fobia di ingrassare e una visione distorta del corpo","Abbuffate seguite da vomito indotto","Abbuffate compulsive senza compensazione","Un'eccessiva passione per la cucina"),
  ("Che cosa distingue il disturbo da alimentazione incontrollata dalla bulimia nervosa?","Le abbuffate non sono seguite da comportamenti di compensazione","Non ci sono abbuffate","Si manifesta solo con il digiuno","Compare solo negli uomini"),
  ("Quali sono i quattro tipi di fattori di rischio dei DCA indicati dal docente?","Predisponenti, socio-culturali, precipitanti e perpetuanti","Solo genetici","Solo scolastici","Solo economici"),
  ("In quanti livelli di gravità si articola la rete di cura dei DCA?","Quattro: ambulatorio, centro diurno, trattamento residenziale e ricovero","Due: casa e ospedale","Tre: famiglia, scuola e lavoro","Uno solo: il ricovero")],
 [("Che cos'è la tolleranza?","La necessità di aumentare la quantità per avere gli stessi effetti","La capacità di sopportare le critiche","Il rispetto delle opinioni altrui","La sofferenza che compare quando si smette"),
  ("Che cos'è l'astinenza?","Sofferenza fisica e psicologica quando si interrompe l'uso","Il desiderio di aumentare la dose","L'abitudine a bere in compagnia","Una cura approvata dai medici"),
  ("Quali sono due sostanze legali citate dal docente?","Tabacco e alcol","Cocaina ed eroina","Ecstasy e cocaina","Eroina e alcol"),
  ("Come sono classificate le droghe illegali?","In base alla loro pericolosità","In base al prezzo","In base al paese di origine","In base al colore"),
  ("Che cosa spinge spesso i giovani all'uso improprio di queste sostanze?","Il desiderio di conformarsi al gruppo dei pari","L'obbligo imposto dalla scuola","La prescrizione del medico","La pubblicità in televisione")],
 [("Perché il gioco d'azzardo patologico è una dipendenza «nuova»?","Non è legato a una sostanza ma a un comportamento incontrollabile","Perché esiste solo dal 2020","Perché riguarda solo gli adulti","Perché è causato da un farmaco"),
  ("Un altro nome del gioco d'azzardo patologico è:","Ludopatia","Anoressia","Astinenza","Assuefazione"),
  ("Che cosa fa il giocatore patologico?","Perde il controllo e investe denaro per rincorrere le perdite","Smette appena perde","Gioca solo con i soldi che ha vinto","Gioca solo in compagnia"),
  ("Quale rischio porta la diffusione dei giochi online?","Un accesso anonimo e continuo per i giovani","Nessun rischio nuovo","La sparizione del gioco d'azzardo","Il solo gioco in sala"),
  ("Quale è un segnale di allarme nei giovani?","Isolamento in camera, calo del rendimento scolastico, sbalzi d'umore e bugie sul denaro","Voti sempre più alti","Più tempo con gli amici","Maggiore sonno e serenità")],
 [("A quale periodo risalgono i primi studi sulla IAD?","Alla fine degli anni Novanta","Al Medioevo","Agli anni Cinquanta","Al 2022"),
  ("Che cosa descrive la IAD?","Il bisogno incontrollabile di essere costantemente connessi alla rete","La paura di usare il computer","La passione per lo studio","Un virus informatico"),
  ("Quali sintomi presenta la IAD, come le altre dipendenze?","Assuefazione e astinenza","Solo stanchezza","Solo allegria","Nessun sintomo"),
  ("Che cos'è la dipendenza cyberrelazionale?","Relazioni nate esclusivamente online, trascurando i contatti reali","Una passione per i videogiochi di ruolo","Lo shopping compulsivo","La ricerca continua di informazioni"),
  ("Che cos'è il sovraccarico cognitivo?","Una navigazione compulsiva alla ricerca continua di informazioni","Un eccesso di studio a scuola","La memoria troppo lunga","Un gioco di simulazione")],
 [("Che cosa devono fare i genitori per prevenire i disagi?","Osservare i comportamenti quotidiani dei figli per cogliere i disagi in tempo","Controllare solo i voti","Evitare di parlare del problema","Aspettare che passi da solo"),
  ("Qual è lo strumento principale per modificare i comportamenti profondi?","La psicoterapia cognitivo-comportamentale","Il digiuno","Il silenzio","L'isolamento"),
  ("Quando si possono associare gli psicofarmaci?","Nei casi più gravi e negli adulti, sotto stretto controllo medico","Sempre e per tutti, senza medico","Mai, in nessun caso","Solo ai bambini"),
  ("Che cosa offrono i SerD, i servizi pubblici per le dipendenze?","Informazioni, cure e riabilitazione gratuita","Solo informazioni a pagamento","Solo ricoveri a pagamento","Nessun servizio ai giovani"),
  ("Chi deve collaborare in un'alleanza terapeutica ed educativa globale?","Famiglia, scuola, associazioni e mass media","Solo i medici","Solo gli amici","Solo i social network")],
]
