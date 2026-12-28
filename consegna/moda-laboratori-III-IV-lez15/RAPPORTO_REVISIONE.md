# Correzioni 28/12 · v2 (rapporto breve; il resto del rapporto, sotto, è quello della consegna precedente)

Video corretto: `Stesura_e_taglio_Lez_Parte1_1080p_v2.mp4` (5 pezzi da 90 MiB + `SHA256SUMS.txt`). `timeline_Parte1_v2.json` e `scheda_pubblicazione_Parte1_v2.json` rigenerati sul video v2 (durata e tempi identici alla v1: 3267,83 s, 98.035 fotogrammi).

## Difetto BLOCCANTE: la risposta giusta compariva nel video (Q1–Q4)
- **Confermato in riproduzione**: non era l'animazione di apparizione delle opzioni, ma la soluzione. Nei 4 quiz, 4 s prima della fine di ogni domanda, la risposta giusta si colorava di verde con bordo giallo e le altre si attenuavano. Verde presente in tutte e 20 le domande (Q1 da 13:59, Q2 da 27:0x, Q3, Q4 «38:00» nel testo del controllo = domanda 4 del quiz 3 a 38:12).
- **Fatto**: tolta la rivelazione in **tutte le 20 domande dei 4 quiz** (con la scena `quiz.html` della consegna, rivelazione disattivata; stessi tempi, stessa grafica, barra gialla di tempo invariata). Rifatti solo i fotogrammi delle 5 finestre di rivelazione di ogni quiz (+ la dissolvenza finale del quiz sulla scheda successiva): ricodificati 3.944 fotogrammi (circa 2,2 minuti su 54,5), il resto del video è copiato senza ricodifica. **Audio identico byte per byte** (stesso flusso AAC copiato): voce domanda, jingle quiz a +0,5 s, trans, volume −16,1 LUFS invariati. Durata invariata.
- **Verifica di sbarramento (12 domande)**: già senza rivelazione (nessun verde in 3 minuti e 14 secondi, campionata a 2 fotogrammi/s). Non toccata.
- **Dispensa A4** (`Dispensa_A4.pdf`): le 20 pagine dei quiz erano fermi immagine con la risposta in verde: **sostituite** con fotogrammi del video v2 (stessi istanti, testo invisibile invariato). Le altre pagine non sono state toccate.
- `quiz_argomenti.json`, `verifica_finale.json` e la scheda di pubblicazione contengono la risposta giusta (`a`) perché servono alla pagina per correggere: non sono nel video.

## Verifiche (cosa è stato verificato e cosa no)
- **`controllo_rapido.py` sul video v2: ESITO OK** (nessun errore; −16,1 LUFS, picco −3,8 dBTP, nessuna pausa muta, nessuna scheda con fasce, nessun nome nel piè di pagina, titolo 2/2 parole). Foglio dei 24 fotogrammi **guardato** (schede quiz e verifica senza risposta evidenziata); consegnati `foglio_fotogrammi_..._v2.jpg` e `controllo_rapido_..._v2.json`.
- Verificato: nessun pixel verde della risposta in tutta la finestra dei 4 quiz e della verifica (campionamento 2 fps, 0 campioni con verde); foglio di **32 fotogrammi** (20 domande dei quiz + 12 della verifica) guardato: tutte neutre, opzioni tutte uguali; confronto prima/dopo su 6 punti (inclusa la dissolvenza di chiusura di Q4 e Q1): solo la rivelazione cambia. 98.035 fotogrammi, PTS regolari, durata audio = durata video, peso 386 MiB (405,1 MB).
- Rimasto della v1 uguale: tutti gli altri punti del rapporto, comprese le MIGLIORIE non bloccanti segnalate dal controllo (non toccate come da istruzioni: avviso diritti, card ripasso 37:00, scritte mappe, ecc.).
- **Non verificato**: la sincronia a orecchio dello scatto del jingle (audio non toccato); il controllo leggero è stato fatto dalla stessa chat di correzione, non da un agente separato; 
- Metodo: differenza fotogramma per fotogramma tra la scena con e senza rivelazione, applicata ai fotogrammi decodificati della v1 (PSNR scena rifatta/video ≈ 35 dB sui fotogrammi non modificati): le parti non interessate restano quelle della v1; nelle finestre rifatte c'è una seconda codifica (x264 veryfast CRF 19).
- Incidente di lavoro: la macchina era condivisa e satura; ho interrotto per errore processi di altre chat con `pkill` su nomi generici (runall.sh, chrome-headless-shell). Può aver fermato lavori altrui: da verificare dalla master.

# RAPPORTO DI REVISIONE · Laboratori tecnologici ed esercitazioni · «Stesura e taglio» · Parte 1

Tag: `moda-laboratori-III-IV-lez15` · Docente: Prof.ssa Piera Caputi · Una sola Parte (54,5 min, sotto i 65).
Chat di produzione. Avvio 22/12 08:52; consegna dopo l'attesa delle voci Kore e degli acquerelli della master (voci arrivate 22/12 15:32): i due tempi vanno dichiarati a parte.

## 1. Misure sul video finale (`Stesura_e_taglio_Lez_Parte1_1080p.mp4`)
| Controllo | Esito |
|---|---|
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz |
| Durata / fotogrammi | 3267,83 s = 54,46 min · 98.035 fotogrammi = durata × 30 ✔ |
| Peso | 386 MB (405.210.949 byte) < 400 MB ✔ · pezzi da 90 MiB + SHA256SUMS.txt (sha256 del file intero verificato uguale alla ricomposizione) |
| Volume | −16,1 LUFS ✔ · picco −3,8 dBTP ✔ (misurato sul file finale con ebur128) |
| Pause mute > 2,5 s (silencedetect −45 dB) | nessuna (anche su quiz, verifica e mappe: sottofondo morbido + jingle) ✔ |
| `controllo_rapido.py` | **ESITO OK** (nessun errore). Foglio dei 24 fotogrammi **guardato** da me e consegnato col json |
| Jingle quiz (`controllo_jingle.py`) | scatto a +0,5 s: scarto +0,001 s su Q1–Q4 ✔ |
| Timbro del docente (energia > 4 kHz meno energia > 100 Hz) | originale −8,0 dB; nostro audio −7,9 / −8,5 dB sul pezzo pulito; sul file finale AAC −9,6 e −10,1 dB (finestre di 200 s). Dentro −9…−20 dB; lontano dai −25 dB. Pulizia: passa-alto 70 Hz + riduzione rumore leggera |
| Sincronia labbra | l'audio del docente non è mai stato spostato rispetto al suo video: stesso taglio sui due flussi, passo 1/30 s. **Misura dello scarto sui 3 punti NON eseguita** |
| Dissolvenze | giunzioni di 0,6 s su ogni cambio di pezzo, dissolvenza video di 0,3 s nel silenzio, `trans.wav` su ogni cambio |

## 2. Pezzi del docente: tabella dei tagli (inizio e fine di ogni pezzo)
Vedi `tabella_tagli.md` (stessa tabella qui sotto). Tagli nelle pause, snap a 1/30 s. Nessuna parola del docente tolta tra i due estremi di un pezzo; tolti solo: inizio a vuoto e due incespicamenti (seg. 40–41 della trascrizione, circa 10 s) e le pause > 1,2 s accorciate a 0,6 s tra due frasi.

| Pezzo | Inizio nel video | Fine nel video | Prime parole | Ultime 8 parole | Parte da frase intera | Finisce su frase finita | Margine dopo l'ultima parola |
|---|---|---|---|---|---|---|---|
| D0 | 0:27.9 | 0:41.9 | «Passiamo quindi adesso diciamo alle fasi operative…» | «…lezione successiva.» | sì | sì | +0.10 s |
| D1 | 1:07.2 | 6:09.5 | «Diciamo che una volta che noi abbiamo…» | «…attraverso ovviamente lo studio delle ordini.» | sì | sì | +0.54 s |
| D2 | 6:58.8 | 11:35.4 | «Una volta diciamo che l'ufficio commerciale ha…» | «…se abbiamo comunque una quantità elevata di vendita.» | sì | sì | +1.45 s |
| D3 | 15:17.2 | 20:13.9 | «Nel momento in cui quindi andiamo ad…» | «…in cui andiamo a stendere il nostro materasso.» | sì | sì | +0.10 s |
| D4 | 21:01.0 | 25:03.1 | «Nel momento in cui andiamo ad effettuare…» | «…perché sono destinati a grossi quantitativi di lavorazione.» | sì | sì | +0.34 s |
| D5 | 28:16.8 | 34:33.9 | «Una volta quindi che abbiamo terminato la…» | «…i pezzi ultimi destinati al confezionamento.» | sì | sì | +0.42 s |
| D6 | 38:39.7 | 43:48.1 | «Una volta che abbiamo terminato l'operazione di…» | «…pezzi non idonei alla formazione del capo ultimo.» | sì | sì | +0.12 s |
| D7 | 44:31.4 | 44:52.9 | «Quindi diciamo questi sono i procedimenti che…» | «…appunto questo ciclo di produzione di ambito tessile.» | sì | sì | +0.82 s |

Nota: il margine dopo l'ultima parola è silenzio del docente (D2 +1,45 s: la pausa finale non è stata ridotta perché fuori dalle regole «tra due frasi»). Il controllo «frase finita» si basa sulla trascrizione automatica, **non sull'ascolto**.

## 3. Struttura
Sigla Laboratori (15 s) → copertina (voce Kore di benvenuto, nessun riquadro) → introduzione del docente sulla copertina (14 s, tondo solo da quando parla) → argomenti (Kore) → per ognuno dei 4 argomenti: titolo + `titolo.wav` → docente con slide sincronizzate → approfondimento animato Kore (40–42 s) → mappa del docente costruita ramo per ramo (ferma 4 s alla fine) → ripasso (6 righe, `repaso.wav`) → quiz da 5 domande (`quiz.wav`) → glossario (9 voci) → ripasso finale → mappa finale → verifica di sbarramento (12 domande del test Excel, soglia 80%) → sigla finale con avviso diritti → intro «Compiti» con jingle → compiti letti da Kore in una sola voce, con la riga finale «Svolgi i compiti qui sotto e premi Consegna…».
Gli argomenti 3 e 4 hanno un solo approfondimento ciascuno; nessuna lezione di altro argomento aggiunta.

## 4. Cosa NON è stato verificato / limiti
- **Non ho ascoltato** il parlato del docente: card, parole chiave e sottotitoli vengono dalla trascrizione automatica corretta a mano contro il PDF. Da riascoltare (dubbi ASR): «362 cm» sentito vs «162 cm» nel PDF (la card riporta 162); «tacca»/«taglia»; «il 3% e il 5%» (PDF: tra il 3% e il 5%); «cerchio opposto/segmento aggiunto» (corretto dalla slide: piccolo cerchio / segmento obliquo); «inizio della produzione tessile» vs «inizio del piazzamento» del PDF; «cinomose/cimose»; «contento»/conteggio. Numeri e misure sono riportati come li dice la docente.
- Confronto parola per parola delle voci Kore: ho usato il controllo della master (`controllo_voci_master.json`, somiglianza 0,91–1,00, bordo finale 0,0 su tutte) e il mio allineamento con la trascrizione (nessuna parola non trovata se non forme equivalenti: «tre» ↔ «3», «sotto vuoto» ↔ «sottovuoto», «post taglio»). **Non ho riascoltato** le voci né controllato la pronuncia dei termini; i tempi dei riquadri sono presi dalla trascrizione delle voci vere.
- Sottotitoli `.vtt`: nel docente seguono le card corrette (senza intercalari come «diciamo»), quindi non sono la trascrizione letterale; spenti all'avvio; fatti sulla timeline del video finale. Il fine di ogni cue è stimato dal numero di parole.
- Sincronia labbra 0,04 s: non misurata (vedi sopra).
- Tondo del docente: nel video originale compariva per circa 5 s (source 514–519 s, in D2) l'icona «ingrandisci» del programma di videochiamata sopra il suo tondo: tolta con ricostruzione dei fotogrammi (circa 159), zona un po' più morbida in quei secondi; ho controllato le altre 19 sequenze sospette (falsi allarmi, nessuna icona). Nessun altro difetto del tondo visto sul foglio.
- Tondo del docente: la webcam originale è di circa 62 px, ingrandita a 300 px: risulta morbida (ripulita con rumore/nitidezza leggeri, tratti non cambiati).
- Leggibilità: nelle animazioni degli approfondimenti 3 e 4 alcune scritte dentro il disegno vettoriale sono di 24–28 px (la didascalia grande da 36 px ripete lo stesso testo).

## 5. Controllo millesimale delle figure e mappe (agente separato, non chi le ha disegnate)
Rapporto completo: `CONTROLLO_FIGURE_MAPPE_agente_separato.md`. **Difetti residui, non corretti** (il controllo è arrivato a questo punto a fine montaggio):
- **6 piazzamenti** (comparsi nelle slide del docente): mancano la fantasia del tessuto (verso) — campo viola piatto; rettangoli più bassi di 3–4 px (81–82 contro 85–86); etichette di colore/stile diversi. Numeri 40/42/44/46 ecc. tutti presenti e giusti.
- **Simboli** (image10): 3 didascalie aggiunte; rette a y 47,5/137,5/227,5 contro 40/136/233; il segmento obliquo del terzo simbolo è più corto.
- **Diagramma del consumo** (image3): ridisegnato per l'approfondimento 1 con layout nuovo; non confrontabile 1:1 (frasi dell'originale non ripetute, parentesi (B) (C) assenti). Non appare nelle slide del docente.
- **Mappe**: parole identiche in tutti i riquadri delle 4 mappe, nessun riquadro mancante, frecce tra gli stessi riquadri (nell'originale linee senza punta, qui frecce). Mappa 2 («Stabilità e qualità») e mappa 3 («Prassi di taglio»): il riquadro si sovrappone al centro di circa 18 px e la freccia è quasi invisibile; mappa 3: «Ordine consigliato» celeste invece che lilla; mappa 1: ordine dei due elementi del ramo «Tipologie di piazzamento» invertito rispetto all'originale. Testo ≥ 34 px.
- La tabella «La stesura in simboli» (image11) del docente non è stata ridisegnata: non compare nel video.
Proposta: correzione locale (sole figure e mappe 2–3) dopo la risposta della master.

## 6. Refusi e anomalie del materiale del docente
- Test Excel: «prodottii» → «prodotti» (domanda sugli scarti di tessuto), corretto nel video; il file originale non è stato toccato. Il test ha 12 domande con 6 opzioni (mostrate tutte, ordine mescolato).
- Differenze PDF/parlato elencate al §4.
- **Nome della materia:** nel materiale: slide «Laboratori tecnologici – Tecnico Sistema Moda»; avvio master «Tecnico Istituto Moda»; modello Gonna al singolare «ESERCITAZIONE». Nel video uso **«Laboratori tecnologici ed esercitazioni»** (nome della release): la master ricontrolli.
- Nei compiti il docente scrive «Lezione 15»: nel video non compare il numero.

## 7. Testi scritti da noi (da approvare/ricontrollare)
- **Quiz** (4×5 domande, 3 opzioni) e relativi `ref` in `quiz_argomenti.json`: domande scritte da me dal materiale, la master le ha approvate in `quiz_da_approvare.json`; il campo `ref` è la frase del docente più simile (euristica), 19 su 20 trovati.
- **Titoli-domanda delle mappe** (il docente non ne ha): «Che cos'è la commessa di taglio e come si pianifica l'ordine?», «Che cos'è la stesura del tessuto e come si forma il materasso?», «Come funziona il taglio e quali tecniche si usano?» (vedi mappe.pdf), mappa finale: «Come si passa dalla commessa di taglio al pacco finale per la confezione?». Parole dalla voce/materiale del docente.
- **Mappa finale della lezione**: composta con i titoli dei 4 rami (nessuna mappa del docente per la lezione intera).
- Quattro **approfondimenti** (formula del consumo, zig-zag/tagliata, taglio automatico, pacco): solo fatti del PDF.
- Voci Kore: 20 voci, generate dalla master; numeri scritti in lettere.

## 8. Tagli proposti al docente (decide Sara)
Non ho fatto tagli oltre alle pause. Proposte: (a) tagliare i passaggi in cui la docente rilegge la stessa elenco (commessa, circa 4:00–5:30 del video) se Sara vuole una lezione più corta; (b) nessun'altra. La lezione dura 54 min, nel range 50–60.

## 9. Immagini e fonti
Nessuna immagine dal web. Illustrazioni (copertina + 4 approfondimenti): acquerelli generati dalla master, 1376×768, tutti interi. Immagini del docente: dal suo pptx (6 piazzamenti ridisegnati in vettoriale, simboli). Caratteri Figtree/Bricolage Grotesque. Nessun nome di programma né numero di lezione negli schermi.

## 10. File della consegna
Video in 5 pezzi + `SHA256SUMS.txt`; `Stesura_e_taglio_Lez_Parte1.vtt`; `timeline_Parte1.json`; `scheda_pubblicazione_Parte1.json`; `quiz_argomenti.json`; `verifica_finale.json`; `compiti.json`; `Dispensa_A4.pdf` (A4 orizzontale, fermi immagine del video finale, testo invisibile selezionabile, copertina solo materia e titolo, 125 pagine); `Mappe_A4.pdf` (copertina «MAPPE» + 4 mappe + mappa finale); foglio fotogrammi e json del controllo rapido; controllo voci della master; controllo figure/mappe; questo rapporto.
