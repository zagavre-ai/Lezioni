# RAPPORTO_REVISIONE · Ideazione, progettazione e industrializzazione dei prodotti di moda · «Il ’600 europeo»

## Correzioni 28/12 (video v2: `Ideazione_Lez17_Parte1_1080p_v2.mp4`)
**Difetto BLOCCANTE (Parte 1): nei 5 quiz e nella verifica di sbarramento il video mostrava la risposta giusta in verde e la riga «✓ Risposta corretta: …».**
- Verificato vero con i fotogrammi: in ogni domanda dei 5 quiz (Q1–Q5, 5 domande da 15 s ciascuna, rivelazione per 6 s) e nelle 7 domande della verifica (rivelazione per 7 s ciascuna) compariva la soluzione.
- Corretto: ho sostituito solo i fotogrammi della rivelazione con fotogrammi della stessa scheda nello stato neutro (opzioni tutte uguali, nessuna riga gialla). Lo sfondo blu animato è periodico (157 fotogrammi = 5,233 s), quindi ogni fotogramma sostituito ha lo sfondo giusto e il movimento continua senza salti. Nell'ultima domanda di ogni scheda, dove la scheda sfuma al blu scuro, ho applicato la stessa dissolvenza (stimata dall'originale) al fotogramma neutro. L'audio è identico all'originale (copiato, con gli stessi tempi: nessun ritocco al jingle, alle voci, né al sincrono).
- Ricodificati solo i tratti dei 5 quiz e della verifica (x264 veryfast, CRF 20 come la v1); il resto del video è copiato senza ricodifica (stessi pacchetti). Fotogrammi 110 595, durata 3686,60 s come prima: **le soste della pagina non cambiano**, non serve `soste_*.json`. `.vtt` identico (tempi invariati), copiato come `_v2`.
- Controllo sul video nuovo: rilevazione automatica di verde e di riga gialla in basso su tutte le schede quiz e sulla verifica (10 fotogrammi/s): zero fotogrammi con soluzione. Ho guardato i fogli di fotogrammi dell'ultimo tratto di Q1 e Q5.
- Difetto introdotto e poi tolto durante la correzione: in 5 schede un singolo fotogramma della dissolvenza finale era verdastro (stima della dissolvenza sbagliata sui colori). Corretto interpolando i fotogrammi vicini; ricontrollato con le medie di colore degli ultimi 60 fotogrammi di ogni scheda (nessun salto), e guardato il foglio di Q5.
- **Non verificato:** non ho riascoltato né confrontato l'audio dopo il rimontaggio (è la stessa traccia AAC dell'originale, copiata senza ricodifica; verificati numero di pacchetti 172 539 e i 6 salti di tempo che aveva già l'originale). Non ho guardato ogni singola domanda della verifica una per una: controllo fatto con la rilevazione automatica e con campioni. CRF 20 (non 19) come la v1.
- Non toccato: tutti gli altri difetti della lezione (nessuno era segnato bloccante per la Parte 1 oltre a questo).
Tag: moda-ideazione-III-IV-lez17 · Prof.ssa Caputi · 1 Parte (61,4 min, 353 MB, cioè 337 MiB)

## Esito dei controlli
- `controllo_rapido.py` sul video FINALE: **ESITO OK** (json e foglio dei fotogrammi in consegna; foglio guardato). −16,4 LUFS, picco −2,1 dBTP, nessuna pausa muta oltre 2,5 s, nessuna schermata ferma oltre 3 minuti, piè di pagina senza nome del docente, schede in blu a tutto schermo, titolo in copertina 2/2 parole.
- Fotogrammi 110 595 contro 110 598 attesi (3 in meno, 0,1 s): arrotondamento dei pezzi. Una sola codifica x264 veryfast, AAC 192k 48 kHz.
- **Deviazione dalla regola:** CRF **20** invece di 19. Con CRF 19 il video pesava 419 MB (le schede blu animate costano molto); con 20 pesa 353 MB. Se la master vuole il 19 bisogna rendere più leggere le schede blu e ricodificare.
- Scatto del quiz (`controllo_jingle.py`, riferimento `kit/suoni/quiz.wav`): scarto +0,022…+0,036 s sui 5 quiz (tolleranza dello strumento 0,05 s; la regola dice 0,0 s: **non raggiunto**). Il jingle della verifica non è stato controllato.
- `controllo_finale.py`: durata, fotogrammi, peso, formato OK. Volume del parlato −15,5 LUFS OK. Segnala 242 «fermi immagine» nei pezzi del docente: **falsi positivi**. Il tondo della prof è video vivo preso dall'originale; ho misurato 56 fotogrammi consecutivi (50,3–52,2 s) e nessuno è identico (differenza media 0,06–0,49). La slide dietro è fissa per costruzione, come nel modello Gonna. Lo stesso strumento dice «quiz: jingle non trovato» (non trova il suo file) e sottotitoli con attacco entro 0,3 s: 73% su 11 punti verificabili: **da guardare**.
- Volume finale da una seconda passata sull'audio (loudnorm dinamico, picco −3,2 dBTP) per evitare il picco +3,8 dBTP dell'unione.
- Timbro (rapporto acuti >4 kHz / sopra 100 Hz) misurato sul parlato: A1 finale −10,7 dB contro −10,5 dell'originale; A3 −9,7 contro −9,3. Dentro −9…−20.
- Controllo separato del §11: eseguito da un agente diverso da chi ha montato (leggero, sui file di consegna). Difetti trovati e corretti: collegamenti delle mappe 1, 3 e 4 (la docente collega radice → intestazione → elenco; da noi la linea passava dietro l'elenco), piè di pagina che toccava i riquadri delle mappe, titolo della domanda 6 della verifica a contatto con la prima risposta, strato di testo della dispensa con «?» al posto dell'apostrofo e pagine mappa senza testo esatto. Dopo le correzioni ho guardato io le mappe 1, 3 e 4 ridisegnate: **non è stato rifatto un secondo controllo dell'agente separato** sulle mappe corrette.
- Mappe, controllo «al millesimo» (agente separato, a vista, PNG docente contro la nostra versione): parole identiche in tutte e 5 (nessuna parola mancante, aggiunta o cambiata; scarti solo tipografici: apostrofo curvo ’600 e Trent’anni; «Uomo/Donna» e «Balenciaga» in grassetto da noi). Il confronto è visivo, **non una misura in pixel** (rette entro 1,5 px, curve entro 2 px): **non fatta**. Scritte delle mappe 34 px nel video; PDF vettoriale (0 immagini).

## Fine di ogni pezzo della docente (ultime parole, frase finita)
Minuti sul video finale. Tutte le frasi finiscono con il punto sulla trascrizione del video finale.
| Pezzo | Inizio | Prime parole | Fine | Ultime parole | Frase finita |
|---|---|---|---|---|---|
| Introduzione | 0:41 | Dopo aver trattato il costume barocco | 2:32 | …con ciò che la circonda. | sì |
| Argomento 1 | 2:38 (nel pezzo) | In questa sezione epocale, quindi sempre | 12:49 | …proprio la creazione di Madame Bemberg nel 1939. | sì |
| Argomento 2 | 16:52 | Per quanto riguarda invece la storia | 21:31 | …era la moda caratteristica invece della corte spagnola. | sì |
| Argomento 3 | 25:03 | Per quanto riguarda il territorio inglese | 33:19 | …mostrano la realizzazione di questa sottosuola in cuoio. | sì |
| Argomento 4 | 37:11 | Per quanto riguarda invece la Francia, | 45:32 | …delle acconciature molto elevate e soprattutto molto sofisticate. | sì |
| Argomento 5 | 49:41 | Per quanto riguarda invece uno sguardo | 50:58 | …poi riproporle appunto all'interno di una chiave moderna. | sì |
(Tabella grezza con i minuti rispetto al video: `tabella_fini_docente.md`.) Non ho riascoltato i tagli.

## Struttura
Sigla (15 s) · copertina con voce di benvenuto · introduzione della docente (1,9 min) · 5 argomenti (Spagna, Olanda, Inghilterra, Francia, reinterpretazione contemporanea), ciascuno con titolo, docente nel tondo con card, approfondimento animato Kore con «Lo sapevi?», mappa della docente ridisegnata e costruita ramo per ramo, pillola di ripasso, quiz da 5 domande · glossario · ripasso finale · verifica di sbarramento (7 domande del test Excel della docente, soglia 80%, cioè 6 su 7) · sigla finale con avviso diritti · intro «Compiti» · compiti letti da Kore. Una sola Parte: 61,4 min (oltre 60, sotto 65).
- **Mappa finale della lezione:** la docente non ne ha fatta una. Il ripasso finale mostra le 5 mappe in miniatura, una alla volta, con la voce.
- **Titoli-domanda delle mappe** scritti da noi con parole della docente (non ne ha dati): 1 «Quali caratteristiche definivano la moda della corte spagnola nel Seicento?» · 2 «In che modo la borghesia olandese contrappose il proprio stile alla rigidità spagnola?» · 3 «Quali differenze dividevano i cavalieri e i puritani sotto Carlo I Stuart?» · 4 «Quali novità caratterizzarono la moda francese sotto Luigi XIV?» · 5 «Come si reinterpreta oggi il costume del Seicento?». Colori BES assegnati da noi (la docente ha altri colori).
- Titolo della lezione in copertina: «Il ’600 europeo» (titolo del file e dei compiti della docente).
- Compiti: `compiti.json` con i 5 compiti della docente (parole sue).
- Quiz da 5 domande per argomento (testi miei, dal materiale della docente): approvazione della master. L'agente separato li ha trovati sostenuti dalle slide; i quiz hanno 2 domande deboli (Q5 d.2: la risposta giusta è l'unico stilista tra i distrattori; Q1 d.2: l'unica risposta di una parola, «El rabado»). Alcuni dettagli sono solo nelle slide e non nel parlato (criade, organza, 1630, pelliccia sintetica).
- Le risposte giuste della verifica ruotano con un ciclo prevedibile (2ª, 4ª, 6ª): da mescolare se la master vuole.

## Anomalie nel materiale della docente (riportate come le dice lei, non toccate)
- «gravitazione universale nel 1682» (slide).
- Enrico IV «1594–1610».
- «el rabado» (in spagnolo di solito «el rebato»), tenuto come lo scrive lei.
- La slide 1 contiene «fashion design» (citazione, tenuta).
- Mappa 1, «Contesto»: «Trasferimento della corte francese a Versailles» tenuto come lo scrive lei.
- La slide 4 (disegni di camicie) praticamente non è mostrata nel video originale: non c'è.
- La docente parafrasa le slide: le card sono le frasi delle slide, accese quando la docente dice la frase corrispondente (assegnazione fatta a mano frase per frase).

## Refusi corretti nelle nostre slide, dispensa e mappe (da ricontrollare dalla master)
«dotati di tacco … protetti» → «dotate … protette»; «padri pellegrini» → «Padri Pellegrini»; «trent'anni» → «Trent'anni»; virgola finale della frase di Hamilton/Endymion Porter → punto; iniziali minuscole degli elenchi → maiuscole; ‘600 → ’600; punto finale mancante sulle card.

## Tagli proposti (NON fatti: decide Sara)
Esitazioni: «Uh.» a 5:48 e «Uh» a 12:00 (argomento 1), «ehm» a 39:07 (argomento 4). Pause della docente oltre 1,2 s accorciate a 0,6 s solo tra due frasi: 12 in tutto (argomento 1: 2; 2: 3; 3: 4; 4: 2; 5: 1; introduzione: 0), tutte indicate nei file `prof_*.json` interni. Non ho tagliato ripetizioni né esitazioni.

## Immagini e fonti
- 11 acquerelli «da stilista» generati dalla master (`immagini.json`): usati la copertina e i 5 approfondimenti; gli altri 5 (Olanda donna, Inghilterra puritani, Francia donna/moschettiere, Spagna uomo) non sono stati usati. `IMG_FRANCIA_F` mi sembra più settecentesca che di Luigi XIV: l'ho segnalato alla master.
- Immagini della docente: prese dal suo file e ingrandite con Lanczos e nitidezza (non rigenerate). Ne restano di piccole: slide 3 (345×743), 12, 14, 15, 17, 20. Nessuna immagine presa da Wikimedia Commons: non ho potuto identificare con certezza le opere (**non fatto**).
- Nessun ritratto fotografico scaricato dal web.

## Voci Kore (19 + VERIFICA)
- Le 19 voci sono state trascritte e confrontate con i testi: numeri e anni giusti (in lettere nel testo, in cifre nella trascrizione). Ampiezza nei primi/ultimi 50 ms: 0,000 su tutte (misurata sul wav, sotto 0,03).
- **Da riascoltare:** nomi stranieri che la trascrizione automatica rende diversi (tambour, rhingrave, justaucorps, à la Fontanges, engageantes, criade, vlieger, Bemberg, canons, robe-manteau, deshabillé, brandebourgs, el rabado). Parole che la trascrizione non trova e che possono essere omissioni vere: M2 «colletti piatti», M3 «colletti» e «corpetti», M4 «cappa» e «contesto», M1 «cappa», A1 «perché» e «piatta davanti», gli ordinali «quarto»/«quinto» in P1, P2, P5. Non ho riascoltato nessuna voce.
- Il nome della docente non compare in nessuna voce né in nessuna scheda animata (solo nella fascia gialla).
- Nel montaggio ogni voce ha una dissolvenza in entrata di 30 ms; l'uscita di 20–40 ms è data dalle dissolvenze del pezzo.

## Dispensa e PDF delle mappe
- `Dispensa_A4_Parte1.pdf`: 110 pagine A4 orizzontale, copertina con solo materia e titolo, stesse schermate del video, piè di pagina «materia · Pagina N». Strato di testo invisibile: per le pagine della docente il testo esatto delle card; per le mappe il testo dei dati; **per le altre schede (quiz, glossario, verifica, approfondimenti…) è un riconoscimento automatico** (può avere piccoli errori).
- Nelle pagine di quiz e verifica il numero in basso è lo stesso per tutte le domande della scheda (come nel video).
- `Mappe_A4_Parte1.pdf`: copertina con «MAPPE», materia e titolo + le 5 mappe in vettoriale.

## Non verificato / da fare dalla master
- Voci riascoltate: no. Sincrono labbra misurato: no (audio e video della docente sono tagliati insieme dalla stessa sorgente, ma non ho misurato lo scarto). Nessun secondo giro dell'agente separato dopo le correzioni. Controllo in pixel delle mappe: no.
- Sottotitoli `.vtt`: fatti con la trascrizione automatica del video finale e una tabella di termini corretti (verdugale, gorgiera, tambour, Bemberg, Rhingrave, ecc.): **non rivisti riga per riga**; solo sulla voce della docente.
- `scheda_pubblicazione_Parte1.json`: quiz scatto a +0,5 s; la verifica è indicata nella timeline come «Verifica di sbarramento».
- Più di 60 s su una sola card: introduzione (circa 70 s) e card su Balenciaga (circa 85 s) (non bloccante).
- Ritmo Caputi (max 90 s di schermo fermo): non controllato in modo automatico. Gli approfondimenti animati sono 5, uno per argomento; non ho inserito altri inserti Kore dopo le parti tecniche.

## Decisioni per la master
1. CRF 20 invece di 19 (peso 353 MB); confermare.
2. Titoli-domanda delle mappe e colori BES (sopra).
3. Quiz da approvare; riascoltare le voci elencate.
4. Immagini piccole della docente: valutare sostituzione solo se identificate con certezza.
