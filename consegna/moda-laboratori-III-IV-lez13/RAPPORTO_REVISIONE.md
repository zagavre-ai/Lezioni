# RAPPORTO DI REVISIONE · Laboratori tecnologici ed esercitazioni · «Tessuto tecnico» · Parte 1 (unica)
Tag `moda-laboratori-III-IV-lez13` · chat di produzione · 22/12/2026

## ⚠ Difetto bloccante dichiarato: cartamodelli NON rifatti in vettoriale
- I cartamodelli del pptx sono immagini raster piccole (circa 480×620 px). Nel video si vedono **quelle immagini della prof, non ridisegnate** (ingrandimento massimo circa 1,4×).
- **Controllo al millesimo da un agente separato: NON fatto** (CLAUDE.md §8). Non ci sono difetti «trovati, corretti, residui» da riportare perché il vettoriale non esiste.
- Ho provato la vettorializzazione automatica a colori: le scritte piccole (CT2, v.v., DF, nomi dei pezzi) si rovinano, quindi l'ho scartata per non consegnare figure peggiori dell'originale.
- Serve un lavoro manuale per capo (denim, chiodo, caban, piumino; circa 20 immagini). Può passare a un'altra chat: basta sostituire le immagini nei pezzi D3a, D3b, D4a, D4b, senza rifare il resto.

## Esito dei controlli
- **controllo_rapido.py: ESITO OK** (json e foglio dei fotogrammi allegati). Durata 33,58 min, 1920×1080 a 30 fps, 154 MB, −16,1 LUFS, picco −1,1 dBTP, nessuna pausa muta oltre 2,5 s, nessuna schermata ferma oltre 3 min, nessun nome della prof nel piè di pagina.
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
- Cartamodelli vettoriali e controllo al millesimo (vedi in cima).
- Misura strumentale della sincronia labbra/voce; ascolto dei nomi stranieri.
- **Quiz:** 20 domande scritte da me dal PDF (4 quiz da 5) in `quiz_argomenti.json`: **da approvare dalla master**. Nel video le schede del quiz e della verifica sono schede blu con il jingle (scatto a +0,5 s); le domande sono nei json per la pagina della lezione, non lette né mostrate nel video.
- **Sottotitoli (.vtt):** per la prof sono la trascrizione automatica con correzione di una lista di termini (giubbino, caban, sagome, cartamodello, occhielli…); **non riletti riga per riga**. Per le voci Kore sono il testo della voce (numeri in lettere).
- `trans.wav` è mixato a volume 0,5 all'inizio di ogni pezzo, con dissolvenza video di 0,4 s; sui pezzi della prof può sovrapporsi per circa 0,5 s al silenzio iniziale, non alla prima parola.
- Dispensa A4 (75 pagine): una pagina per ogni scheda, con testo invisibile selezionabile; per le schede blu animate è il fotogramma a schermata piena, non una pagina per ogni stato. Il PDF delle mappe non esiste (nessuna mappa).
- Le immagini della prof (fotografie e figurini) sono quelle del pptx alla loro risoluzione (472–680 px): **piccole**, non migliorate.
- Acquerelli: 6 della master, usati interi.
- Fondo: il video usa il bianco della codifica standard (circa 252–253 su 255), non misurato come «bianco puro».

## File
`Laboratori_Lez13_Parte1_1080p.mp4.parte_00/01` (sha256 del file intero e delle parti) · `.vtt` · `timeline_Parte1.json` · `scheda_pubblicazione_Parte1.json` · `compiti.json` · `quiz_argomenti.json` · `verifica.json` · `dispensa.pdf` · `foglio_fotogrammi_*.jpg` · `controllo_rapido_*.json`. Per ricomporre il video: `cat Laboratori_Lez13_Parte1_1080p.mp4.parte_* > Laboratori_Lez13_Parte1_1080p.mp4`.

## Controllo dell'agente separato (sui file della consegna, senza video)
- Foglio dei fotogrammi: fondo bianco, schede blu a tutto schermo, piè di pagina solo materia e «Pagina N», nome della prof solo nella fascia gialla, nessun numero di lezione: **OK**. Glossario, verifica e sigla finale non sono tra i 24 fotogrammi campionati: non verificabili dal foglio.
- Quiz (4×5): struttura e risposte giuste sostenute dal PDF: **OK**. Verifica uguale all'Excel (6 domande): **OK**. Compiti identici a quelli della prof: **OK**. Numeri e misure coerenti con il PDF: **OK**. Timeline e scheda (T1–T4, Q1–Q4, durata 2014,6 s): **OK**. Dispensa A4 orizzontale, 75 pagine, copertina senza nome della prof, testo selezionabile: **OK** (aspetto grafico non confrontato con il video).
- Difetti trovati nei sottotitoli: «Jubin», «Kaban», «perfetto», «oscellazione», «appunti trasformati»: **corretti** nel .vtt. Residui segnalati e **non corretti** (parole della prof o frammenti della trascrizione): «Che atmosferica» (1:20), «nastri strappo» (4:59), «Naturale» isolato (13:09), «confezionatura» (14:52). Campione controllato circa 6% delle righe.
- Nei sottotitoli le voci Kore hanno i numeri in lettere e la prof no: incoerenza di forma, non di contenuto.
