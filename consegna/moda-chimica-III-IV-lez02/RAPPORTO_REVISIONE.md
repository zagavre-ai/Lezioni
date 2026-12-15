# RICONSEGNA v3 (= v2, già corretta il 12/12, rimessa anche nella cartella originale) — correzioni richieste dalla master (12/12 15:15)

Corretti **solo** i pezzi indicati; tutto il resto del video è invariato (stessi pezzi, stessa traccia). Ricodificato, controllo rapido ripetuto: **ESITO OK** (58,99 min, 1920x1080 30/1, 215 MB, −16,0 LUFS, picco −2,3 dBTP, pause mute oltre 2,5 s: 0, nessun nome del docente nel piè di pagina, nessuna schermata ferma oltre 3 min). Foglio dei fotogrammi guardato.

| Punto della master | Cosa è stato fatto | Esito |
|---|---|---|
| 1. Titolo-domanda tagliato (mappe 17:33, 33:35, 43:31, 52:44, finale) | Titolo interamente dentro lo schermo: 44 px su una riga nelle due metà, 36 px nella mappa intera; non tocca più la legenda. | Verificato sui fotogrammi di ogni mappa |
| 2. Mappa Reattività (43:31) | Rifatta con la struttura della mappa della prof: concetto centrale, in basso Reazione agli acidi / Reazione alle basi / Ossidanti, in alto Stoccaggio (sinistra) e Manutenzione (destra) con le frecce ad angolo verso il centro. Titolo e riquadro di ogni ramo compaiono insieme: niente più riquadri vuoti né linee sospese. | Verificato (metà A, metà B, mappa intera) |
| 3. Scritte piccole | Mappe 1–4 costruite in **due metà** con testo a 40–44 px (poi la mappa intera con testo a 34 px, ferma 4 s). Mappa 4: la colonna Classificazioni commerciali su tre colonne di testo. Mappa finale: titolo e testi ≥ 34 px. | Verificato |
| 4. Etichetta nei compiti | Tolte «Primo/Secondo/Terzo/Quarto compito»: sullo schermo solo il testo della prof, uno alla volta con bordo giallo; riga finale invariata. | Verificato |

Rigenerati sul video finale: `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json`, dispensa (76 pagine, pagine delle mappe e dei compiti aggiornate), PDF delle mappe, foglio dei fotogrammi e json del controllo rapido.

Non verificato: ascolto della pronuncia dei nomi stranieri nelle voci; sincronismo labbra rimasto come nella v1 (scarto costante 0,028 s, sotto 0,04). Il resto del rapporto v1 qui sotto vale ancora, salvo i punti sopra.

---

# RAPPORTO DI REVISIONE · Chimica applicata e nobilitazione dei materiali per i prodotti della moda · «Lana» · Parte 1 (unica)

Prof.ssa Caputi · Tecnico Sistema Moda III-IV · modello «Gonna» con la grafica del giorno · montaggio di 11/12 (ripreso da zero: sui rami non c'era nulla del 22/11).

## 1. Esito
- **Controllo rapido (`controllo_rapido.py`): ESITO OK.** Durata 58.99 min (una sola Parte, sotto i 65), 1920x1080 30/1, 213 MB, -16.0 LUFS, picco -2.3 dBTP, pause mute oltre 2,5 s: 0. Errori: nessuno.
- Voci Kore: tutte le 7 voci nuove inserite.

## 2. Docente: pezzi e tagli (tabella dei bordi)
Tagli solo nelle pause, sull'energia del segnale (energia massima ai punti di taglio ≤ 0,023); tolti i riempitivi («Um», «Uh»); pause oltre 1,2 s portate a circa 0,6 s tra due frasi, oltre 2,5 s a circa 1 s. Minuto = minuto nel video finale. Tabella ricavata dalla trascrizione automatica per segmenti: il segmento di confine tra due pezzi può comparire in entrambi.

| Pezzo | Inizio | Prime parole | Fine | Ultime 8 parole | Frase finita |
|---|---|---|---|---|---|
| D0 | 0:37.9 | Da questa lezione inizieremo a parlare … | 1:24.7 | … sarà direzionato verso quella che è la lana. | sì |
| D1a | 1:28.7 | La lana è una tra le … | 7:14.2 | … contenere aria e questa aria contribuisce all'isolamento termico. | sì |
| D1b | 7:53.2 | Nella composizione chimica invece noi possiamo … | 17:12.5 | … fibra che risulta essere libera nella struttura spaziale. | sì |
| D2a | 19:11.1 | Passiamo alle impurezze. In realtà quando … | 28:22.5 | … nel momento in cui lo indossiamo come capo. | sì |
| D2b | 28:59.0 | Le interazioni superficiali e strutturali invece … | 33:14.2 | … perché? Perché vanno a formarsi gli ioni ammonici. | sì |
| D3 | 35:07.2 | Rispetto appunto alla fibra della lana, … | 42:43.3 | … da tenere in mente quando parliamo di lana. | sì |
| D4a | 44:58.4 | Arriviamo infine alle classificazioni commerciali. Ovviamente … | 48:06.4 | … invece si riava dagli animali che vengono abbattuti. | sì |
| D4b | 48:41.1 | L'identificazione della fibra ovviamente richiede un'ultima … | 52:24.3 | … processo di pulizia, di conservazione e così via. | sì |

## 3. Audio
- Catena: filtro dei bassi 80 Hz, riduzione leggera del rumore, −16 LUFS, picco ≤ −1 dBTP. Volume finale -16.0 LUFS (come lo misura `controllo_rapido`).
- Timbro (acuti sopra 4 kHz / banda 100 Hz–4 kHz, 60 s per pezzo, originale → finale): D1a: -10.17 → -10.56 dB, D2a: -4.15 → -6.53 dB, D3: -5.77 → -7.8 dB, D4b: -8.85 → -10.28 dB. Il rapporto cambia al massimo di 2.4 dB (la riduzione del rumore toglie un po' di fruscio acuto). **Nota: con questa definizione l'originale stesso sta tra −4 e −10 dB, quindi non è confrontabile con la finestra −9…−20 del CLAUDE.md; ho confrontato finale e originale.** Una misura a spettro medio di tutta la traccia, fatta prima, aveva dato −17,1 (originale) e −17,5 dB (finale).
- Sincronia labbra/voce: sorgente video e audio tagliati con gli stessi istanti (a passo di fotogramma). La catena di pulizia ritarda l'audio di 0,028 s (misurato per correlazione di inviluppo in 4 punti, sempre uguale): **dentro il limite di 0,04 s**, non compensato.

## 4. Refusi corretti (solo nelle nostre card, parole chiave e mappe)
polipeppetidica → polipeptidica · ottenute → ottenuta · autaccensione → autoaccensione · «α- amminoacidi» → «α-amminoacidi» · sulfonati → solfonati · sgrassaggio → sgrassatura · «80/50/40 C» → «°C» · Na2CO3 → Na₂CO₃. La master li ricontrolla.

## 5. Anomalie nel materiale della prof (lasciate come le dice lei; da portare a Sara)
- A circa 40:25 dice «analisi quantitativa» ma parla della qualitativa.
- Dice pH «4,85» mentre il PDF scrive «4,8-5».
- Nel PDF restano «triterpenidi», «suinthin», «genucchi» (non corretti: non sono certo; da verificare).
- Frasi del PDF che la prof non dice (non diventano card): ci sono anche acido nitrico/cloridrico, soda Solvay, ammoniaca, cloro/ipoclorito.
- Il titolo della sua mappa 1 e delle altre è un'affermazione, non una domanda: le domande-titolo sono scritte da noi con le sue parole («Qual è la struttura e la composizione della lana?», ecc.).
- Mappa 1: «Proteine non solforate» come sul suo disegno (da verificare); «S-S» spiegato in nota («ponte a disolfuro»).
- Le vecchie voci Kore M2, S2, RF1, GL1 dicono «pH» senza spiegarlo: a schermo l'ho spiegato (pH = misura dell'acidità).

## 5 bis. Scelte fedeli alla prof
Quiz e verifica dal materiale della prof (approvati dalla master); compiti con le sue parole esatte; dove il PDF e la voce della prof non coincidono ho tenuto le parole del PDF nelle card solo se dette da lei, altrimenti la card non c'è; numeri come li dice lei, senza calcoli.

## 6. Proposte di taglio (NON applicate: decide Sara)
Non ne ho: il materiale è di 44 minuti e il video finale dura 58.99 min con le aggiunte, quindi si resta in una sola Parte.

## 7. Immagini e fonti
- Figure dalla dispensa della prof: elica α e foglietto β, estratte dal suo PDF, ingrandite 2× (Lanczos + nitidezza) e raddrizzate (erano capovolte nel PDF). Sono piccole: **immagine di bassa risoluzione**, da migliorare.
- Acquerelli (5) richiesti alla master in `immagini.json`: inseriti.
- Nessuna immagine presa dal web.
- Il tondo della prof viene dal video originale (852×480, tondo di circa 62 px): ingrandito 4,5× e ripulito; resta morbido.

## 8. Struttura
Sigla 15 s · copertina con benvenuto (voce Kore) · introduzione della prof sopra la copertina (47 s) · 4 argomenti (titolo con jingle, prof con card, approfondimento animato, mappa del docente ramo per ramo con la sua voce e 4 s di mappa intera, pillola con jingle, quiz da 5 domande) · glossario · ripasso finale · mappa finale · verifica di sbarramento (9 domande, soglia 80%) · sigla finale con avviso dei diritti · «Compiti» (intro 3,5 s + voce Kore con i compiti uno alla volta).
Transizioni: `trans.wav` a ogni cambio di pezzo, dissolvenze di 0,3 s.
Pagine: 76 (dispensa A4 orizzontale, stessa grafica delle slide, strato di testo invisibile) + PDF delle mappe (copertina «MAPPE», 4 mappe + mappa finale).

## 9. NON verificato / limiti
- Il controllo dell'agente separato è fatto sul foglio dei fotogrammi e sul json, non ho riguardato il video. Sul foglio: in alcune slide (es. 11:03) la voce «Parole chiave» compare senza voci sotto (da migliorare).
- Le pause mute sono state portate sotto 2,5 s accorciando le schede titolo (4 s) e quiz (5 s) e anticipando `trans.wav` sulle mappe.
- Voci nuove (INTRO1_R2, A2, A3, A5, A6, V_VERIFICA, COMPITI): trascritte e confrontate col testo parola per parola; le uniche differenze sono numeri scritti in cifre dalla trascrizione e grafie di Mohair/Cashmere/Kashmir (la trascrizione automatica le rende «moer», «cashmir»): **la pronuncia dei nomi stranieri non l'ho riascoltata, la master deve controllarla**. Ampiezza nei bordi 0,000. Quiz: primo suono dello scatto a +0,502 s dall'inizio della scheda (scarto 0,002 s, un fotogramma è 0,033 s).
- Le voci Kore vecchie (INTRO1, S1–S4, M1–M4, MF, GL1, RF1) sono quelle della master del 22/11: bordi misurati (alcune sopra 0,03 prima della dissolvenza, ora con dissolvenza di 20/40 ms); non le ho riascoltate una a una.
- Card: scritte di 40 px sulle slide della prof; pillole e glossario a 34–36 px; mappe a 34 px.
- Nelle slide della prof alcune «Parole chiave» con sigle (es. «pH 7 - 8») non hanno la spiegazione scritta accanto: da migliorare.
- Il glossario e il ripasso hanno più schermate per pagina di dispensa (3 righe ciascuna): la dispensa riporta una pagina per gruppo.
- Le pagine degli approfondimenti nella dispensa mostrano l'ultima schermata (tutte le righe).
- Misura del tempo: lavoro iniziato alle 21:52; consegna oltre le 2 ore e mezza per l'attesa delle voci.

## 10. Controllo dell'agente separato (sul foglio e sui file)
OK: formato, volume, pause, JSON, 76 pagine A4 orizzontali, niente nome del docente, vtt, sha256 dei pezzi. Difetti segnalati e corretti: bande bianche sopra e sotto le schede blu nella dispensa e nel PDF delle mappe (ora lo sfondo della pagina ha il colore della scheda); sigla finale e compiti non visibili sul foglio: verificati a mano su due fotogrammi (sigla finale del kit con avviso dei diritti; compiti uno alla volta con bordo giallo). Residuo non bloccante: «Parole chiave» vuote in alcune slide.
