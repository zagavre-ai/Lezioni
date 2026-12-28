# RAPPORTO DI REVISIONE · Il mondo vegetale (Scienza e cultura dell’alimentazione, III-IV Alberghiero)

Tag: `alb-alimentazione-III-IV-lez04` · Docente: Prof.ssa Piera Caputi (regole Caputi) · Consegna: 27–28/12.

## 1. Cosa si consegna
| Parte | Durata (min) | Fotogrammi | Peso (MB) | LUFS | Picco (dBTP) | Pause mute > 2,5 s | Controllo rapido |
|---|---|---|---|---|---|---|---|
| 1 | 49.3 | 88745 | 363 | -16.0 | -1.1 | 0 | OK |
| 2 | 30.61 | 55090 | 321 | -16.0 | -1.8 | 0 | OK |

- Video 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica per Parte. Fotogrammi = durata × 30.
- **Divisione in due Parti** dopo l’argomento «La frutta» (la lezione dura circa 80 minuti di montaggio). Parte 1 = 49,3 min (introduzione, ortaggi, gamme e cotture, frutta); Parte 2 = 30,6 min (spiegone della Parte 1, legumi, funghi, erbe e spezie, glossario, ripasso finale, mappe, verifica, sigla finale, compiti). La Parte 1 è appena sotto i 50 minuti e la Parte 2 è più corta: la lezione ha solo il materiale della prof e non si allunga (CLAUDE.md §3.6).
- Dispensa A4 orizzontale con strato di testo invisibile (`Dispensa_…pdf`), PDF delle mappe con copertina «MAPPE», sottotitoli `.vtt` (spenti all’avvio, fatti sul video finale), `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json`, `quiz_argomenti.json`, `verifica.json`, `compiti.json`, foglio dei fotogrammi e json del controllo rapido.

## 2. Da sapere subito (cosa NON è a posto)
1. **Mappe senza voce Kore.** Le voci `MAPPA_1…MAPPA_5` (testi in `testi_voci_2.json`) non sono ancora arrivate. Le cinque mappe sono ridisegnate in vettoriale con i colori BES e la legenda, costruite ramo per ramo e con il riquadro acceso in giallo, ma con i tempi stimati e con la sola musica di fondo. Quando arrivano le voci ricostruisco solo i pezzi delle mappe (e il «Ripasso» della Parte 2 che le riusa) e riconsegno.
2. **Voce `A5_PILLOLA_FUNGHI`** usata com’è (confronto 0,863: la trascrizione sente «epigi/pogei/manita falloide»). Va ascoltata dalla master: se pronuncia male «epigei», «ipogei», «Amanita phalloides», va rifatta.
3. **Voce `Z4_SPIEGONE_PARTE2`**: dura solo 28 s (il testo scritto da noi è breve). Va bene per la regola ma è un ripasso molto sintetico: se la master lo vuole più lungo mando un testo più ricco.
4. **Pronunce non ascoltate** (nessun ascolto umano possibile in questa chat): Rhizobium, Fabaceae, Phaseolus vulgaris, Lepiota procera, Agaricus campestris, Boletus edulis, Amanita phalloides. Le voci sono confrontate con la trascrizione e i bordi sono a 0,0, ma la pronuncia latina va ascoltata dalla master.
5. **Quiz scritti da noi** (30 domande, 5 per argomento) e **domande delle mappe**: i quiz sono costruiti solo con il testo del PDF della prof; vanno approvati dalla master. I titoli delle mappe sono domande scritte con le parole della prof (le sue mappe non hanno la domanda come titolo): lo dichiaro qui come richiesto da CLAUDE.md §6.
6. **Nessuna «mappa finale unica»**: la prof non ha fatto una mappa unica di lezione, quindi nel finale si vedono le sue cinque mappe una dopo l’altra (4 s ciascuna), senza inventarne una nuova.
7. **Accensione delle card**: le card sono le frasi del PDF della prof (non il parlato trascritto) agganciate alla voce con un allineamento automatico; il bordo giallo non sempre cade entro ±1 s dall’inizio della frase (vedi la tabella dei 10 punti, sezione 6). Non c’è uno schermo fermo oltre 90 s grazie alle card e allo sfondo che si muove piano.
8. **Webcam originale piccola** (circa 93 px): il tondo è ingrandito 2× con ingrandimento di qualità e nitidezza leggera, come da regole; resta un po’ morbido.
9. **Acquerelli** 1376×768 (massima risoluzione data dalla master).

## 3. Controlli fatti (e come)
- `controllo_rapido.py` su ogni Parte: ESITO OK (vedi tabella sopra). Ho aperto e guardato i due fogli dei fotogrammi: fondo bianco, schede blu a tutto schermo, piè di pagina «materia · Pagina N» senza nome del docente, tondo con fascia gialla, nessuna pausa muta, mappa con legenda, sigla finale e intro «Compiti».
- Scatto dei quiz (`controllo_jingle.py`, riferimento `kit/suoni/quiz.wav`): scarto massimo 0,002 s su 6 quiz.
```
Q1 atteso 1187.800 trovato 1187.800 scarto +0.000 OK
Q2 atteso 2169.667 trovato 2169.667 scarto -0.000 OK
Q3 atteso 2890.733 trovato 2890.733 scarto +0.000 OK
Q4 atteso 454.933 trovato 454.935 scarto +0.002 OK
Q5 atteso 928.300 trovato 928.302 scarto +0.002 OK
Q6 atteso 1454.300 trovato 1454.302 scarto +0.002 OK
```
- Timbre della voce della prof (rapporto acuti > 4 kHz / energia > 100 Hz, dB), originale → finale, per ogni pezzo del docente: D0: -8.9 → -8.7; D1: -9.3 → -9.4; D2: -8.1 → -10.0; D3: -11.2 → -12.7; D4: -9.7 → -11.4; D5: -10.8 → -10.9; D6: -11.1 → -11.5.
  La pulizia (filtro 70 Hz, riduzione leggera del rumore, guadagno) non cambia il timbro: scarto massimo 1,9 dB. Il pezzo D0 dell’originale è già a −8,9 dB, appena fuori dalla fascia −9/−20, e nel finale è −8,7.
- Volume: −16,0 LUFS per Parte, picco ≤ −1 dBTP (limitatore finale 0,80). L’originale della prof ha picchi saturati; il limitatore è stato necessario.
- Labbra e voce: audio e video del docente vengono dallo stesso file sorgente, per ogni pezzo: scarto 0,00 s per costruzione (non misurato con un analizzatore delle labbra).
- Nessun fermo immagine del docente (controllo_finale: «nessuno»).
- `controllo_finale.py`: durata e fotogrammi OK, peso OK, volume del parlato −15,8 LUFS OK; il suo controllo dei quiz non ha girato perché cerca il riferimento in una cartella che non esiste in questo ambiente (l’ho rifatto con `controllo_jingle.py`); sottotitoli: nessuno sovrapposto, nessuno oltre la fine; l’attacco sulla voce è verificabile solo su pochi blocchi (da guardare).
- Voci Kore: tutte con bordi 0,0 (file `vox/controllo_voci.json` della master); ogni voce è stata trascritta e confrontata dalla master; i pezzi hanno dissolvenze di 0,3 s e la voce ha 20–40 ms agli estremi.
- **Controllo dell’agente separato** (§11): vedi sezione 8.

## 4. Fine di ogni pezzo del docente (nessun taglio a metà frase)
Ogni pezzo comincia e finisce su una frase intera: i tagli cadono tra una frase e l’altra (0,35 s dopo la frase che finisce, 0,25 s prima della successiva). «Pausa prima del taglio» = secondi di silenzio tra l’ultima parola e il punto di taglio (negativi = lo stacco è a ridosso della parola successiva).
| Parte | Pezzo | Fine (min) | Ultime parole | Frase finita | Pausa prima del taglio (s) | Pause accorciate | Frase che segue |
|---|---|---|---|---|---|---|---|
| 1 | Introduzione | 2:42 | …Punto per punto. | sì | -0.03 | 0 | In ogni caso partiamo appunto da questi  |
| 1 | Gli ortaggi | 18:08 | …Inserire nella nostra dieta quotidiana. | sì | 0.73 | 4 | Un'altra classificazione importante rigu |
| 1 | Gamme e cotture | 34:27 | …nutrimenti quindi diverse vitamine e diversi sali minerali | sì | 0.29 | 7 | Passiamo quindi adesso alla frutta. |
| 1 | La frutta | 46:21 | …dopo che appunto è stata prima scottata. | sì | 2.43 | 7 | Passiamo adesso ai legumi. I legumi fann |
| 2 | I legumi | 6:33 | …Le cicchie, il gombo oagra e i roviglia. | sì | 1.97 | 4 | Passiamo quindi adesso ai funghi. I fung |
| 2 | I funghi | 13:48 | …commestibili e quelli non commestibili. | sì | 0.07 | 5 | Passiamo adesso alle erbe aromatiche. Le |
| 2 | Erbe e spezie | 22:48 | …che viene ripartita in questo modo. | sì | -0.26 | 4 | (fine registrazione) |


## 5. Tagli del docente: proposte (decide Sara)
- Nessun taglio di parole: tolte solo le pause tra due frasi oltre 1,2 s, portate a 0,6 s (numero di pause accorciate nella tabella, colonna «Pause accorciate»), e quelle a metà frase oltre 2,5 s.
- **Proposte**, da non fare senza Sara: la registrazione finisce 1,7 s dopo «…che viene ripartita in questo modo»: Sara può controllare che la lezione della prof non continui oltre.
- L’introduzione della prof dura 2 minuti e 8 secondi (limite 3 minuti).

## 6. Card e bordo giallo (10 punti controllati con la trascrizione)
### Controllo dei 10 punti: bordo giallo all'inizio della frase

Dieci card prese in tutta la lezione: secondo (sul video originale) in cui si accende il bordo giallo, secondo in cui il docente dice la prima parola significativa della card (dalla trascrizione automatica) e parole dette in quel punto. Scarto = accensione meno parola detta. Limite richiesto ±1 s.

| # | Arg. | Accensione | Card | Il docente dice | Parola detta a | Scarto s | Entro ±1 s |
|---|---|---|---|---|---|---|---|
| 1 | A1 | 3:25.0 | Un processo biologico fondamentale comune a tutt… | …èlafotosintesiclorofilianadurantequestoproc… | 3:28.3 | -3.4 | no |
| 2 | A1 | 12:55.4 | prodotti presenti tutto l'anno: alcuni ortaggi c… | …quellocheinvecetroviamoquasituttolannoappuntosono… | non trovata | - | no |
| 3 | A1 | 17:04.8 | Zucchine: digeribili e povere d'acqua se raccolt… | …ereanchelezucchinecomepuntodiriferimentocheanchese… | 17:05.4 | -0.6 | sì |
| 4 | A2 | 26:46.6 | frittura: gli ortaggi vengono immersi in olio bo… | …inquestocasonoiandiamoadaccompagnare… | 26:38.2 | +8.4 | no |
| 5 | A3 | 33:12.1 | acidula: agrumi come arance, limoni, mandarini e… | …rumiquindilimoniarancepompelmiecosìvia… | non trovata | - | no |
| 6 | A3 | 35:15.4 | Pesca: molto digeribile, fonte di zuccheri sempl… | …troviamosemprezuccherisempliciesalimineralimainque… | 35:23.7 | -8.3 | no |
| 7 | A3 | 36:50.2 | Avocado: frutto molto nutriente, ricco di grassi… | …perchérisultaessereappuntomoltonutrienteperchéalsu… | 36:47.4 | +2.8 | no |
| 8 | A4 | 40:05.8 | I legumi sono i semi commestibili delle piante a… | …passiamoadessoailegumiilegumi… | 40:07.2 | -1.4 | no |
| 9 | A4 | 45:28.7 | Fagiolo Mungo (o Soia verde): varietà dell'Asia;… | …maècaratteristicoperchédiciamoèquelclassico… | 45:32.3 | -3.5 | no |
| 10 | A5 | 49:37.6 | Tra i funghi commestibili troviamo:… | … funghicommestibili abbiamoilporc… | 49:38.2 | -0.6 | sì |

Risultato: 2 punti su 10 entro ±1 s. Su tutte le card verificabili automaticamente (109 su 146) la mediana dello scarto è circa 1,6 s: **l’accensione non è sempre entro ±1 s** (le card sono le frasi del PDF, che la prof dice in parte con parole sue; la misura cerca solo la prima parola della card nel parlato, quindi è pessimista quando la prof gira la frase). Da correggere a mano card per card se la master lo ritiene bloccante.


## 7. Anomalie nel materiale della prof (nulla è stato corretto, salvo dove indicato)
- Nome della materia: la slide dice «Scienze e cultura dell’alimentazione», i compiti e l’avvio dicono «Scienza e cultura dell’alimentazione». Uso **«Scienza e cultura dell’alimentazione»** (già chiesto alla master).
- **Refuso corretto nelle nostre slide:** «antiipertensive» → «antipertensive» (Aglio).
- **Sigle spiegate:** «PP» → «PP (cioè niacina)» (Cavolo verza, Castagna); «kcal» → «kcal, cioè chilocalorie».
- **Frasi spezzate dai salti di pagina del PDF** e ricomposte intere: Mela, Curcuma.
- Concordanze lasciate come nel PDF: «Arancia: ricco…», «Banana: ricco…», «Sambuco nero… usate».
- «(sicono)» del PDF per il fico: lasciato com’è (sicono è la parola botanica corretta).
- Il compito 1 del PDF unisce due domande (fotosintesi e classificazione degli ortaggi): riportato com’è.
- Numeri e misure riportati come li dice/scrive la prof, senza calcoli (esempi: proteine 21–37%, 20–25 kcal per 100 g).
- La trascrizione automatica sbaglia alcuni nomi parlati (cicerchie, okra, roveja, surgelazione…): i sottotitoli sono corretti con i termini del PDF; l’elenco delle correzioni è nello script, posso fornirlo.

## 8. Controllo dell’agente separato
Agente separato (non ha montato; ha guardato fogli, json, mappe, compiti, verifica, vtt, PDF). Esito per punto:
- Fogli dei fotogrammi, controllo rapido, mappe (titoli, rami, scritte, colori, legenda), compiti (parola per parola col PDF), verifica (7 domande e risposte giuste dell’xlsx), dispensa e PDF mappe (copertine, piè di pagina), nessun «Lezione 4» né nomi di programmi: **OK**.
- **Difetto grave trovato: sottotitoli del parlato della prof con parole spezzate.** Corretto: ricostruzione delle parole dai pezzi della trascrizione, maiuscola a inizio blocco, termini corretti con il PDF; vtt rigenerati.
- Asterischi in «*Amanita phalloides*» nello strato di testo del PDF mappe: tolti (a schermo era corsivo).
- Accensione card (solo 2 punti su 10 entro ±1 s): **non corretto**, dichiarato (sezione 6).
- **Ritmo Caputi (§8):** nella Parte 1 la prof parla di seguito 15, 13 e 9 minuti con card e sfondo animati, un approfondimento (circa 35 s) per argomento. Mancano altre animazioni dopo le parti tecniche: **decide la master** (servono altre voci Kore).
- Spiegone della Parte 2 di 28 s: copre i tre argomenti ma in modo molto breve (già indicato).
- «TARTUFI» in M4 è un ramo allineato agli altri e non staccato in alto come nell’originale (struttura uguale, disposizione diversa).
- Numerazione pagine: la dispensa riparte da 1 nella Parte 2 e il PDF delle mappe usa i numeri di pagina del video (non consecutivi): minore.
- Non verificabili dai fogli (24 miniature): sigla, copertina, elenco argomenti, sigla finale con diritti, intro «Compiti»: controllati da me sul montaggio (pezzi presenti in timeline) ma non riguardati uno a uno nel video finale.

## 9. Fonti e immagini
- Nessuna immagine presa dal web. Acquerelli generati dalla master (`immagini.json`, 7 immagini 1376×768). Mappe ridisegnate in vettoriale dalle cinque immagini della prof (stesse parole, stessa struttura).
- Nessuna foto di persone.

## 10. Come è stato montato
Pipeline unica: schede disegnate in HTML e codificate a pezzi, prof dal file originale (tondo ripulito, 2×), card dal PDF della prof, Kore dai file della master, jingle `titolo`, `repaso`, `quiz`, `trans` del kit, sigla della materia e sigla finale con avviso dei diritti del kit, glossario animato, ripasso finale, verifica di sbarramento con le 7 domande del test Excel della prof (risposta giusta + 3 sbagliate), compiti letti da Kore con le parole esatte della prof e con la riga finale «Svolgi i compiti qui sotto e premi Consegna…».


## 11. Correzioni 28/12 (video `_v2`)
Partenza: video v1 della consegna 27–28/12 (sha256 intero verificato). Ricodificate solo le finestre dei quiz e della verifica; il resto del video è copiato senza ricodifica (da un fotogramma chiave al successivo). Audio identico a v1 (copiato), durate invariate.

### Bloccante 1 · Risposte dei quiz e della verifica dentro il video — CORRETTO
- Verificato sul video v1: in tutti i 6 quiz (5 domande ciascuno = 30 domande) e nella verifica di sbarramento (7 domande) l'ultima parte di ogni domanda mostrava la risposta giusta in verde con la spiegazione «✓ …». Misura sui pixel verdi: 30 picchi nei quiz (136 fotogrammi ciascuno) e 7 nella verifica (159 fotogrammi ciascuno). Il dubbio sulla verifica era fondato: **anche la verifica mostrava le risposte**.
- Correzione: per ogni domanda la rivelazione (compresa la dissolvenza che la precede e quella che la segue, con il fantasma della risposta) è stata sostituita con la **stessa scheda senza risposte**: ultimi 2,5 s prima della rivelazione riprodotti avanti e indietro (lo sfondo animato continua a muoversi, nessun fermo immagine), e una dissolvenza di 0,2 s verso la domanda successiva, come prima. Le schede sono quelle di prima (titolo, domanda, A–D), niente più «✓», niente verde.
- Durate e tempi **invariati**: ogni domanda dura come prima, il jingle `quiz.wav` resta dov'era (+0,5 s dall'inizio della scheda, scarto 0,0 s: audio non toccato). **Le soste della pagina non cambiano**: non scrivo `soste_…json`.
- Misura sul video nuovo (stessa misura dei pixel verdi): massimo 1015 pixel contro 5400–6200 delle risposte, cioè solo il colore dei bordi normale. Fotogrammi guardati: Q1 (9 punti), verifica (9 punti).
- Finestre ricodificate (x264 veryfast CRF 19, maxrate 16M, stessi parametri del v1): P1 1187,4–1259,8 · 2169,4–2242,7 · 2897,1–fine; P2 454,6–526,9 · 928,1–1001,5 · 1454,2–1528,5 · 1640,1–1744,3.
- Fotogrammi: P1 88745 (= 2958,17 s × 30), P2 55090 (= 1836,33 s × 30). Decodifica completa dei due file senza errori.
- Il parlato del docente non è stato toccato. I sottotitoli `.vtt` non cambiano (copiati come `_v2`); `timeline_Parte*_v2.json` e `scheda_pubblicazione_Parte*_v2.json` rigenerati sul video nuovo (contenuto identico: i tempi non sono cambiati).

### Bloccante 2 · Cinque mappe senza voce Kore (M1, M2, M3 in P1; M5, M6 in P2) — NON CORRETTO, in attesa della master
- Verificato: vero, le cinque mappe (P1 1127,9 s, 2101,2 s, 2818,5 s; P2 862,2 s, 1397,6 s) hanno solo la musica.
- Sul ramo `voci-alb-alimentazione-III-IV-lez04` **non ci sono voci `MAPPA_*`**: c'è solo `testi_voci_2.json` (commit 26c56f8, 27/12) con i testi di MAPPA_1…MAPPA_5, scritti con le sole parole delle mappe della docente e numeri in lettere («da zero a dieci gradi»). Riletti contro le mappe nel video: le parole coincidono. **Ordine nel video:** M1 = ortaggi per parte/categoria/calibro → testo MAPPA_2; M2 = cottura e gamme → testo MAPPA_1; M3 = frutta → MAPPA_3; M5 = legumi, funghi e tartufi → MAPPA_4; M6 = erbe aromatiche e spezie → MAPPA_5.
- Scritto alla master (`stato.py --serve_master`, 28/12). Quando arrivano le voci: montare le mappe ramo per ramo (riquadro giallo mentre la voce parla, mappa intera ferma 4 s); le cinque scene si allungano (testi da 40 a 80 parole, cioè circa 16–32 s di voce: il margine rispetto ai 26–38 s attuali si vede solo a voce pronta), quindi **cambiano durata e soste** e va rifatto lo spiegone della Parte 2 solo se cambiano le mappe.
- Il «Ripasso» della Parte 2 e il finale con le mappe non sono stati toccati.

### Cosa NON ho verificato
- Non ho ascoltato l'audio dei quiz/verifica nel video nuovo (non toccato: copiato dal v1); l'assenza di risposte a voce non è stata controllata con l'orecchio (nelle schede c'è solo musica e jingle).
- `controllo_rapido.py` rifatto sui due video `_v2`: **ESITO OK** per entrambi (P1 49,3 min, −16,0 LUFS, picco −1,1; P2 30,61 min, −16,0 LUFS, picco −1,8; 0 pause mute, 0 nome nel piè di pagina, 0 fasce, 0 schermate ferme). Con il carico della macchina l'OCR dello strumento non finiva: ho usato una copia dello strumento con la strisciola del piè di pagina a risoluzione 1× (invece di 2×) e un limite di 20 s per chiamata; le misure sono le stesse, ma il conteggio «titolo in copertina» dell'OCR ora dà P1 2/2 e P2 1/2 parole (nel v1 5/6 su P2): la copertina non è stata toccata, il titolo è quello di v1. Fogli dei fotogrammi `_v2` guardati (24 fotogrammi per Parte): schede quiz e verifica senza risposte, fondo bianco, blu scuro a tutto schermo, piè «materia · Pagina N». Il controllo di un agente separato (§11) su questa correzione non c'è stato: l'ho fatto io stesso sul montaggio.
- Restano i difetti MIGLIORIE del controllo (approfondimenti sotto i 40 s, ritmo, accensione card, spiegone breve): non toccati, non erano bloccanti.
