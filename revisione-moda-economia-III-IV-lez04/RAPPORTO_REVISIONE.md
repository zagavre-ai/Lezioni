# Rapporto di revisione · Economia e marketing delle aziende della moda · «Strategia»
Tag `moda-economia-III-IV-lez04` · docente Prof.ssa Piera Caputi · 17/12

## Consegna
| | Parte 1 | Parte 2 |
|---|---|---|
| Contenuto | sigla, copertina, argomenti 1–6 | sigla, spiegone, argomenti 7–9, glossario, ripasso finale con le 9 mappe, verifica di sbarramento, sigla finale con avviso diritti, intro «Compiti», compiti |
| Durata | 53,7 min | 39,0 min |
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz | idem |
| Peso (v2) | 238 MB | 201 MB |
| Volume | −15,4 LUFS, picco −1,2 dBTP | −16,1 LUFS, picco −1,4 dBTP |
| Controllo rapido | **ESITO OK** | **ESITO OK** |

La lezione intera dura circa 93 minuti: divisa alla fine di un argomento (oltre i 65 min). La Parte 2 è più corta di 50 min: la lezione è tutta del materiale della docente, non si allunga. **La divisione in Parti l'ho proposta io alla master e non ha avuto risposta scritta**: se serve un'altra divisione, si rifà solo l'assemblaggio.

## Misurato
- Pause mute oltre 2,5 s: nessuna (controllo rapido sui due video, schede dei quiz e mappe comprese).
- Jingle `quiz.wav`: scarto di tutti e 9 gli scatti entro 0,05 s dal punto +0,5 s della scheda (`controllo_jingle.py`, con il percorso del jingle corretto nella mia copia perché lo strumento del kit punta a una cartella che qui non c'è).
- Timbro della voce della docente (acuti >4 kHz / >100 Hz, voce originale −6,8 dB): INTRO −13,9; P1 −12,3; P2 −12,1; P3 −14,7; P4 −15,1; P5 −13,4; P6 −14,6; P7 −15,3; P8 −14,6; P9 −12,0 dB. Tutti nella finestra −9/−20.
- Schermata identica più lunga: 29 s sui pezzi della docente (limite Caputi 90 s); 60,7 s sulla singola scheda della verifica (domanda con sei risposte lette per intero) – oltre i 60 s ma sotto i 90.
- Nessun nome della docente nel piè di pagina (controllo rapido). Il nome è solo nella fascia gialla.
- Foglio dei fotogrammi guardato per entrambe le Parti.

## Tabella dei pezzi della docente
Vedi `tabella_tagli.md`: 10 pezzi, tutti finiscono su una frase intera (la frase finisce con il punto, il taglio cade nel silenzio dopo l'ultima parola). I tagli dentro la lezione cadono sulle pause. Le pause oltre 1,2 s tra due frasi sono accorciate a 0,6 s (solo se la pausa è davvero silenziosa).

## Tagli proposti (decide Sara)
- **Inizio del video originale:** parte a metà frase a 0:09; la lezione comincia da 0:12,6.
- **Fuori dalla lezione, non inseriti:** le divagazioni della docente nella prima ora (non legate agli argomenti) e quanto detto prima di «In questo caso questo studio…».
- Argomenti 3 e 5 sono brevi (6,5 e 4,2 min): non si allungano.

## Refusi corretti e anomalie (la master ricontrolla)
- Trascrizione automatica: corretti nelle card i termini convenience goods, shopping goods, specialty goods, routinario, opinion leader, imbuto, mappa percettiva, Cotonella, OEKO-TEX, H&M, Max & Co, Pennyblack, Louis Vuitton. Restano due card con un punto di troppo nato dal riconoscimento vocale («Per quanto riguarda quindi. La situazione che…», «…Ma valutare, diciamo…»).
- Frase incerta all'ascolto: «Zara e H&M / Massimo Dutti…»: riportata come si capisce, **da riascoltare**.
- **Mappa 9:** la mappa dice per Marina Rinaldi «alta qualità», il PDF dice «qualità e prezzo medio». Riportato come nella mappa. Numeri e contenuti non toccati.
- PDF: «Christian Lacroix», mappa: «Lacroix». Lasciato come nella mappa.
- Mappe: dove mancava una freccia o un segno ho messo «→»; i titoli sono nominali nella sua versione, perciò ho scritto io una domanda con le sue parole (dichiarato qui, come da regola).
- Il file Excel della docente ha **solo 8 domande** (6 risposte ciascuna): la verifica ne ha 8, soglia 0,8 (7 su 8).
- Il PDF della docente non si allinea frase per frase al parlato (parafrasa): le card sono le frasi dette, dalla trascrizione.
- Compiti: 5, il quarto contiene due richieste. Letti dalla voce, parole come nel PDF.

## Da approvare dalla master
- **I quiz (5 domande per argomento) li ho scritti io** dal materiale (`quiz_argomenti.json`, la chiave `ref` contiene solo il titolo dell'argomento, non una spiegazione).
- Mappa finale: la docente non ha una mappa unica, nel ripasso finale scorrono le sue 9 mappe, 3,4 s ciascuna.
- Immagine copertina e approfondimenti: acquerelli della master (IMG_A1…A9).

## Dispensa e mappe
- `Economia_Lez4_Dispensa.pdf`: 206 pagine A4 orizzontale, le schermate del video in ordine (ultima schermata di ogni slide, un quiz per domanda). Copertina con solo materia e titolo (nessun nome). Piè di pagina: materia e pagina.
- `Economia_Lez4_Mappe.pdf`: copertina «MAPPE», materia, titolo, poi le 9 mappe.
- **Limiti:** lo strato di testo invisibile viene dal riconoscimento dei caratteri sulle schermate (non dal testo originale), quindi può avere errori; non l'ho riletto parola per parola. Nelle pagine delle slide il cerchio della docente è vuoto (nel video c'è il suo tondo che si muove).

## Sottotitoli
`.vtt` per le due Parti, fatti con le frasi della docente e le voci Kore (tempi delle frasi dalla trascrizione, non riascoltati sul video finale).

## NON verificato
- Sincronismo labbra/voce misurato: no (i pezzi sono tagliati dalla stessa sorgente audio/video con le stesse espressioni; non ho misurato lo scarto).
- Pronuncia delle voci Kore (nomi stranieri, sigle) e bordi delle voci (ampiezza negli ultimi 50 ms): non ascoltati né misurati da me.
- Confronto parola per parola delle voci con i testi: non rifatto da me.
- Fotogrammi = durata × 30: Parte 1 96.635 fotogrammi video (3221,17 s) contro 3221,28 s di durata del file; Parte 2 non contata.
- Dispensa: strato di testo invisibile non riletto; sottotitoli non riascoltati.
- Verifica: 60,7 s sulla singola scheda con sei risposte lette.

## Controllo separato (agente leggero, §11)
Esaminati foglio dei fotogrammi, json e prime righe dei sottotitoli. Trovati due difetti, **corretti**: sottotitoli delle domande del quiz e della verifica fuori tempo (ora agganciati all'inizio di ogni «Domanda N», ultimo cue prima della fine del video). Non verificabili da quel controllo: pause audio (le misura il controllo rapido: OK), copertina, carattere, scatto quiz (misurato da me: OK). I sottotitoli corretti non sono stati ricontrollati da un secondo agente. Orari nella tabella dei tagli: fine pezzo = inizio della coda di 1 s.
Lo strumento `controllo_rapido.py` ha richiesto `tesseract`, installato nell'ambiente.


## Correzioni 28/12 (video `_v2`, solo scene dei quiz e della verifica)
Difetti BLOCCANTI del controllo B2, corretti con il video della consegna precedente come unica sorgente (i sorgenti delle scene non sono nel ramo). **Audio non toccato** (traccia AAC copiata byte per byte da v1: stessi −15,4 / −16,1 LUFS, voci, jingle, sincronia). Numero di fotogrammi e durata invariati (P1 96 635 fotogrammi, P2 70 241): **i tempi di inizio delle schede quiz e verifica non cambiano**, quindi le soste della pagina restano giuste (`soste_moda-economia-III-IV-lez04-p1.json` e `-p2.json`, scritti comunque con t = inizio scheda + 1,8 s e verificati sul video v2 con un fotogramma per ciascuno: tutti su «Domanda 1 di N», nessuna risposta visibile).

### 1) Risposta giusta con spunta ✓ e opzioni attenuate: CORRETTO (53 su 53 schede)
- **Verificato sui fotogrammi:** il difetto era vero. In ogni domanda di ogni quiz la scheda restava pulita per circa 20 s e poi mostrava per 2,2 s (66 fotogrammi) la soluzione (opzione giusta col bordo verde e ✓, le altre attenuate); l'ultima domanda di ogni quiz teneva la soluzione per 4,7–4,9 s fino alla dissolvenza. Alla sosta (stop.t = inizio + 1,8 s) la scheda era pulita, quindi la risposta compariva solo **dopo** la sosta, ma il video prosegue e la risposta era comunque visibile nel video (anche saltando la sosta).
- **Cosa ho fatto:** rimosso lo stato «soluzione» da tutte le domande: P1 Q1–Q6 (30 schede), P2 Q7–Q9 (15 schede) e verifica di sbarramento domande 1–8 (8 schede). I fotogrammi della soluzione sono sostituiti dagli ultimi fotogrammi puliti della stessa domanda, riprodotti all'indietro (andata e ritorno), così testo e sfondo animato restano continui; sull'ultima domanda di ogni scheda la dissolvenza a nero finale è ricostruita con lo stesso andamento (fattore di luminosità misurato sul fotogramma originale). Stesse domande, stesse opzioni, stessa grafica, stessa durata di ogni scheda e di ogni domanda.
- **Misure:** rilevatore di verde (bordo/spunta) sul video v2, tutte le schede dei quiz e della verifica: 0 fotogrammi con verde sopra soglia (massimo 10 pixel su 130 000, rumore dello sfondo; nel v1 oltre 1 100). Fogli di fotogrammi a campione (metà di ogni scheda sostituita, P1 e P2 compresa la verifica D1–D8) guardati: nessuna spunta, nessuna opzione attenuata.
- **Confronto con v1:** tutti i fotogrammi fuori dalle zone ricodificate sono **identici bit per bit** a v1 (framemd5 su tutta la Parte: 0 differenze fuori zona in P1 e in P2); tutti i fotogrammi delle schede con soluzione sono cambiati (0 uguali).

### 2) Verifica, «Domanda 6 di 8» (P2 35:25–36:15): CORRETTO
- Opzione F tagliata dal bordo inferiore e sovrapposta al piè di pagina: **verificato, vero**.
- Ho ridisegnato la scheda con un layout che entra (tutta la scheda spostata di 70 px in alto, con titolo e spazio intatti; la riga F ridisegnata per intero con carattere Figtree SemiBold 34 px, etichetta Figtree Bold gialla, stessi colori e bordi; piè di pagina rimesso al suo posto, pulito). Le sei opzioni ora stanno intere, con il testo identico e la F che finisce circa 19 px sopra il piè di pagina, senza toccarlo. Testo delle opzioni a 34 px come prima. Rifatta per tutti i 1 507 fotogrammi della scheda (sfondo animato originale conservato) e senza la soluzione (vedi 1).
- La stessa scheda era identica nella **dispensa** (pagina 203, F tagliata): sostituita l'immagine con il fotogramma nuovo (testo invisibile della pagina invariato). Non richiesto dal controllo B2, ma la dispensa deve essere identica al video.
- Altre domande della verifica (1–5, 7, 8) e dei quiz: controllate sul foglio, nessuna opzione tagliata.

- **Controllo rapido sul v2** (`controllo_rapido.py`): **ESITO OK** su Parte 1 e Parte 2 (−15,4 / −16,1 LUFS, picco −1,2 / −1,4 dBTP, 1920×1080 30 fps, 238 / 201 MB, nessuna pausa muta oltre 2,5 s, nessun nome nel piè di pagina). Fogli dei fotogrammi guardati (`foglio_fotogrammi_Economia_Lez4_Parte1_1080p_v2.jpg`, `…Parte2…`): schede quiz e verifica in blu scuro, senza spunta né opzioni attenuate. L'OCR del titolo in copertina dice «0/1 parole» su Parte 1 come già nel v1 (copertina non toccata).

### Come è fatto il v2 / limiti
- Ricodificate soltanto le parti di video attorno alle schede corrette (x264 veryfast CRF 19, 1920×1080, 30 fps, stesso SPS/PPS del v1); tutto il resto copiato dal v1 senza ricodifica. Tempi di presentazione di ogni fotogramma come in v1.
- **Non verificato:** ascolto del video v2 (l'audio non è stato toccato, ma non ho riascoltato il file finale); riguardato a occhio solo un campione di schede (tutte le 8 della verifica e 2 per ogni quiz di P1; i quiz Q7–Q9 di P2 solo con il rilevatore di verde), le altre sono controllate con il rilevatore di verde e con il confronto fotogramma per fotogramma con v1; seamless del «va e vieni» dello sfondo animato: lo sfondo ha un movimento molto lento che per 2–5 s ritorna indietro (non percepibile come scatto nei fotogrammi guardati, non misurato).
- Le migliorie non bloccanti del B2 (mappa «Dissonanza cognitiva» con testo fuori riquadro, compiti su schede bianche/riga finale ferma) **non sono state toccate** (fuori dai bloccanti). Il dubbio sui compiti è da verificare dalla master.
- Rimossi dal ramo i pezzi del video v1, i json del controllo rapido e il foglio fotogrammi di v1; sostituiti da quelli del v2.
