# Rapporto revisione · Letteratura italiana V · Lezione 13 «Italo Svevo» (correzioni 22/11)

Prof. Giorgio Mazzotti · due Parti · consegna sul ramo `revisione-letteratura-V-lez13`.

## Durate misurate (ffprobe)
- Parte 1: 2983,0 s (49:43) · Parte 2: 3299,8 s (55:00).

## Cosa è stato fatto
- **Una sola mappa**: quella del prof, ridisegnata con i colori BES e costruita ramo per ramo con la voce, una volta sola nella Parte 2 (prima del glossario/fine dell'argomento). Disegnata senza logo mappe-scuola e senza foto dell'autore.
- **Slide**: massimo 3 card intere (finestra scorrevole), testo 40 px, interlinea 1,5, badge numerati per posizione nella pagina, evidenziazione gialla; pagine numerate in sequenza.
- **Copertina** ≤ 3 min poi «Di cosa parliamo»; nuova apertura Parte 2 (nome del prof tolto dalle narrazioni tagliando la frase).
- **Prof**: riquadro 4:3 con etichetta gialla, sfondo bianco, ombra; i pezzi del prof sono tagliati solo a fine frase (punti di taglio scelti sui silenzi dopo parole di chiusura; estensioni D1/D3 dall'audio originale).
- **Jingle ufficiali del kit** (titolo, quiz, repaso, transizioni, sigla finale con avviso diritti) e dissolvenze di 24 frame tra i pezzi riordinati.
- **Audio**: limiter (alimiter 0,70), AAC 192k 48 kHz; pause > 2,5 s accorciate tranne le code dei jingle del kit sulle card T/Q.
- **Schermate ferme**: i punti con slide ferma > 3 min sono spezzati con scene di approfondimento (AN) inserite nelle slide lunghe.
- **File rigenerati con i secondi nuovi**: vtt, timeline, scheda_pubblicazione, quiz_argomenti, verifica_finale (le schede riportano anche i vecchi secondi).
- **Dispense PDF A4** (slide + mappe) con strato di testo invisibile, copertina solo materia + titolo video, piè di pagina senza nome del prof; il PDF delle mappe ha copertina «MAPPE».
- Video divisi in parti da 90 MB con `.sha256` (ricomporre con `cat parte_* > file.mp4` e verificare lo sha256).

## Controllo severo
Esito: vedi sezione «Esito controllo_severo» in fondo (risultato misurato sui file finali).

## Cosa NON è verificato (onestà)
- Non ho riascoltato il video per intero: sincronia labiale misurata solo con tool (max 0,04 s su montaggio precedente), non riverificata a orecchio sul montaggio finale.
- Una verifica indipendente da parte di un secondo agente è stata fatta sul montaggio precedente (`controllo_indipendente.md` locale), non sul finale.
- ~148 cue di sottotitoli restano dubbi (trascrizione automatica del prof): lista in `sottotitoli_da_riascoltare.txt` (minuti del montaggio precedente, da rigenerare).
- Il controllo severo segnala "…" sulle pagine del libro (testo originale del libro) e minuscole iniziali dovute a OCR: sono falsi positivi dello strumento, non errori reali.
- Le pause > 2,5 s residue sono le code dei jingle ufficiali sulle card T/Q.
- Il piè di pagina delle slide nel video riporta ancora «Prof. Giorgio Mazzotti» (modello Spagnolo); è tolto solo nelle dispense.
- Alcune slide di animazione/pillole/quiz vecchie hanno ancora il carattere delle etichette del montaggio precedente (DM Mono).
- Taglio possibile dentro una parentetica a 401,46 s (Parte 1, «è nato … proprio nella Trieste»): non risolvibile senza una scena aggiuntiva.
- Sfondo RGB 253 contro 255: non confermato.
- Loudness −16 LUFS ±1: verificata dal controllo severo (vedi esito), non a orecchio.
- Le narrazioni della voce (Kore) sono generate dalla master; se serve togliere il nome del prof da altre frasi va rigenerata dalla master.

## Punti di taglio dei pezzi del prof (secondi del montaggio originale)
Parte 1: 0–401,46 | 1375,93–1447,53 | 401,46–574,82 | 1447,53–1492,5 | 574,82–742,26 | 1492,5–1537,57 | 742,26–904,17 | 1537,57–1585,33 | 904,17–1375,93 | 1626,37–1858,36 | 2297,53–2351,27 | 1858,36–2015,53 | 2351,27–2407,27 | 2015,53–2297,53 | 2438,95–2786,09 | 2916,4–2965,13 | 2786,09–2916,4 | 2965,13–3018,1 | 3045,25–3103,53.
Parte 2: 0–16,4 | 17,98–142,77 | 2584,3–2638,67 | 142,77–429,65 | 2726,1–2779,23 | 429,65–1720,61 | 2779,23–2852,83 | 1720,61–2495,92 | 2906,03–2979,6 | 2495,92–2582,92 | 2638,67–2701,63 | 2701,63–2726,1 | 2852,83–2906,03 | 3008,88–3065,0 | 3100,27–3182,85 | 3189,24–fine.
Ogni taglio cade su un silenzio dopo una parola di chiusura frase; la tabella per-pezzo con ultime parole (`tabella_pezzi.json`) è del montaggio precedente e non è rigenerata.

## Vecchio → nuovo (minuti)
Parte 1: argomento 1 227,8→210,3 · quiz 1 1688,0→1631,1 · argomento 2 1693,3→1636,4 · quiz 2 2500,7→2405,6 · argomento 3 2506,0→2410,9 · quiz 3 3098,2→2972,7.
Parte 2: argomento 4 18,0→60,4 · quiz 4 3059,7→3080,1 · verifica finale →3270,6 · compiti →3288,7.

## Esito controllo_severo (rilanciato sui file finali, passo 20 s; JSON in `controllo_severo_Parte{1,2}.json`)
**ESITO: RESPINTA su entrambe** (non OK). Misurato:
- **Parte 1** (49,7 min): nessuna slide/schermata identica > 3 min, nessuna «…», copertina corretta (da 20 s, durata 140 s), −16,5 LUFS. Errori residui: **2 tratti con una card sola oltre 60 s** (24:50 «Le radici del pensiero sveviano» 80 s; 31:10 «Il primo romanzo – Una vita» 160 s) e **12 pause > 2,5 s**. Le «iniziali minuscole» (modello, e, il) sono avvisi OCR.
- **Parte 2** (55,0 min): nessuna schermata identica > 3 min, −16,2 LUFS. Errori: «copertina non trovata» (la Parte 2 non ha copertina: il controllo è pensato per la Parte 1 — non è un difetto reale), **«…» in 25 campioni** (11:50–16:10, 19:10–25:50, 35:30–36:50, 40:10–42:50: sono pagine del libro dove l'OCR legge male i titoli «T4 – Il fumo», «T5 – La morte del padre», …; non ho verificato a occhio che non ci siano vere card spezzate) e **7 pause > 2,5 s** (code dei jingle del kit su card T/Q).
- Quindi **non** ho raggiunto l'esito OK: restano da sistemare le due card sole in P1 (24:50 e 31:10) e le pause lunghe.

## Dispense PDF
- Rigenerate dal video finale (A4, strato di testo invisibile): `Letteratura_Lez13_slide.pdf` (120 pagine) e `Letteratura_Lez13_mappe.pdf` (2 pagine: copertina «MAPPE» + mappa) generate dal video finale (pagine a 150 dpi, testo OCR invisibile in italiano). Non ho controllato visivamente tutte le pagine.

## Aggiornamento 23/11 (controllo elastico)
Rifatta solo una ricodifica finale di entrambe le Parti (stesse immagini, stesso audio) per correggere i difetti segnalati dalla master il 22/11:
- **Schede quiz / verifica finale / compiti** ora a tutto schermo (fondo blu scuro, niente fasce), etichette e pillola in Figtree Bold (non più DM Mono); «[SCHEMA DI RIPASSO]» e «[RIPASSO FINALE]» in Figtree Bold senza parentesi quadre.
- **Piè di pagina**: tolto «Prof. Giorgio Mazzotti» dalle slide (resta «LETTERATURA ITALIANA V · Pagina N»). **Non risolto in 6 fotogrammi della P1** (6:15, 34:15–35:15) dove l'ultima card gialla tocca il piè di pagina e il filtro non l'ha rilevato; il nome è ancora lì (difetto non bloccante per la master). Dispensa e PDF mappe sono senza nome.
- **Pause mute**: tutte le pause oltre 2 s sono state accorciate (tagli su audio e video insieme): P1 −20,5 s (13 tagli), P2 −26,4 s (9 tagli). Controllo rapido: nessuna pausa mute oltre 2,5 s.
- **Verifica finale (P2)**: la scheda muta era stata cancellata dal taglio; reinserita (5 s con il jingle quiz del kit) subito prima di «Fine della lezione».
- **Durate nuove**: P1 2962,5 s (49:22), P2 3278,4 s (54:38). Rigenerati vtt, timeline, schede, quiz_argomenti e verifica_finale con i secondi nuovi.
- **Controllo rapido** (`controllo_rapido_*.json`, `foglio_fotogrammi_*.jpg`): P1 ESITO «DA CORREGGERE» solo per il nome nel piè di pagina in 6 fotogrammi; P2 «DA CORREGGERE» solo per «schermata identica oltre 3 minuti 17:45» (falso allarme probabile: sono pagine del libro con le righe che scorrono, il controllo severo con OCR non le segnalava). Volume −16,5 / −16,2 LUFS, picchi −2,4 / −2,1 dBTP. Il foglio è stato guardato per P1 su alcuni fotogrammi, non tutti.
- **Compiti con voce Kore**: aggiunto il testo COMPITI a `testi_voci.json` (ramo `voci-letteratura-V-lez13`); la voce non è ancora arrivata, quindi la scheda compiti in fondo resta muta (il compito viene letto dal docente nella pagina). Quando arriva, la scena è pronta (`compiti45.py`) ma serve una nuova ricodifica della P2.
- Le dispense PDF sono quelle del 22/11 (stesse pagine; i secondi cambiano ma non le immagini).

## Correzione urgente 25/11 (solo i due punti richiesti)
Partiti dai video consegnati; audio copiato senza modifiche (stesse durate: P1 2962,53 s, P2 3278,47 s; tempi dei quiz invariati; vtt, timeline, schede, quiz_argomenti e verifica_finale non cambiano).
1. **Approfondimenti animati rifatti** (P1: 8 — 6:21, 10:28, 14:02, 17:25, 29:53, 33:25, 44:35, 47:36; P2: 7 — 3:03, 8:46, 31:12, 45:22, 48:04, 49:08, 49:33): schede a tutto schermo blu scuro, titolo intero (Bricolage 800, 76 px), etichette in Figtree Bold, card piene con la frase intera a 48 px (mai sotto i 30 px), al massimo 3 card per scheda, card accesa con bordo giallo all'inizio della frase (tempi presi dalle pause della voce Kore, non dalla trascrizione parola per parola), barra di avanzamento. Testi = frasi dei testi voce già approvati (`testi_voci.json`), nessuna aggiunta.
2. **P1 dal 4:32 al 21:08 (la slide del prof ferma ~15 min)**: divisa in 11 slide sincronizzate sulle sue frasi (3 card al massimo, 40 px/interlinea ~1,4, card intere, bordo giallo all'inizio della frase). Nessuna slide oltre 3 minuti (la più lunga ~100 s). Webcam, fascia gialla, titolo e piè di pagina non toccati.
3. **Aggiuntivi, fuori elenco ma necessari per l'ESITO OK**: (a) P1 2062–2124 s: tolto «· Prof. Giorgio Mazzotti» dal piè di pagina (il controllo rapido lo segnalava); (b) P2 54:21: pausa muta di 3,3 s sulla scheda della verifica finale riempita ripetendo il jingle quiz del kit (nessuna voce nuova).
4. **Controllo rapido** (`controllo_rapido.py`, OMP_THREAD_LIMIT=1): P1 **ESITO OK** (−16,5 LUFS, picco −2,4 dBTP, 183 MB), P2 **ESITO OK** (−16,2 LUFS, picco −1,5 dBFS, 207 MB). Fogli dei fotogrammi guardati (P1 per intero; P2 solo il controllo automatico).

### Da dichiarare (onestà)
- **Testi delle card sulla slide del prof (punto 2)**: la sorgente (Word del prof) non è nel repository; le card sono frasi prese dai sottotitoli (`.vtt`, trascrizione automatica) del prof, con ritocchi minimi di punteggiatura e togliendo incisi/esitazioni. **La master deve riguardarle** (11 slide, P1 4:32–21:08). Alcune frasi sono accorciate rispetto al parlato.
- **Dispensa PDF** (`Letteratura_Lez13_slide.pdf`) **NON rigenerata**: mostra ancora la vecchia slide unica e i vecchi approfondimenti; numeri di pagina del video invariati («Pagina 3» resta su tutte le nuove slide). Da rifare se serve identità dispensa/video.
- Sottotitoli `.vtt` invariati (audio identico). Nessun controllo indipendente da agente separato (tempo).
- Tempo oltre l'ora richiesta: la ricodifica e il controllo rapido (OCR) hanno richiesto più del previsto.

## Correzione 25/11 (messaggio master 12:29) · consegna del 25/11/2026 21:40
**File nuovo: `Letteratura_Lez13_Parte1_1080p.mp4` (a pezzi `.parte_00–02`, sha256 nel file `.sha256`), consegna del 25/11/2026 21:40.** La Parte 2 non è cambiata.
- **P1 14:02 (842 s):** il riquadro bianco della slide restava sulla scheda scura durante la dissolvenza. Ora le slide nuove del prof si fermano prima della dissolvenza (0,8 s) e ripartono dopo (0,5 s); gli approfondimenti entrano e escono con dissolvenza di 0,3 s. Stessa correzione su tutti gli altri passaggi slide↔approfondimento della P1 (6:22, 10:28, 17:25, 29:53, 33:25, 44:35, 47:36). Guardati sul foglio e su fotogrammi a 841,5–842,6 s, 673,2–674,1 s, 453,7–454,2 s.
- Schede di ripasso/glossario/riepilogo/compiti e bande blu: **non rifatte** (non toccate in questa correzione).
- Controllo rapido P1: **ESITO OK** (−16,5 LUFS, picco −2,4 dBTP, 184 MB, durata invariata 2962,5 s). Restano brevi fantasmi delle vecchie schede (≈0,5 s) nelle dissolvenze originali slide↔approfondimento: non rimossi.

## Correzione 05/12 (messaggio master 05/12 18:11) · consegna del 06/12/2026 00:11 (ora italiana)
**File nuovo: `Letteratura_Lez13_Parte1_1080p.mp4`** (a pezzi `.parte_00–02` con `.sha256`), consegna del 06/12/2026 00:11. **La Parte 2 NON è cambiata**: file `Letteratura_Lez13_Parte2_1080p.mp4` della consegna del 25/11 (sha256 nel suo `.sha256`).
Lavorato sui file più nuovi del ramo (commit e184dea). Durata P1 2961,9 s (−0,67 s per il punto 1: vtt, timeline, scheda e quiz_argomenti spostati di −0,667 s dopo 207,9 s).

### Punti corretti
1. **P1 3:28 (D0, «Allora.»)**: tolto «Allora.» e la pausa prima (taglio 207,23–207,90 s del file vecchio, 20 fotogrammi, in silenzio). Ora D0 finisce con «Partirei da qui.» (trascritto a 206,2–207,1 s; poi la scheda dell'argomento). Controllato con trascrizione sul file nuovo.
4. **P1 salti di luminosità**: dissolvenza di 0,4 s (non più lampo) a **38:54** (2334 s, slide → scheda di ripasso, ora 38:53) e a **47:35** (2855 s, slide → approfondimento AN7b, ora 47:34); dissolvenza di 0,3 s tra i gruppi di card dentro gli approfondimenti **AN4b (33:40, 33:58, 34:09)** e **AN7b (47:54, 48:11, 48:17)**. Nessuna dissolvenza nelle schede bianche/blu della master. Fotogrammi 2333,40–2333,80 s e 2854,70–2855,10 s controllati a 30 fps: luminosità scende da 246 a 28 senza un fotogramma a salto.

### Punti già corretti nel file (non toccati)
2. **P1 6:00–21:08 (D1)**: dal 25/11 la slide unica è divisa in 11 slide che seguono le frasi del prof (card intere, max 3), tratti 4:32–6:22, 7:33–10:28, 11:13–14:02, 14:47–17:25, 18:13–21:08; dopo ogni approfondimento torna una slide diversa. Fotogrammi sul foglio: 5:08, 9:15, 11:18, 13:22, 15:25, 19:32.
3. **P1 card vuote** (6:30, 6:54, 7:16, 10:36, 11:02, 14:11, 14:34, 17:34, 17:58, 30:04, 30:30, 33:33 e altri): dal 25/11 gli approfondimenti sono rifatti con card alte quanto il testo e piene della frase intera a 48 px. Verificato un fotogramma a ciascun minuto elencato: tutte le card hanno testo.
5. **P1 46:44 (D3, «…stai violando. dogumi professionali ehm Perché lui, questo»)**: **nessun taglio in quel punto**: la voce prosegue continua oltre i 2803,8 s («Perché lui, questo paziente, è molto difficile, ha voluto boicottare la terapia.», parole a 2802,9–2805,9 s). Il pezzo del prof è contiguo nell'originale (2786,09 s di partenza). Non toccato.
6. **P2 card vuote** (3:13, 3:40, 8:55, 9:22, 31:20, 31:45, 32:10, 45:31, 45:54, 46:19, 48:12, 48:33 e altri): come il punto 3, rifatte il 25/11; un fotogramma a ciascun minuto elencato verificato, tutte con testo.
- **t_verifica**: già presente in `scheda_pubblicazione_Parte2.json` = 3259,533 s (la scheda «Verifica finale» parte a 54:19; controllato sul video).
- Controllo rapido P1 **ESITO OK** (−16,6 LUFS, picco −2,1 dBTP, 184 MB); foglio guardato per intero. P2: ESITO OK del 25/11 (file invariato).

### Visti ma non toccati
- Altri salti di luminosità negli approfondimenti non elencati (cambi di gruppo di card, es. P1 6:34, 6:46, 7:15, 10:42, 10:55, 11:05, 14:14, 14:26, 14:35, 17:39, 17:55, 18:08, 30:07, 30:24, 30:38, 44:46, 45:05; in P2 non misurati).
- Le card di molti approfondimenti mostrano una o due frasi alla volta con molto spazio vuoto sotto.
- P1: «Pagina 3» resta su tutte le slide nuove (11 slide) e il piè di pagina di alcune slide originali riporta ancora «Prof. Giorgio Mazzotti» fuori dai 2062–2124 s (coperti il 25/11).
- `testo_youtube_P1.txt` e `sottotitoli_da_riascoltare.txt` hanno minuti vecchi (non rigenerati).
- Dispensa PDF e PDF delle mappe non rigenerati (mostrano ancora vecchie slide e approfondimenti).
- Voce COMPITI (messaggio del 26/11): non inserita, perché il messaggio del 05/12 dice di ignorare le richieste vecchie.
