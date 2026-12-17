# Rapporto di revisione · Economia e marketing delle aziende della moda · «Strategia»
Tag `moda-economia-III-IV-lez04` · docente Prof.ssa Piera Caputi · 17/12

## Consegna
| | Parte 1 | Parte 2 |
|---|---|---|
| Contenuto | sigla, copertina, argomenti 1–6 | sigla, spiegone, argomenti 7–9, glossario, ripasso finale con le 9 mappe, verifica di sbarramento, sigla finale con avviso diritti, intro «Compiti», compiti |
| Durata | 53,7 min | 39,0 min |
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz | idem |
| Peso | 231 MB | 199 MB |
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
