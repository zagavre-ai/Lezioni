# RAPPORTO DI REVISIONE · Laboratori tecnologici ed esercitazioni · «Tessuto tecnico» · Parte 1 (unica)
Tag `moda-laboratori-III-IV-lez13` · chat di produzione · consegna 22/12/2026, riconsegna figure 27/12/2026

## Riconsegna del 27/12: cartamodelli e figurini ridisegnati in vettoriale
Su richiesta della master (decisione di Sara) ho rifatto **solo le scene con le figure** (pezzi D3a, D3b, D4a, D4b). Voce della prof, tagli, tempi, voci Kore, quiz, compiti e sottotitoli non sono stati toccati: la timeline è **identica** a quella già consegnata (`timeline_Parte1.json`, 2014,5 s), quindi `.vtt` e scheda restano validi. Una sola ricodifica.

**Cosa è stato fatto**
- 21 immagini ridisegnate in SVG (cartella `vettoriali/`, file `figura_N.svg`): linee e curve vere, riempimenti, punti, tratteggi rossi, **testo vero in Figtree** (CT2, v.v., DF, nomi dei pezzi, «Plat», didascalie, paragrafi «Valore della vestibilità…»), colori della prof.
- Metodo: per le 17 figure a linee (mappe e sagome) ho **tracciato** le linee dall'originale ingrandito 4× (scheletro → rette e curve di Bézier), i riempimenti a contorno, le scritte rilette a occhio e riscritte come testo. Per i 4 «Plat + Rappresentazione dei volumi» (giubbino, chiodo, caban, piumino) il disegno a mano libera (plat, figurino, griglia, sovrapposizione rossa) è **tracciato a contorno** (potrace), mentre titoli, DAVANTI/DIETRO e paragrafo sono testo vero.
- Nel video le figure sono mostrate a schermo (≈1,4×) e poi con **inquadrature ingrandite** (fino a 3,2×) sui gruppi di pezzi, nel resto del tempo; la dispensa ha la figura intera.
- **Restano raster (non ridisegnate):** la tabella di foto (immagine 5), le foto 2–4 e i figurini acquerellati/illustrazioni 7, 12, 21, 26 (sono illustrazioni e foto, non cartamodelli con misure). Da dire a Sara.

**Controllo al millesimo (agenti separati da chi ha disegnato), a 4×**
Primo controllo su 21 figure, secondo su 12 dopo le correzioni. Misure su contorno/inchiostro (scritte escluse), sull'originale rispetto all'SVG: % dei punti oltre 1,5 px / oltre 2 px.
| Figura | oltre 1,5 px | oltre 2 px | Esito dell'agente |
|---|---|---|---|
| 8 | 2,6% | 1,8% | non passa (riprese) |
| 9 | 1,8% | 0,8% | passa |
| 10 | 0,1% | 0,0% | passa |
| 13 | 4,5% | 2,7% | non passa |
| 14 | 1,0% | 0,5% | passa (1° controllo) |
| 15 | 0,5% | 0,3% | non passa (linee rosse staccate da F1 di ≈4 px) |
| 16 | 0,0% | 0,0% | non passa (scritta «trapuntata» piccola; linea centrale a tratti) |
| 17 | 0,1% | 0,1% | non passa |
| 18 | 0,6% | 0,2% | non passa |
| 19 | 0,0% | 0,0% | passa |
| 22 | 0,4% | 0,3% | non passa (linea rossa doppia ridotta a una) |
| 23 | 0,0% | 0,0% | non passa (artefatto sulla striscia «Alamaro») |
| 24 | 0,3% | 0,2% | non passa |
| 25 | 0,6% | 0,0% | non passa (ultima riga) |
| 27, 28 | ≤0,1% | ≤0,1% | passano con riserva |
| 29 | 0,0% | 0,0% | non passa (manca la linea tratteggiata interna) |
| 30 | 0,1% | 0,1% | non passa (la «M» si sovrappone a un'altra scritta) |
| 6, 11, 20 | 1,2 / 0,1 / 0,3% | 0,3 / 0,0 / 0,1% | difetti lievi sul testo / ultima riga |
Le percentuali sono basse ma **non bastano**: il controllo a occhio ha trovato difetti locali.

**Difetti trovati e corretti:** scritte di 8, 10, 22, 25 messe nel posto sbagliato o mancanti (numerazione dei candidati cambiata): rifatte; «DAVANTI/DIETRO» doppi in 25: corretti; didascalie di 8: corrette; «F» mancante in 22: aggiunta; DF mancanti o con buchi nei pezzi azzurri (23, 24): aggiunti; crocette di cucitura (23, 24) rese come segni veri; linee troppo spesse/chiare: spessore e grigio ricalibrati; ultima riga di 20 («tessuto scelto)») completata.
**Difetti residui (NON corretti, da portare a Sara):**
- 8, 9: le riprese rosse tratteggiate che convergono verso D3/D4 (e R3/R7 in 9) sono rese come una sola linea o in parte mancanti.
- 22, 24: i tratteggi rossi doppi verso M sono ridotti a uno; in 24 manca il piccolo segmento azzurro F–F2 e «F3» ha una spaziatura troppo larga.
- 13: etichetta DF di «Paramontura del fondo» resa male; tratteggio rosso un po' staccato dal contorno.
- 15, 16, 17, 18: linee rosse staccate da F1 (≈4 px), linea centrale a tratti in 16 e 18, scollo e cerchio della tasca di 17 non fedeli (fino a 24 px), «a)» «b)» e «trapuntata» in testo troppo piccolo.
- 29: manca la linea tratteggiata interna; 30: «M» sovrapposta; 23: artefatto su «Alamaro».
- 6, 11, 20, 25: tratto rosso un po' più spesso dell'originale; **l'ultima riga del paragrafo è tagliata già nell'immagine della prof** (20 e 25): ho riportato solo ciò che c'è.
- Il carattere del testo è Figtree, non il serif della prof; i testi sono gli stessi.
Quindi la regola «rette entro 1,5 px, curve entro 2 px, scritte tutte identiche» **non è rispettata per tutte le figure**: passano 9, 10, 14, 19 (e con riserva 27, 28). Per le altre serve un ritocco manuale mirato (elenco sopra). Non ho potuto mostrare «OK» dove il controllo ha trovato difetti.

## Esito dei controlli
- **controllo_rapido.py: ESITO OK** sul video riconsegnato (27/12; json e foglio allegati; ho guardato il foglio). Durata 33,58 min, 1920×1080 a 30 fps, 154 MB, −16,1 LUFS, picco −1,1 dBTP, nessuna pausa muta oltre 2,5 s, nessuna schermata ferma oltre 3 min, nessun nome della prof nel piè di pagina.
- **controllo_jingle.py:** scatto dei quiz Q1–Q4 a +0,001/+0,002 s (OK). La scheda della verifica ha lo stesso scatto a +0,5 s ma non è nel controllo automatico.
- Schermata ferma più lunga: 50,6 s (limite Caputi 90 s).
- Il primo montaggio era DA CORREGGERE (picco +0,2 dBTP e 13 pause mute di 2,6–2,8 s). Corretto con limitatore e code delle schede accorciate; controllo ripetuto fino a OK.
- Controllo dell'agente separato (§11): vedi in fondo.

## Struttura (una sola Parte, 33,6 min)
Sigla 15 s · copertina con voce di benvenuto · 4 argomenti (titolo con jingle, prof con card sincronizzate nel tondo, approfondimento animato Kore, ritorno «Ora torniamo dalla professoressa», pillola di ripasso, quiz) · glossario · ripasso finale · verifica di sbarramento · sigla finale con diritti · intro «Compiti» · compiti letti da Kore. **Niente mappe** (la prof non le ha fatte: ogni argomento chiude con la pillola). Lezione sotto i 65 min: una sola Parte, nessuno «spiegone».

## Pezzi della prof: inizio e fine (frase intera)
| Pezzo | Inizio nel video | Prime parole | Fine nel video | Ultime 8 parole | Frase finita |
|---|---|---|---|---|---|
| D1a (A1P1) | 0:44.2 | Terminiamo quindi le nostre lezioni dedicate ai… | 3:16.1 | …cui viene attuato per la realizzazione dei capi. | sì |
| D1b (A1P2) | 3:59.8 | Un capo tecnico quindi si distingue più… | 6:04.2 | …di 168 cm come altezza e taglia 42. | sì |
| D2a (A2P1) | 6:43.0 | L'unità è sempre utilizzata è sempre l'unità… | 9:22.2 | …quindi questi quattro modelli relazionati ai tessuti tecnici. | sì |
| D3a (A3P1) | 10:35.0 | Partiamo dal nostro zubbino in denim.… | 15:01.6 | …e avremmo del lavoro e del materiale sprecato. | sì |
| D3b (A3P2) | 15:43.1 | Arriviamo al nostro chiodo. Il chiodo, abbiamo… | 21:06.3 | …del suo agio per poter essere in bussato. | sì |
| D4a (A4P1) | 21:44.9 | Infine arriviamo al nostro cava nautico resinato.… | 25:53.9 | …per evitare diciamo un assemblaggio sbagliato. | sì |
| D4b (A4P2) | 26:35.8 | Il piumino reversibile è invece diciamo un… | 30:08.3 | …tessile in tutti, diciamo, i suoi aspetti finali. | sì |

Tagli del parlato: solo pause tra due frasi oltre 1,2 s accorciate a 0,6 s (9 tagli in tutto, pause tra 1,2 e 2,5 s). Tutti i pezzi cominciano e finiscono su frasi intere, controllate sulla trascrizione. D4a finisce con «…per evitare diciamo un assemblaggio sbagliato», che chiude la frase cominciata prima (la trascrizione automatica l'aveva spezzata). L'introduzione della prof (D1a) dura 2,5 min.

## Proposte di taglio (decide Sara, NON eseguite)
- Negli ultimi 40 s della lezione (sorgente 1456–1496 s) la prof annuncia «dalla prossima lezione… taglie, stesura, piazzamenti, confezionamento»: è fuori tema, ma l'ho lasciato.
- Esitazioni «uh», «ehm» (sorgente 146 s, 347 s, 1116 s): lasciate nel parlato; tolte solo dai sottotitoli.
- Nessuna ripetizione lunga da togliere.

## Audio della prof
- Pulizia: filtro dei bassi a 80 Hz e riduzione leggera del rumore; poi −16 LUFS e limitatore (−1,5 dBFS) su tutto il video.
- **Timbro** (acuti sopra 4 kHz rispetto a sopra 100 Hz, 100 s di parlato): originale −5,8 dB, finale −7,7 dB. Cambia di 1,9 dB, la voce non è rovinata. Il valore assoluto non cade nella fascia −9/−20 dB della regola perché l'originale è già più brillante: **da guardare alla master**.
- L'audio originale della prof ha picchi a 0 dBFS (+3,6 dBTP misurati dopo il montaggio, prima del limitatore): è già tagliato in origine. Il limitatore è l'unico intervento.
- Sincronia labbra e voce: video e audio sono tagliati insieme dallo stesso ingresso, quindi lo scarto è nullo per costruzione; **non misurato** con strumento.

## Tondo della prof
Posizione misurata su fotogrammi a 100, 600 e 1200 s (centro 810,437; raggio 30 px nel sorgente 852×480). Ritaglio 60×60 px ingrandito a 280 px (circa 2× il tondino a 1080p), maschera tonda, correzione colore leggera, fascia gialla con nome e materia.

## Controllo materiale e refusi
- Le card usano le frasi del PDF parola per parola. Due adattamenti: «Spesso accade che… quotidiano» è tagliata prima di «, come evidenziato nelle seguenti categorie:»; «Ogni sagoma deve contenere precise indicazioni esplicative» è senza i due punti.
- Nessun refuso da correggere trovato nelle nostre grafiche. Sigle spiegate sullo schermo: UA, DF, DT, CAD, v.v.
- **Anomalie nel materiale della prof (non corrette, da portare a Sara):**
  1. Chiodo: la slide delle vestibilità dice «da v.v. +3° fino a v.v. +5°» (la prof dice «tra 3 e 5»); la descrizione dice «tra v.v. +4° e v.v. +5°» (la prof dice «4 e 5»). Riportate entrambe come dette.
  2. Caban: la slide delle vestibilità dice «tra v.v. +8° e v.v. +10°», la descrizione «v.v. +10°». Il quiz Excel chiede «+8° e +10°».
  3. A voce la prof dice «taglia standard, ovvero la 42 cm»; nel PDF è «taglia 42». Sulle card c'è «taglia 42».
  4. La sigla «v.v.» non è mai spiegata dalla prof. Nelle nostre grafiche l'ho scritta «valore della vestibilità», come nell'immagine «Valore della vestibilità: v.v. +2°/+3°».
  5. Nome della materia: il PDF dice «Laboratori tecnologici - Tecnico Sistema Moda»; i compiti «Laboratori tecnologici ed esercitazioni»; il modello Gonna ha «ESERCITAZIONE» al singolare; l'avvio dice «(Tecnico Istituto Moda)». Ho usato **«Laboratori tecnologici ed esercitazioni» · Tecnico Sistema Moda · III e IV anno**. La master controlli.
  6. L'Excel ha **6 domande** (non 5): la verifica è di 6, soglia 80% (servono 5 su 6).
  7. In alcune immagini dei cartamodelli, a bassa risoluzione, la scritta «Plat» sembra «Piat»: non corretta.
- Compiti: **4 consegne** nella cartella ufficiale.

## Voci Kore
Usate tutte le 13 voci arrivate (benvenuto, 4 approfondimenti, 4 pillole, glossario, ripasso, «Ora torniamo dalla professoressa», compiti). Similarità della trascrizione 0,93–1,00 e bordi 0,0 (controllo della master). Dissolvenza di 30–40 ms su ogni voce. L'inizio dell'ultima frase dei compiti («Svolgi i compiti qui sotto…», 75,7 s) l'ho trovato trascrivendo la voce. «Ora torniamo dalla professoressa» è un solo file usato tre volte, dopo i tre approfondimenti che interrompono la prof. **Non ascoltati da me** i nomi stranieri (perfecto, montgomery, denim, caban, carré, coulisse): li controlli la master.

## Cosa non è stato fatto o non è stato verificato
- Cartamodelli vettoriali: fatti ma **con difetti residui** (vedi «Riconsegna del 27/12»). Il ricontrollo dopo le ultime correzioni (11, 20, 25) non è stato rifatto da un agente.
- Misura strumentale della sincronia labbra/voce; ascolto dei nomi stranieri.
- **Quiz:** 20 domande scritte da me dal PDF (4 quiz da 5) in `quiz_argomenti.json`: **da approvare dalla master**. Nel video le schede del quiz e della verifica sono schede blu con il jingle (scatto a +0,5 s); le domande sono nei json per la pagina della lezione, non lette né mostrate nel video.
- **Sottotitoli (.vtt):** per la prof sono la trascrizione automatica con correzione di una lista di termini (giubbino, caban, sagome, cartamodello, occhielli…); **non riletti riga per riga**. Per le voci Kore sono il testo della voce (numeri in lettere).
- `trans.wav` è mixato a volume 0,5 all'inizio di ogni pezzo, con dissolvenza video di 0,4 s; sui pezzi della prof può sovrapporsi per circa 0,5 s al silenzio iniziale, non alla prima parola.
- Dispensa A4 (79 pagine, rigenerata il 27/12; il controllo dell’agente sulla versione da 75 pagine non è stato ripetuto): una pagina per ogni scheda, con testo invisibile selezionabile; per le schede blu animate è il fotogramma a schermata piena, non una pagina per ogni stato. Il PDF delle mappe non esiste (nessuna mappa).
- Le foto e i figurini illustrati della prof (immagini 2–5, 7, 12, 21, 26) sono quelle del pptx alla loro risoluzione (472–680 px): **piccole**, non migliorate.
- Acquerelli: 6 della master, usati interi.
- Fondo: il video usa il bianco della codifica standard (circa 252–253 su 255), non misurato come «bianco puro».

## File
`Laboratori_Lez13_Parte1_1080p.mp4.parte_00/01` (sha256 del file intero e delle parti) · `.vtt` · `timeline_Parte1.json` · `scheda_pubblicazione_Parte1.json` · `compiti.json` · `quiz_argomenti.json` · `verifica.json` · `dispensa.pdf` (79 pagine, rigenerata con le figure vettoriali) · `vettoriali/` (21 SVG) · `foglio_fotogrammi_*.jpg` · `controllo_rapido_*.json`. Per ricomporre il video: `cat Laboratori_Lez13_Parte1_1080p.mp4.parte_* > Laboratori_Lez13_Parte1_1080p.mp4`.

## Controllo dell'agente separato (sui file della consegna, senza video)
- Foglio dei fotogrammi: fondo bianco, schede blu a tutto schermo, piè di pagina solo materia e «Pagina N», nome della prof solo nella fascia gialla, nessun numero di lezione: **OK**. Glossario, verifica e sigla finale non sono tra i 24 fotogrammi campionati: non verificabili dal foglio.
- Quiz (4×5): struttura e risposte giuste sostenute dal PDF: **OK**. Verifica uguale all'Excel (6 domande): **OK**. Compiti identici a quelli della prof: **OK**. Numeri e misure coerenti con il PDF: **OK**. Timeline e scheda (T1–T4, Q1–Q4, durata 2014,6 s): **OK**. Dispensa A4 orizzontale, 75 pagine, copertina senza nome della prof, testo selezionabile: **OK** (aspetto grafico non confrontato con il video).
- Difetti trovati nei sottotitoli: «Jubin», «Kaban», «perfetto», «oscellazione», «appunti trasformati»: **corretti** nel .vtt. Residui segnalati e **non corretti** (parole della prof o frammenti della trascrizione): «Che atmosferica» (1:20), «nastri strappo» (4:59), «Naturale» isolato (13:09), «confezionatura» (14:52). Campione controllato circa 6% delle righe.
- Nei sottotitoli le voci Kore hanno i numeri in lettere e la prof no: incoerenza di forma, non di contenuto.
