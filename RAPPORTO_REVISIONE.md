# Rapporto di revisione · La ristorazione (Laboratorio dei servizi enogastronomici - Settore Cucina)

Lezione 9, Prof.ssa Piera Caputi, modello «Gonna». Ricostruita da zero (la versione di novembre era nel vecchio modello). Due Parti.

## Consegna
- `LabCucina_Lez9_Parte1_1080p.mp4` e `LabCucina_Lez9_Parte2_1080p.mp4` a pezzi da 90 MB (`.part-00`, `.part-01`), con `sha256_*.txt`. Per ricomporre: `cat LabCucina_Lez9_Parte1_1080p.mp4.part-* > LabCucina_Lez9_Parte1_1080p.mp4`.
- Sottotitoli `.vtt` (fatti sul video finale, spenti all'avvio).
- `timeline_Parte1.json`, `timeline_Parte2.json`, `scheda_pubblicazione_Parte1.json`, `scheda_pubblicazione_Parte2.json` (la Parte 2 contiene anche la verifica di sbarramento).
- `quiz_argomenti.json` (4 quiz da 5 domande, **testi da approvare dalla master**), `verifica_finale.json` (10 domande dall'Excel della prof, tutte le risposte).
- `foglio_fotogrammi_*.jpg` e `controllo_rapido_*.json` per ogni Parte.
- `LabCucina_Lez9_dispensa_A4.pdf` (112 pagine, strato di testo invisibile) e `LabCucina_Lez9_mappe_A4.pdf` (copertina con «MAPPE» + 4 mappe).
- `tabella_tagli.md`, `montaggio/` (codice e dati, senza video).
- **Compiti: nessuno**. Nello zip della prof non ci sono compiti, quindi niente `compiti.json`, niente intro «Compiti».

## Misure
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | 40.15 min | 41.47 min |
| Formato | 1920x1080 30/1 | 1920x1080 30/1 |
| Peso | 124 MB | 151 MB |
| Volume | -16.2 LUFS | -16.2 LUFS |
| Picco | -1.5 dBTP | -1.4 dBTP |
| Pause mute oltre 2,5 s | 0 | 0 |
| Fotogrammi / durata×30 | 72276 / 2409.20×30 = 72276 | 74642 / 2488.07×30 = 74642 |
| Jingle quiz (scarto da +0,5 s) | Q1 atteso 1137.500 trovato 1137.500 scarto +0.000 OK; Q2 atteso 2400.970 trovato 2400.967 scarto -0.003 OK | Q3 atteso 1175.670 trovato 1175.667 scarto -0.003 OK; Q4 atteso 2333.200 trovato 2333.200 scarto +0.000 OK |
| Controllo rapido | OK | OK |
| Timbro voce prof (acuti >4 kHz meno >100 Hz): originale → finale | -10.85 → -14.23 dB | -7.85 → -9.6 dB |

Totale 81,6 minuti: oltre i 65, quindi due Parti. **Ogni Parte dura circa 40 minuti, meno dei 50 richiesti**: il materiale della prof (65 minuti di registrazione, 27 slide) non basta per riempirne di più e non ho allungato né inventato.

## Voce della prof e tagli
- Parole mai toccate. Tagliate solo le pause oltre 1,2 s, accorciate a 0,6 s, solo tra due frasi (in tutto 5,7 s su 65 minuti: pochissime pause lunghe). Nessun'altra pulizia di esitazioni o ripetizioni: **proposta** (decide Sara): togliere i «diciamo», «quindi» e le ripetizioni più lunghe, che non ho toccato.
- Ogni pezzo comincia e finisce su una frase intera, con taglio nel punto più silenzioso. Tabella (inizio/fine nel video, ultime parole, frase finita): `tabella_tagli.md`, riportata qui sotto. Le ultime parole sono quelle della trascrizione automatica (può avere errori di ortografia).
- Audio: filtro dei bassi (70 Hz), riduzione leggera del rumore, livello adattato lentamente (AGC) e −16 LUFS. **Attenzione:** la registrazione originale cambia dal minuto 31:11 in poi (parte finale dell'argomento 2 e tutto il resto): il livello sale di circa 12 dB e **la sorgente è già saturata** (picchi oltre 0 dBFS nel file originale). Abbiamo ridotto il livello, ma la distorsione è nella sorgente e resta. Il timbro della Parte 2 era già −7,9 dB nell'originale (più brillante della soglia −9): ho abbassato di 2 dB gli acuti sopra 4 kHz (finale -9.6 dB); nella Parte 1 ho alzato di 2 dB gli acuti (le prime registrazioni sono più scure, circa −21 dB). I numeri «finale» sono misurati dopo il livellamento, quindi non sono confrontabili uno a uno con l'originale. Mai sotto −25 dB.
- Sincronismo labbra-voce: video e audio sono tagliati dagli stessi intervalli dell'originale e hanno lo stesso numero di fotogrammi; **non misurato con uno strumento sulle labbra**.
- La prof appare nel suo tondo (webcam originale, ritagliata e ripulita), nella colonna destra, con la fascia gialla «Prof.ssa Piera Caputi» e la materia. Il tondo originale è di soli 62 px: l'ho mostrato a 128 px (circa 2 volte), quindi è morbido. Nell'introduzione animata (sigla, copertina, argomenti) non compare.

## Slide, mappe, voci
- 200 card dalle frasi del PDF della prof, allineate al parlato con un allineamento automatico; al massimo 3 per slide, testo 40 px, bordo giallo sulla card in corso. **Sincronia ±1 s non verificata su 10 punti**: ho provato un confronto parola per parola su 10 card a campione, ma le card sono frasi del PDF, spesso parafrasate dalla prof, e il confronto è risultato confermato solo su 4 su 10. 29 card non avevano corrispondenza e sono interpolate. Da controllare a occhio.
- Abbreviazioni rispiegate a ogni slide (ASL, LARN, SCIA, INPS, INAIL, SAB, IVA, UNI/PdR).
- Mappe: le 4 della prof ridisegnate in vettoriale, stesse parole e struttura, colori BES con legenda, costruite ramo per ramo con la voce, ferme 4 s. **Nessuna ha come titolo una domanda**: ne ho scritta una con le sue parole per ciascuna. Le mappe 3 e 4 compaiono entrambe dopo l'argomento 4, e la mappa 3 (catering, banqueting, eventi) riassume anche l'argomento 3, che si chiude solo con pillola e quiz.
- Approfondimenti animati (4, voce Kore, solo dal materiale della prof): confronto commerciale/collettiva, catena del caldo e del freddo, obblighi per aprire un'attività di banqueting, disposizione dei tavoli del buffet. Dopo ciascuno la scheda «Ora torniamo dalla professoressa».
- Voci: 21 voci Kore ricevute. **APPROF_1 e APPROF_3 avevano in testa le istruzioni di stile lette a voce** («dizione italiana cristallina, timbro luminoso…», in APPROF_3 anche «BES e DSA»): ho tolto i primi 17 s (originali in `montaggio/vox_orig`). In APPROF_3 la trascrizione mostra anche «servir.» dopo «autorizzazioni» e «aver.» prima di «lavorato»: non ascoltate all'orecchio, da verificare. Trascritte e confrontate con il testo: differenze solo di numeri in cifre e nomi (ad es. «cook and hold»); bordi finali sotto 0,03 secondo il controllo della master. Non ho ascoltato le voci.
- Acquerelli: 10 immagini della master (1376×768). Usate: copertina, approfondimenti. Non verificata a occhio ciascuna.
- Sottotitoli: dalla trascrizione automatica della prof, con termini corretti sul PDF; non riletti per intero.
- Transizioni: a ogni cambio di pezzo dissolvenza di 0,6 s (sui fotogrammi fermi) con `trans.wav`, sempre nel silenzio del parlato; nessun taglio secco.
- Quiz e verifica: nel video una scheda con jingle; domande nel player (`scheda_pubblicazione`). **Il quiz non è stato approvato dalla master** (ho scritto io le domande dal materiale della prof).

## Anomalie e refusi (per la master / Sara)
- **Nome della materia**: il PDF della prof scrive «Laboratorio dei servizi enogastronomici - Settore Cucina», il file di avvio «Laboratori enogastronomici cucina». Ho usato quello del PDF; la sigla del kit (15 s) non mostra il nome della materia.
- **Temperatura**: a voce la prof dice (secondo la trascrizione automatica) «75 °C» alla temperatura di servizio dopo la rigenerazione; il PDF scrive +65 °C. Le card e l'approfondimento usano il PDF (+65 °C; rigenerazione circa +80 °C). Da ricontrollare con la prof.
- Refusi corretti nelle nostre slide: «autoprodotte» → «autoprodotti», «michelin» → «Michelin», «uni/pdr» → «UNI/PdR», «federazione italiana cuochi» → «Federazione Italiana Cuochi», «lady chef» → «Lady Chef», «gran bretagna» → «Gran Bretagna», «nord europa e america» → «Nord Europa e America», «dell'europa centrale» → «dell'Europa centrale». Nelle mappe e nei testi delle voci già scritti giusti. Da ricontrollare.
- Excel della prof: 10 domande, 1 risposta giusta e 5 sbagliate ciascuna (tenute tutte). Il tema colazioni (domanda 9) è nel PDF.
- Nel modello «Gonna» il piè di pagina porta il nome della prof: non l'ho messo (CLAUDE.md vince): solo materia e «Pagina N». Nelle schede blu e nelle mappe non c'è il numero di pagina.
- Sigla finale: è quella del kit con «Grazie per l'attenzione» e l'avviso dei diritti, con audio.

## Controllo dell'agente separato (leggero)
Nessun difetto bloccante verificabile. Segnalati: (1) **ordine delle mappe**: le mappe 3 e 4 sono montate di seguito dopo l'argomento 4, quindi l'argomento 3 va da pillola a quiz senza mappa (scelta dichiarata sopra, perché la mappa 3 della prof comprende anche i buffet dell'argomento 4; se la master preferisce la mappa 3 prima della pillola dell'argomento 3, si sposta e si ricodifica la Parte 2); (2) la foto nel tondo cambia tono a 35:58 e 37:38 della Parte 1 (webcam originale); (3) in alcune slide (Parte 1 19:14 e 34:17; Parte 2 7:46 e 14:41) il titolo su 2 righe è vicino alla card sotto. Non verificabili dai file: sigla finale (visto un solo fotogramma), card singola oltre 60 s, mappe a 34 px.

## Non verificato
- Voci all'ascolto; acquerelli uno a uno; sincronismo labbra con strumento; sincronia delle card ±1 s (vedi sopra); sottotitoli per intero; il timbro è misurato su tutto l'audio della prof di ogni Parte, non frase per frase. Tempi: la consegna supera le 2 ore e mezza perché le voci Kore sono arrivate il 17/12 mattina (richieste il 16/12); dopo la ricezione il montaggio ha richiesto circa 3 ore, di cui un'ora per correggere i refusi e ricodificare.

## Tagli
| Parte | Pezzo | Inizio nel video | Prime parole | Fine nel video | Ultime 8 parole | Frase finita |
|---|---|---|---|---|---|---|
| Parte 1 | PI | 0:34.0 | In questa lezione tratteremo le diverse tipologie di | 1:01.8 | …alle figure che lavorano all'interno di questi settori. | sì |
| Parte 1 | A1a | 1:28.1 | Innanzitutto, quando noi parliamo di ristorante, noi parliamo | 5:41.5 | …relazionarci nel dettaglio con queste due grandi categorie. | sì |
| Parte 1 | A1b | 6:27.6 | La ristorazione commerciale quindi si rivolge ad una | 17:06.9 | …vicine al cliente o meno vicine al cliente. | sì |
| Parte 1 | A2a | 19:10.5 | In ogni caso andiamo a vedere adesso qual | 26:55.7 | …essere consoni alla vendita e quindi al servizio. | sì |
| Parte 1 | A2b | 27:45.2 | Per quanto riguarda quindi la suddivisione invece della | 38:18.7 | …macelleria o pescheria rivolti però all'interno dei supermercati. | sì |
| Parte 2 | A3a | 1:52.0 | Arriviamo quindi al catering. Questa diciamo una situazione | 4:32.5 | …effettuare per riuscire ad aprire un'azienda di banketing. | sì |
| Parte 2 | A3b | 5:26.5 | Nel momento in cui ci rivolgiamo invece nello | 18:55.2 | …dove vengono offerti cestini e anche allestimenti informali. | sì |
| Parte 2 | A4a | 19:48.7 | Nel momento in cui, però, noi parliamo di | 30:25.3 | …per sale service cocktail bar o coffee break. | sì |
| Parte 2 | A4b | 31:07.9 | Come vanno quindi a distinguersi in base ai | 35:42.1 | …appunto con le quali possiamo andare a rapportarci. | sì |

Pause accorciate (oltre 1,2 s → 0,6 s):

| Pezzo | Tratto dell'originale | Pause accorciate | Secondi tolti |
|---|---|---|---|
| PI | 0:01.4 → 0:29.9 | 1 | 0.8 |
| A1a | 0:30.0 → 4:43.4 | 0 | 0.0 |
| A1b | 4:43.5 → 15:25.3 | 3 | 2.5 |
| A2a | 15:25.4 → 23:11.2 | 1 | 0.7 |
| A2b | 23:11.4 → 33:46.7 | 2 | 1.7 |
| A3a | 33:46.7 → 36:27.3 | 0 | 0.0 |
| A3b | 36:27.3 → 49:56.0 | 0 | 0.0 |
| A4a | 49:56.2 → 60:32.8 | 0 | 0.0 |
| A4b | 60:34.2 → 65:08.4 | 0 | 0.0 |


## Aggiornamento 28/12 · Coda «Compiti» (Parte 2, ultima Parte)
- **Cosa c'è ora in fondo:** sigla finale del kit (5 s, con l'avviso dei diritti), poi l'intro «Compiti» (3,9 s, jingle `titolo.wav`), poi i 5 compiti della prof uno alla volta con bordo e pallino gialli, letti dalla voce Kore `COMPITI` della master (parole esatte, tempi dalla trascrizione della voce), poi la riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», a voce e sullo schermo. Mai il nome della prof.

- **Testi:** i 5 compiti sono quelli di `mappe/compiti_cucina_tecnologie.json` (ramo `mappe-caputi-27-12`), identici; stesso testo in `compiti.json`. Sulla scheda sono scritti come nel json; nella voce numeri e sigle sono quelli del testo inviato alla master. Voce non riascoltata da me: la master l'ha trascritta e confrontata (r 0,95–1,00).
- **Montaggio:** nessun rimontaggio. Il video consegnato è copiato così com'è e la coda è accodata (x264 veryfast CRF 19, AAC 192k 48 kHz, stessi parametri). Durata 43:00.9, fotogrammi 77426 (= durata × 30), 165 MB. Pezzi da 90 MB e sha256 rifatti.
- **Controllo rapido sul video nuovo: ESITO OK.** -16.3 LUFS, picco -1.4 dBTP, nessun errore. Foglio dei fotogrammi guardato (ultimo fotogramma: scheda compiti con bordo giallo).
- **Timeline, scheda di pubblicazione e sottotitoli** rigenerati: `timeline_Parte2.json` con CI/CO/CH, durata misurata sul file nuovo, `.vtt` con i blocchi dei compiti e della riga finale in fondo.
- **Non fatto / non verificato:** dispensa A4 e PDF delle mappe non rigenerati (la dispensa non ha le pagine dei compiti); le slide dei compiti non hanno «Pagina N» nel piè di pagina (c'è solo la materia); controllo dell'agente separato non ripetuto; la voce della coda non è stata riascoltata da me.
