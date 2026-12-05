# AGGIORNAMENTO 06/12/2026 ore 00:55 (ora italiana) · correzione richiesta dalla master (messaggio 05/12 23:23)

**File nuovo (nome esatto):** `Letteratura_Lez20_Parte1_1080p_v2.mp4` (in tre parti `.parte_00`, `.parte_01`, `.parte_02`, più `.sha256`). Sostituisce `Letteratura_Lez20_Parte1_1080p.mp4` del commit ab0d328. Durata 47:46,6, video identico a prima (copiato, non ricodificato), solo l'audio è stato rifatto.

## Punti corretti
1. **Suono di transizione ripetuto** (richiesta 1): il suono suonava due volte, a 1,6 s di distanza, in due punti.
   - **45:07** (fine mappa del prof, [MAPR] → Glossario): suoni a 45:07,3 e 45:08,9. Tolto il secondo (45:08,9), che veniva dall'audio vecchio all'inizio del Glossario. Resta quello a 45:07,3.
   - **46:05** (fine Glossario → Ripasso): suoni a 46:05,1 e 46:06,7. Tolto il secondo (46:06,7), stessa causa. Resta quello a 46:05,1.
   - Come: tolto dall'audio, per 0,8 s all'inizio di Glossario e Ripasso, il pezzetto di audio vecchio (silenzio + transizione), con dissolvenza di 20 ms. Dopo quei 0,8 s la voce non è toccata (la voce parte a 1,2 s e a 1,5 s dall'inizio della scheda). Verificato con la correlazione col file `trans.wav`: un solo suono in ciascun punto; nessun altro punto del video cambiato.
2. **`t_verifica` nella scheda di pubblicazione:** `scheda_pubblicazione_Parte1.json` ora ha `t_verifica: 2841.533` (47:21,5, inizio della scheda «Verifica finale»), più `t_verifica_hms`.

## Controllo rapido (`controllo_rapido.py`)
File: `controllo_rapido_Letteratura_Lez20_Parte1_1080p_v2.json` e `foglio_fotogrammi_Letteratura_Lez20_Parte1_1080p_v2.jpg`. Esito dello strumento: **DA CORREGGERE**, per un solo errore (piè di pagina col nome del docente, vedi sotto), che la master mi ha detto di non toccare. Nessuna pausa muta, nessuna schermata ferma oltre 3 minuti, LUFS −16,6, picco −1,1 dBTP, copertina 3/3 parole. Ho guardato il foglio: coincide con quanto elencato sotto.

## Visti ma non toccati
- Piè di pagina con «Prof. Giorgio Mazzotti» su tutte le slide (186 fotogrammi, dal minuto 0:15), nel video e nel PDF delle slide.
- Schede di titolo, quiz, ripasso, riepilogo, verifica e «Compiti» ancora bianche (non blu a tutto schermo): blu e lampi li fa la master.
- Sigla iniziale (16,3 s) non è quella del kit da 15 s.
- Compiti non letti con la voce COMPITI e nessuna spiegazione di «RAI» (voci R2 e COMPITI mai arrivate): la scheda finale dei compiti è muta. Richieste vecchie, sostituite dal messaggio del 05/12.
- Testo di quiz e verifica: non controllato se dice «Rispondi · premi Controlla · poi Continua».
- Non ho riascoltato il video dopo la modifica: ho controllato solo con la correlazione sull'audio e il controllo rapido.

---

# RAPPORTO REVISIONE · Letteratura italiana V · «Carlo Emilio Gadda» · CORREZIONI 22/11 (versione 3)
Partenza: `revisione-letteratura-V-lez20` (v2 del 17/11). **Misurato** = misurato con uno strumento; **stima** = dedotto; **non verificato** = non ho potuto. Titolo esatto della lezione: «Carlo Emilio Gadda».

## 1. Misure sul video finale (misurato)
| Controllo | Risultato |
|---|---|
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica |
| Durata | **47:46,6 (2866,6 s) = 85 999 fotogrammi** (durata × 30). Sotto i 50 minuti: lezione con il solo materiale del prof, come previsto dalle regole (non si allunga) |
| Peso | 171,2 MB |
| Volume | −16,6 LUFS integrato; **parlato del prof per pezzo: D0 −16,1 · D1 −16,1 · D2 −16,3 · D3 −16,2 · D4 −16,5 · D5 −16,4 · D6 −16,2 LUFS** (tutti entro −16 ±1; D0, D3 e D6 alzati di 0,9–1,1 dB dopo la verifica indipendente); picco ≤ −1 dBTP (`ebur128=peak=true`, vedi ultima misura nel file `controllo_picco.txt`) |
| Scatto dei quiz | `controllo_jingle.py`: Q1–Q6 a **0,000 s** |
| Fermi immagine del prof | nessuno (freezedetect ≥ 1 s sui pezzi D) |
| Pause/silenzi > 2,5 s | **nessuno** (silencedetect −45 dB, d=2,5 s) |
| Sincronia labbra/voce | scarto audio finale vs audio dell'originale, 3 punti per pezzo: **−10 … −15 ms** su tutti e 7 i pezzi (correlazione dell'inviluppo, punteggio 0,77–0,95); limite 0,04 s |
| Timbro del prof | rapporto fra energia sopra 4 kHz ed energia sopra 100 Hz, 14 finestre da 30 s: originale −11,8…−19,4 dB, finale −11,9…−19,8 dB; **differenza massima 1,0 dB**, tutto fra −9 e −20 dB |
| Sottotitoli | 686 blocchi, max 2 righe da 42 caratteri, nessuna sovrapposizione; rigenerati sul video finale |
| Voce R1 (mappa) | trascritta; bordi: ultimi 50 ms max 0,0009, primi 50 ms 0,0018 (< 0,03) |

## 2. Cosa ho cambiato oggi
- **Testo a 40 px, interlinea 1,5** in tutte le card (slide del prof, approfondimenti, ripassi, glossario, riepilogo, tabella). Titoli, etichette e piè di pagina invariati.
- **Slide del prof:** a 40 px **tre card non entrano mai** (misurato nel browser su ogni terna): le slide mostrano **3 card intere dove entrano (la terza sotto il riquadro del prof, a tutta larghezza), altrimenti 2**, ognuna è una frase intera del prof (nessun «…», nessuna iniziale minuscola); quando il prof passa oltre, la finestra scorre (la card successiva non resta mai sola: l'ultima finestra riprende la card precedente). Bordo giallo + pallino giallo quando il prof **inizia** la frase (tempi parola per parola dalla trascrizione, ±1 s). La finestra segue la card in corso (le altre card del pezzo scorrono) e i pallini ripartono da 1 in ogni slide; i numeri delle card non in corso sono semplici, il pallino giallo è solo sulla card in corso. Titolo con «(1/3)», «(2/3)»… sui pezzi più lunghi di 150 s, così nessuna schermata ha lo stesso titolo per più di 3 minuti (massimo misurato 147 s per finestra).
- **Una sola mappa, quella del prof** (`MAPPE/LEZIONE 20.pdf`), ridisegnata nel **modello BES approvato** (colori pesca/celeste/paglierino/menta/lilla con legenda in alto a destra, testo 34–50 px, frecce blu notte, stesse parole). Si costruisce **ramo per ramo** mentre la voce Kore **R1** la legge (riquadro acceso in giallo finché la voce parla); alla fine la mappa intera resta ferma **4 s**. Posizione: prima del glossario, una volta sola. La mappa del prof di questa lezione **non ha marchio né foto**: non c'era niente da togliere.
- **Copertina:** titolo esatto; introduzione del prof sopra la copertina **57,8 s** (< 3 minuti); nessun riquadro del prof nell'introduzione animata.
- **Audio:** pause > 2,5 s eliminate (jingle `repaso/titolo/finale` nelle schede che restavano in silenzio: fine mappa, verifica finale, compiti, finale); nessun pezzo del prof alterato di timbro (§ 1).
- **Dispense:** `Letteratura_Lez20_slide.pdf` (A4 orizzontale, **61 pagine**) identica alle slide del video, a tutta larghezza, con **testo vero** (vettoriale, selezionabile e leggibile dalla sintesi vocale: l'estrazione del testo dà le parole giuste, ma con le etichette spaziate in lettere separate, p.es. «L A V I TA»); copertina con solo materia e titolo; piè di pagina materia + pagina, **senza il nome del docente**. `Letteratura_Lez20_mappe.pdf`: copertina identica con «MAPPE» + la mappa.
- **File rigenerati sul video finale:** `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json` (titolo «Letteratura V · Lezione 20 · Carlo Emilio Gadda», inizio_s/quiz_s/durata_s/t_verifica/t_compiti nuovi), `quiz_argomenti.json` e `verifica_finale.json` (le domande restano quelle del prof, i secondi stanno nella scheda).
- Ripresa dei lavori del 17/11 (già nel video): pezzi del prof contigui e tagliati a fine frase; audio del prof a 48 kHz corretto; jingle e transizioni `trans.wav` su ogni cambio di pezzo; card in corso gialla.

Tabella **secondo vecchio → nuovo** (durata 3290,4 → 2866,6 s):
| Pezzo | v1 del 16/11 (s) | ora (s) |
|---|---|---|
| T1 | 112.4 | 113.1 |
| Q1 | 688.6 | 624.4 |
| T2 | 693.9 | 629.7 |
| Q2 | 1350.3 | 1218.8 |
| T3 | 1355.6 | 1224.1 |
| Q3 | 1708.1 | 1513.6 |
| T4 | 1713.4 | 1518.9 |
| Q4 | 2143.2 | 1873.7 |
| T5 | 2148.5 | 1879.0 |
| Q5 | 2450.4 | 2124.8 |
| T6 | 2455.7 | 2130.1 |
| Q6 | 3048.4 | 2652.7 |
| GL1 | 3132.6 | 2708.9 |
| RF1 | 3190.5 | 2766.7 |
| VER | 3265.3 | 2841.5 |
| COMP | 3284.1 | 2860.3 |

## 3. Pezzi del prof: inizio e fine (misurato dalla trascrizione dell'originale)
| Pezzo | inizio (min) | fine (min) | prime parole | ultime parole | frase finita |
|---|---|---|---|---|---|
| D0 | 0:54 | 1:52 | «Buongiorno a tutti e benvenuti alla lezione su Carlo Emilio Gadda» | «…una fotografia di Carlo Emilio Gadda.» | sì |
| D1 | 1:58 | 7:00 | «Vediamo nella vita.» | «…segnata da profondi avvenimenti luttuosi.» | sì |
| D2 | 10:35 | 16:51 | «Ecco, vediamo però la poetica gaddiana…» | «…primo dopoguerra. Allora, il Giornale di guerra e di prigionia.» | sì (enunciato che annuncia il tema) |
| D3 | 20:29 | 23:17 | «Andiamo pure su quest'altra slide, il Giornale appunto di guerra e di prigionia…» | «…è sicuramente La cognizione del dolore.» | sì |
| D4 | 25:24 | 29:07 | «Pubblicato inizialmente a puntate, i famosi romanzi a puntate.» | «…della mediocrità del mondo.» | sì |
| D5 | 31:24 | 33:41 | «Altre opere: L'Adalgisa, Eros e Priapo…» | «…ma anche di incredibilmente polemico.» | sì |
| D6 | 35:35 | 40:07 | «Bene, il giallo filosofico, Quer pasticciaccio brutto de via Merulana.» | «…il contenuto e le modalità che abbiamo delineato.» | sì (fine della registrazione) |
Ogni attacco e ogni fine cadono in una pausa (minimo di energia, ≥ 0,4 s): nessuna parola mozzata.

## 4. Controllo severo della master (`controllo_severo.py`, una schermata ogni 30 s)
Lo strumento si installa con `apt-get update && apt-get install tesseract-ocr`; un giro intero richiede 30–100 minuti in questa macchina. Sette giri:
| Giro | Esito | Errori | Correzione |
|---|---|---|---|
| 1 | RESPINTA | 2 slide con lo stesso titolo > 3 min; 4 tratti «card sola» | finestre sulla card in corso, titolo «(k/N)», pallini da 1 in ogni slide |
| 2 | RESPINTA | 4 «card sola» (OCR non legge i numeri nei pallini blu) | numeri semplici, pallino giallo solo sulla card in corso |
| 3 | RESPINTA | 5 «card sola» (OCR legge «1.») | numeri più grandi e staccati |
| 4 | RESPINTA | 3 «card sola» | numeri più grandi ancora |
| 5–6 | – | – | **3 card per slide** dove entrano a 40 px (la terza card sta sotto il riquadro del prof, a tutta larghezza); pezzo con slide ferma > 170 s diviso in finestre |
| 7 (video consegnato) | **RESPINTA solo per 4 tratti «card sola» > 60 s**: 10:45 (120 s), 21:15 (90 s), 27:45 (90 s), 36:15 (90 s) | – | vedi sotto |
**Tutti gli altri controlli dello strumento passano:** copertina con titolo esatto (90 s), nessuna schermata identica, nessun titolo uguale > 3 min, nessun «…», volume −16,6 LUFS, nessuna pausa > 3 s, durata, timbro (tono 145–164 Hz).
**Perché ritengo i 4 tratti un falso allarme (da guardare a occhio, con la master):** lo strumento conta le card leggendo con l'OCR il numero 1–3 all'inizio di ogni riga con confidenza > 50; nelle quattro finestre l'OCR legge solo un numero. A vista le slide hanno **2 o 3 card numerate** (guardati i fotogrammi a 10:50, 21:30, 28:00, 36:30: slide con 2–3 card, ognuna una frase intera, bordo giallo sulla card in corso). Non sono riuscita a rendere i numeri leggibili all'OCR in tutti i casi senza cambiare lo stile (provati 4 stili). **Decisione alla master:** accettare questi 4 tratti dopo controllo visivo, oppure indicare un altro modo di numerare le card.
Le segnalazioni «card con iniziale minuscola» sono righe di continuazione di card che vanno a capo (lo strumento le tratta come «da guardare», non come errori).

## 5. Controllo di un agente separato (lista §11)
Un agente che non ha montato la lezione ha spuntato la lista (51 chiamate, ~70 fotogrammi, PDF, vtt, json). **Esiti OK:** tagli su frase intera (6 su 7 verificati sulla trascrizione, D4 «non verificabile senza ascolto» perché la trascrizione dell'ultima frase è frammentata); nessun fermo immagine del prof; card sempre 2 per slide e intere, nessun «…», bordo giallo; nessuna schermata identica > 3 minuti (massimo 135 s) e nessuna card sola; riquadro 4:3 (412×309) solo nei pezzi D e mai nell'introduzione animata; nome del docente mai a schermo se non in fascia e piè di pagina e mai nei sottotitoli; mappa unica del prof con i testi dei riquadri identici parola per parola; jingle quiz OK; peso, fotogrammi, fondo bianco e nessun numero di lezione OK; glossario, quiz da 5 domande, verifica da 10 domande e compiti presenti; PDF A4 orizzontale con testo selezionabile e senza nome del docente.
**Difetti trovati e come li ho trattati:**
| Difetto | Esito |
|---|---|
| D3 −17,1 LUFS (fuori da −16 ±1); D0 −17,0 e D6 −17,2 al limite | **corretti**: guadagno +0,9/+1,0/+1,1 dB con limitatore; ora tutti −16,1…−16,5 |
| Titolo a due righe di «Quer pasticciaccio brutto de via Merulana» (approfondimento 6): la barretta blu tagliava «Quer» e «Merulana» | **corretto** (barretta sotto la seconda riga) e scheda rifatta |
| Il riquadro del prof compare/sparisce di colpo all'inizio/fine dei pezzi D (la slide fa dissolvenza, il riquadro no) | **NON corretto**: serve rifare i 7 pezzi D con dissolvenza del riquadro (~25 min di calcolo): da fare con la master |
| La dispensa non ha il riquadro «ARGOMENTI» della copertina del video | voluto dalla regola (dispensa: solo materia e titolo); segnalato |
| Dopo la scheda nera con avviso diritti seguono Compiti (CI1, COMP) | è l'ordine delle regole (§3.4: sigla finale, poi intro Compiti e compiti): nessuna azione |
| «RAI» non spiegata a schermo né a voce | **NON corretto**: serve voce nuova Kore (R2) |
| Sigla 16,3 s «[ANALISI TESTUALE]» (versione del montaggio precedente) diversa dal file `kit/sigle/Sigla_Letteratura_15s.mp4` (15 s, stessa animazione con tempi diversi) | **NON sostituita**: cambiare la sigla sposta di 1,3 s tutti i tempi (quiz, scheda). Decide la master |
| D5 comincia con ≈ 1,4 s di silenzio prima della prima parola | segnalato (< 2,5 s) |
| Misura «36 px»: corpo del testo ≈ 40 px (maiuscole alte 28 px) | corpo 40 px come da regola |

## 6. Cosa NON ho verificato / limiti
- **Ascolto umano: nessuno.** Fruscio, ronzio, «metallico» e pronuncia delle voci Kore: non verificati. Nella trascrizione automatica ci sono forme sospette da riascoltare: «il docente» (≈ 18:07 nella v1), «gattiano», «Mar Adal», «Dal Gisa», «brutto di via Merulana» (R1 e altre voci). Voce R1: nella trascrizione «I testi» risulta illeggibile.
- **Sigle:** «RAI» compare nell'approfondimento sulla vita (scheda «La svolta») e nella voce narrante, **senza spiegazione** («RAI, cioè Radiotelevisione italiana»): per rispiegarla serve una voce nuova Kore (R2) — **da fare con la master**.
- **Sottotitoli:** il controllo del kit sul loro attacco (entro 0,3 s) era 70 % su 23 blocchi nella v2 (soglia 80 %): non rilanciato sul video finale; dubbi di testo del parlato del prof elencati nel rapporto del 17/11.
- **Caselle della mappa:** i tempi di comparsa vengono dai tempi della trascrizione di R1 (stima ±0,3 s), non da voci separate per riquadro.
- **Foto di Gadda** (ritaglio dal video del prof): bassa risoluzione, ingrandita; la webcam (246×137 px nel video originale) è ingrandita 2,25×: morbida; capelli al bordo già nell'originale. Le slide originali `.pptx` della lezione 20 non sono nella release.
- **Dispensa:** stessi modelli HTML del video; confronto pagina per pagina fatto a vista su un campione, non a pixel.
- **Date/anomalie del prof:** La meccanica: il prof dice «1924-28», schede e voce «1924»; nessun'altra discordanza.
