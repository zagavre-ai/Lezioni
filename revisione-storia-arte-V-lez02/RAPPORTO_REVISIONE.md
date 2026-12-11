# RAPPORTO DI REVISIONE · Storia dell'arte V · «Il Romanticismo» (Prof. Giorgio Mazzotti) · consegna v3 (correzioni della master)
Ramo `revisione-storia-arte-V-lez02`. Etichette: **M** = misurato, **S** = visto sul foglio dei fotogrammi, **NV** = non verificato.
File video: `Storia_arte_V_Lez2_Parte1_1080p_v3.mp4` e `…Parte2…`, a pezzi da 90 MB (`.partNN`), sha256 in `SHA256_video_v3.txt`; si ricompongono con `cat file.mp4.part* > file.mp4`.

## 0. Stato
- **Correzioni v3 (richieste dalla master l'11/12), tutte fatte:** (1) schede di approfondimento e di spiegone tagliate a sinistra: causa un ingrandimento lento (zoom) applicato a tutta la pagina; tolto, ora la pagina è intera con margine sinistro 80 px (S, fotogrammi guardati: titolo, occhiello e didascalia interi). (2) Mappa ridisegnata: margini destro e sinistro 80 px, titolo-domanda intero, legenda BES in alto a destra dentro lo schermo, scritte 34–54 px (prima 34–54 ma fino al bordo, 30–40 px di margine), costruita ramo per ramo con le stesse voci; restano 50 px di margine in basso e il piè di pagina tolto dalla mappa per fare spazio (la mappa ha troppo testo per 80 px anche in basso: segnalato). Rifatto anche il PDF delle mappe. (3) «Pagina 0»: tolto il numero dalle schede senza pagina (approfondimenti, spiegone). Rifatti AP1–AP5, SPIEGONE, MAPPA; il resto del video non è cambiato (stessa timeline, stesse durate); ricodificate le due Parti, controllo rapido **ESITO OK** su entrambe, scatto quiz OK.
- **Voci Kore: tutte reali** (72 + COMPITI della master). Nessuna voce provvisoria nel video finale (M).
- **Compiti:** i 4 compiti del docente sono dentro la Parte 2 (intro «Compiti» di 3,5 s con jingle, poi scheda con un compito alla volta e bordo giallo, letti dalla voce COMPITI, riga finale «Svolgi i compiti qui sotto e premi Consegna…»). Tempi di ogni compito presi dalla trascrizione della voce (M). `compiti.json` nel formato richiesto.
- **Difetto trovato e corretto prima di consegnare:** i pezzi D0–D4 erano stati tagliati con un metodo che partiva dal fotogramma chiave precedente (voce e immagine in anticipo di 0,7–2,5 s, e «tutt'altro» tagliato a fine D1). Rifatti con taglio esatto: scarto misurato per correlazione del parlato con l'originale **−0,03 s** su D0–D4, **−0,03 s** su D5 (limite 0,04; M). Il montaggio (Parte 1) è stato ricodificato e il controllo rapido ripetuto sul file finale.
- **Secondo difetto trovato dal controllo separato e corretto:** la slide «Gli argomenti di oggi» (Parte 1, introduzione), l'apertura dello spiegone (Parte 2) e le pagine di testo della dispensa mostravano **una sola card in alto sopra il logo** invece dell'elenco (errore di stile nella grafica). Rifatti D0, SPIEGONE e dispensa: ora l'elenco dei 5 argomenti (4 nello spiegone) è intero (S, guardato sui fotogrammi). Dopo la correzione: Parte 1 e Parte 2 ricodificate, controllo rapido **ESITO OK** su entrambe (valori della tabella §2).

## 1. Divisione in Parti (§3.6)
Il solo prof dura circa 60 min, totale con tutto il materiale circa 78 min → oltre 65 min, divisione a fine argomento 4.
- **Parte 1** = sigla, copertina, introduzione del prof (2:55), argomenti 1–4: **61,21 min** (M).
- **Parte 2** = sigla, spiegone (ripasso animato argomenti 1–4, 2:01), argomento 5, glossario, ripasso finale, mappa finale, verifica, sigla finale, intro «Compiti» e compiti: **16,59 min**. Più corta di 50 min perché il materiale è quello: non allungata (§3.6). **Da confermare dalla master** (alternativa: una Parte sola da circa 78 min).

## 2. Misure sul video finale (controllo_rapido.py: ESITO OK su entrambe, M)
| | Parte 1 | Parte 2 |
|---|---|---|
| Formato | 1920×1080, 30 fps | 1920×1080, 30 fps |
| Durata | 61,21 min (3672,57 s) | 16,59 min (995,57 s) |
| Fotogrammi | 110 177 = durata × 30 | 29 867 = durata × 30 |
| Peso | 359 MB | 146 MB |
| Volume | −16,4 LUFS | −16,3 LUFS |
| Picco | −1,5 dBTP | −1,6 dBTP |
| Pause mute > 2,5 s | nessuna | nessuna |
| Schede con fasce / nome docente nel piè di pagina | nessuna / nessuno | nessuna / nessuno |
| Schermate ferme > 3 min | nessuna | nessuna |
- **Codifica:** x264 veryfast, **CRF 25 sui pezzi del prof, CRF 23 sulle schede** (non CRF 19: a CRF 19 il file sfondava i 400 MB), AAC 192k 48 kHz. Webcam: rumore ridotto con hqdn3d, nitidezza leggera, niente sfocature dello sfondo.
- **Scatto del jingle Quiz (controllo_jingle):** Q1–Q5 a **+0,002 s** dal punto atteso (M).
- **Timbro della voce del prof** (energia sopra 4 kHz rispetto a quella sopra 100 Hz, finestra 60 s, originale → finale, M): D0 −19,6 → −19,6; D1 −18,5 → −18,8; D2 −21,2 → −21,5; D3 −18,4 → −18,4; D4 −18,9 → −19,2; D5 −22,5 → −22,8 dB. D2 e D5 sono sotto −20 dB **già nell'originale**; la pulizia (taglio dei bassi a 70 Hz, riduzione leggera del rumore) cambia al massimo 0,3 dB; il limite di rovina è −25 dB.
- **Pause del prof:** accorciate solo quelle oltre 2,5 s (a circa 1 s, in pieno silenzio).
- **Sincronia labbra-voce:** pezzi presi con taglio esatto; scarto −0,03 s in tutti i pezzi D (M, correlazione sul parlato, vedi §0). **Fermi immagine del prof (freezedetect): NV**: la webcam si muove sempre (S).
- **Bordi delle voci Kore** (ampiezza negli ultimi 50 ms dei file consegnati dalla master, M): **5 voci sopra 0,03**: GL4 0,061; R1b 0,033; R1f 0,033; R5a 0,068; R5b 0,045. Nel montaggio ogni voce ha una dissolvenza di 30 ms (nessun click), ma **da far valutare alla master** se rigenerare R5a e GL4. Le altre 68 sono sotto 0,03.

## 3. Pezzi del prof: inizio e fine (M, trascrizione automatica del video finale)
| Pezzo | Parte | Inizio | Prime parole | Fine | Ultime parole | Frase finita? |
|---|---|---|---|---|---|---|
| D0 | 1 | 0:45.5 | «Buongiorno e…» | 3:40.6 | «…in scultura e in architettura.» | sì |
| D1 | 1 | 3:48.4 | «I riferimenti al…» | 18:19.5 | «…esaltava tutt'altro.» | sì |
| D2 | 1 | 20:13.9 | «Andiamo in Spag…» | 30:42.8 | «…dimensione onirica visionaria.» | sì |
| D3 | 1 | 32:30.0 | «Ma soprattutto…» | 43:12.5 | «…romanticismo inglese.» | sì |
| D4 | 1 | 44:53.5 | «Géricault, in…» | 59:28.3 | «…indipendenza. 1859» | sì (chiude con la data, come nell'originale) |
| D5 | 2 | 2:24.1 | «Siamo in una confraternita…» | 8:54.5 | «…nelle lezioni successive.» | sì |
L'introduzione sopra la copertina (D0) dura **175,1 s (< 3 min)**. Tagli nelle pause, 0,15 s prima della frase che segue. La trascrizione automatica sbaglia alcuni nomi (es. «Giricot»): sullo schermo e nei sottotitoli i nomi sono corretti.

## 4. Slide, card e tempi di accensione
- Card a 40 px, massimo 3 per pagina, ogni card una frase intera del prof; la frase in corso ha bordo e pallino gialli, le altre attenuate. Pagine numerate in ordine di apparizione (dispensa identica).
- Tempi di accensione scelti leggendo la trascrizione: **non ricontrollati con 10 punti sul video finale (NV)**.
- Nessuna schermata uguale oltre 3 min (controllo rapido, M): le pagine d'arte cambiano vista ogni 40 s. Colonna destra: riquadro 4:3 a x=1428 y=148, fascia gialla con nome e materia, parole chiave (max 5).

## 5. Refusi e interventi sul testo del prof (§2.7)
- «Ilpaesaggismo inglese» → «Il paesaggismo inglese». Mappa: «Gericault» → «Géricault», «Rugen» → «Rügen», «medusa» → «Medusa», «all'illuminismo» → «all'Illuminismo», «Il Bacio» → «Il bacio», «La libertà…» → «La Libertà che guida il popolo».
- **Sigle rispiegate:** XVIII e XIX (diciottesimo, diciannovesimo), Carlo IV (quarto), J.M. (Joseph Mallord) William Turner, A. (Augustus) Welby Pugin. **«Joseph Mallord» e «Augustus» non sono nel materiale del prof**: aggiunte mie per spiegare le sigle; la master le conferma o le toglie.
- **Incongruenze del prof riportate come le scrive:** la mappa dice «Le scogliere di Rügen, 1819», la slide 5 «Le falesie di gesso di Rügen, 1819» (stessa opera); la mappa dice «inizio del 1800»; «Il naufragio del negriero» (Turner, mappa) non compare nelle slide; la slide 21 dice «Tramonto sul lago, 1840».
- **Mappa:** il titolo del prof non era una domanda, l'ho scritto io: **«Che cos'è il Romanticismo?»** (dalla casella «cos'è»). Il marchio di terzi «MAPPE per la SCUOLA» è tolto (mappa ridisegnata).

## 6. Mappa
Mappa unica del prof ridisegnata in vettoriale, colori BES con legenda in alto a destra, testo 34–50 px, costruita ramo per ramo con la voce (riquadro in giallo mentre la voce parla), alla fine intera ferma 4 s (S). Per gli argomenti non c'è una mappa propria: si chiudono con la pillola (§3.3).

## 7. Immagini
Tutte le opere vengono dal **PDF delle slide del prof** (`pdfimages -all`): risoluzione d'origine 163–917 px sul lato lungo (ritratto di Géricault 194×240). Ingrandite con EDSR ×2/×4: più pulite ma **non sono vere alte risoluzioni**. Wikimedia bloccata dalla rete. **Ancora da procurare dalla master:** Füssli, *L'incubo* (1781, Detroit Institute of Arts) e Turner, *Il naufragio del negriero* (1840, MFA Boston; nella mappa c'è solo una miniatura 153×96 px ingrandita ×2: bassa qualità). Nessuna foto di persone reali. **Webcam del prof:** origine circa 246×137 px (ritaglio 4:3 di 180×135 px, ingrandito ×2,29 con nitidezza leggera).

## 8. Voci Kore
72 voci + COMPITI. Nessun nome del docente nelle voci o nelle schede animate (solo fascia gialla); piè di pagina «STORIA DELL'ARTE V · Pagina N». Ogni voce è stata trascritta e confrontata con il suo testo (M): **46 su 72 combaciano oltre il 90%**; le altre 26 differiscono per errori di riconoscimento letti a vista (cifre al posto delle lettere, «Delacroix» sentito «De la croix», «Arts and Crafts» con `<unk>`, «I pittori.» sentito «Sorry» nella voce M6 da 1,6 s), **non per parole cambiate dalla voce**: l'ascolto vero dei nomi stranieri e di queste 26 voci è **NV** (da fare alla master). COMPITI: riconosciute tutte le 444 parole, tempi di ogni compito presi da lì (M).

## 9. Struttura (S, sul foglio)
Sigla (kit `Sigla_Storia_arte_15s`) → copertina animata con voce (senza riquadro del prof) → introduzione del prof → per ogni argomento: titolo con jingle, prof con slide, approfondimento (48–61 s), pillola con jingle `repaso`, quiz da 5 domande → (Parte 2) spiegone, argomento 5 → glossario (8 voci), ripasso finale, mappa finale, verifica di sbarramento (10 domande dell'Excel del prof, soglia 80%, `verifica_finale.json`), sigla finale con avviso diritti, intro «Compiti» e compiti. Transizioni con `trans.wav` e dissolvenza a ogni cambio di pezzo. Quiz scritti da me dal materiale del prof (`quiz_argomenti.json`): **da approvare dalla master**.

## 10. Difetti minori noti (non bloccanti, §12)
- Sulla scheda «Ripasso finale» la riga piccola «STORIA DELL'ARTE V · IL ROMANTICISMO» finisce sotto le card (S).
- Sulla scheda dei compiti la riga in alto si sovrappone al logo (S).
- Ritratti degli alienati (Géricault, min 49:43 Parte 1) piccoli e con residui di testo del PDF; ritratto di Hayez slavato: sono le immagini del prof, ingrandite al massimo (§7).
- L'apertura dello spiegone è un elenco su fondo bianco (non blu).
- La sigla finale è quella del kit (fondo nero, «Grazie per l'attenzione» con avviso dei diritti in basso e suono), seguita dall'intro «Compiti» con jingle: visti sui fotogrammi a 898 s e 901 s della Parte 2 (S).
- Alcune parole dei sottotitoli restano sbagliate (la trascrizione automatica sbaglia sul parlato colloquiale); corretti con un dizionario i nomi Géricault, Turner, Tischbein, Stourhead, Téméraire, Leopardi, Arts and Crafts, William. **Controllo a campione completo: NV.**

## 11. Dispense (M)
`Storia_arte_V_Lez2_dispensa.pdf` (A4 orizzontale, copertina solo materia e titolo, slide del video senza riquadro del prof, strato di testo invisibile, piè di pagina «Storia dell'arte V · Pagina N») e `Storia_arte_V_Lez2_mappe.pdf` (copertina con «MAPPE»). Le schede blu non sono nella dispensa; la numerazione coincide con quella del video.

## 12. Controllo indipendente (§11)
Fatto da un agente separato (non ha montato la lezione) su fogli dei fotogrammi, json e PDF, senza riscaricare il video. Ha trovato: la card unica al posto dell'elenco (corretto, §0); sigla finale e compiti assenti dal foglio (verificati a mano sui fotogrammi, §10); «Fotogrammi = durata × 30» non presente nel json (misurato con ffprobe: 110 177 e 29 867, M). Tutti gli altri punti coerenti: timeline = scheda, quiz da 5 domande (Q1–Q5), 4 compiti identici sul foglio e in `compiti.json`, nessun numero di lezione nei file per lo studente, nome del docente solo nella fascia gialla. Pagina Hayez (54:50–57:23): le viste cambiano ogni 40 s, il controllo rapido non segnala schermate ferme.
