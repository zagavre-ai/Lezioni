# Rapporto di revisione · Psicologia · «Il pensiero e l'intelligenza» · Parte 1 (unica)
Video: Psicologia_Lez5_Parte1_1080p.mp4 · 46,82 min · 1920×1080 · 30 fps · 330 MB · AAC 192k 48 kHz · x264 veryfast CRF 19 (pezzi con gli stessi parametri, uniti senza ricodifica; il video del prof è codificato una volta sola).

## Misure
- controllo_rapido.py: **ESITO OK** (foglio e json consegnati). −16,5 LUFS, picco −1,3 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna schermata ferma oltre 3 minuti.
- Scatto del quiz (controllo_jingle, jingle a +0,5 s dall'inizio): Q1 +0,013, Q2 −0,007, Q3 +0,004, Q4 −0,007 s (limite 0,05).
- Timbro del prof (rapporto energia >4 kHz / >100 Hz): originale −17,0 dB, elaborato −17,4 dB (limite −9…−20): OK. Filtro bassi 75 Hz + riduzione leggera del rumore, nessun taglio degli acuti.
- Sincronia labbra/voce: video e audio del prof tagliati insieme dallo stesso intervallo, scarto 0,0 s (non misurato con strumento a parte).
- Pause del prof: nessuna oltre 2,2 s nell'originale, quindi nessuna accorciata.
- Voci Kore: 18 voci, normalizzate a −16 LUFS, dissolvenze 30 ms, ritagliato il silenzio ai bordi, trascritte da me con Parakeet e confrontate con il testo. Controllo della master (controllo_voci.json) coerente. Da segnalare: ARGOMENTI e COMPITI sono le due con trascrizione più lontana dal testo (ARGOMENTI: la mia trascrizione omette «Quarto» e scrive «Thurston»; COMPITI: la trascrizione ripete una frase intorno a «insight» e scrive «1992»). Credo sia errore del riconoscimento, non della voce, ma **non ho potuto ascoltare** le voci: la master le riascolti, in particolare «Quarto» in ARGOMENTI e COMPITI e la pronuncia di Thurstone, Goleman, Wechsler, Guilford, Wertheimer, Gestalt, insight, problem solving, life skills.
- Le voci durano un po' più del previsto: approfondimenti 52–66 s (A2 66 s, A4 65 s: oltre il limite di 60 s).

## Tabella dei pezzi del prof (tagli nelle pause, dopo la fine del parlato)
| Pezzo | Inizio nel video | Fine nel video | Fine nel sorgente | Ultime parole del pezzo | Frase finita |
|---|---|---|---|---|---|
| INTRO | 0:27.2 | 1:23.9 | 0:56.7 | …punto di vista, perché no. | sì (taglio nella pausa, dopo la fine del parlato) |
| PROF1 | 1:50.5 | 8:12.1 | 7:18.3 | …produce conclusioni che mantengono un carattere di probabilità. | sì (taglio nella pausa, dopo la fine del parlato) |
| PROF2 | 10:23.3 | 16:26.7 | 13:22.0 | …guerra a tutti quanti, eccetera. Attenzione anche a. | sì (taglio nella pausa, dopo la fine del parlato) |
| PROF3 | 18:39.6 | 27:08.5 | 21:50.8 | …in realtà anche alla conclusione della nostra lezione. | sì (taglio nella pausa, dopo la fine del parlato) |
| PROF4 | 29:17.5 | 39:49.6 | 32:22.9 | …umano, il funzionamento umano e quindi la psicologia. | sì (taglio nella pausa, dopo la fine del parlato) |
Ogni pezzo comincia nella pausa prima della frase (0,45 s) e finisce 0,5 s dopo l'ultima parola; dissolvenze nel silenzio.

## Cosa contiene
Sigla Psicologia (master) · copertina con voce di benvenuto · introduzione del prof sulla copertina (56 s) · slide argomenti · 4 argomenti, ciascuno con titolo+jingle, prof con slide a card, approfondimento animato (diagrammi dal materiale del prof), mappa BES ramo per ramo, ripasso (jingle repaso), quiz da 5 domande · glossario · riepilogo · mappa finale · verifica di sbarramento (test Excel del prof, 10 domande, 80%) · sigla finale con diritti · intro «Compiti» · compiti letti dalla voce Kore (voce unica, tempi dalla master). Lezione unica Parte 1: dura 46,8 min, sotto i 50 minuti come consentito (nessun allungamento, solo materiale della lezione).

## Scelte e anomalie da ricontrollare (la master)
- **Mappe:** il prof ne ha fatte 8. Uso: p.4 (argomento 1), p.5 (arg. 2), p.2 «I test per misurare l'intelligenza» (arg. 3, titolo scritto da noi come domanda: «Come si misura l'intelligenza?»), p.3 «Le teorie sull'intelligenza» (arg. 4, titolo scritto da noi: «Quali sono le teorie sull'intelligenza?»), p.1 come mappa finale (titolo scritto da noi: «Quali sono le caratteristiche del pensiero umano?»). Le p.6, 7, 8 (dettaglio di Thurstone, Gardner/Sternberg, Goleman) non sono usate perché ripetono la p.3. Ridisegnate in vettoriale, testo 36 px, colori BES (usati solo pesca, paglierino, menta, con legenda); le mappe sono senza marchio. Nel video la mappa p.3 ha 5 colonne e non è stata ottimizzata oltre.
- **Refusi corretti nelle nostre slide:** «Età Mental» → età mentale; «pratico-contextuale» → pratico-contestuale; formula del Q.I. scritta in codice LaTeX → «Q.I. = (età mentale ÷ età cronologica) × 100»; virgolette di «cane», «albero»; «STEM» e «OMS» rispiegate sullo schermo (BES). Il prof dice nel video «Thurman», «Thurston», «Weshler/Vächer», «Goldeman», «Störberg», «Hennis»: nei sottotitoli sono scritti Terman, Thurstone, Wechsler, Goleman, Sternberg, Ennis (correzione automatica di termini noti, sottotitoli **non riletti riga per riga**).
- **Dal materiale del prof (da portare a Sara):** il prof dice «Gardner ne individuò inizialmente nove» e la slide «9»: coerente; Thurstone «sette»: coerente. Nel parlato ci sono incertezze (es. «scala Wechsler 1939… versione 4») non riportate. La card «Alfabetizzazione emotiva» della slide Goleman non è nominata dal prof e resta spenta; la card «Intelligenza sociale» è accesa a 28:44 circa nel sorgente 1724 s, momento stimato.
- Compiti: nel testo letto «OMS» è spiegata («cioè l'Organizzazione Mondiale della Sanità») e 1992 è in lettere; sullo schermo il testo resta identico al docente.
- Quiz: 20 domande scritte da me dal materiale del prof (4×5), **da approvare dalla master**.
- Card: bordo giallo agganciato ai tempi dei segmenti della trascrizione (precisione circa ±1 s, non misurata su 10 punti con strumento a parte). Nella slide del pensiero critico le tre card «Chi pensa criticamente» hanno la stessa etichetta.
- Il riquadro del prof è ricavato dalla webcam del video sorgente, che è 246×138 px: ingrandita 2,2× per il 4:3, quindi più morbida del dovuto; non migliorabile.
- Sfondo delle schede blu: animato con movimento lento (non con particelle).
- Dissolvenza: a nero di 0,35 s a ogni cambio; trans.wav all'inizio (o in coda se segue il prof).

## Cosa NON ho verificato
- Ascolto diretto delle voci Kore e della pronuncia dei nomi stranieri.
- Sincronia labbra/voce con misura separata; bordo giallo su 10 punti con la trascrizione; ampiezza dei bordi delle voci (<0,03): non misurata da me (solo fade di 30 ms e ritaglio del silenzio).
- Il controllo dell'agente separato è stato fatto solo sul foglio dei fotogrammi e sui json (non ha visto copertina animata, glossario, sigle, compiti, quiz 1/3/4, dispensa): ha trovato refusi nel .vtt («Thurstonee», «Termane»), già corretti, e due migliorie (approfondimenti con poco testo e molto bianco; timeline senza gli approfondimenti).
- Dispensa A4 (slide senza riquadro, copertina solo con materia e titolo, testo invisibile) e PDF mappe: generati, non riaperti a mano. Nella dispensa le schermate con contesto ripetono una card.
- Immagini: nessuna foto di persone reali, nessuna immagine da archivi: solo grafica vettoriale.
- Le voci non sono state riconfrontate parola per parola con strumento a parte oltre alla trascrizione Parakeet.
