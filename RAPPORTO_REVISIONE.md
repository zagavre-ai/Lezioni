# RAPPORTO DI REVISIONE · Psicologia · «Adolescenza: disturbi e dipendenze» · Parte 1

Lezione unica, una sola Parte (39,6 minuti: sotto i 50 va bene, non si allunga). Docente: Mazzotti. Tag `psicologia-I-II-lez17`.

## 1. Misure sul video finale
| Controllo | Esito |
|---|---|
| Formato | 1920×1080, 30 fps, x264 CRF 19, AAC 192k 48 kHz |
| Durata / fotogrammi | 2376,9 s = 71 307 fotogrammi (durata × 30 verificata) |
| Peso | 300 MB (una sola codifica) |
| Volume | −16,0 LUFS, picco −1,3 dBTP |
| Pause mute oltre 2,5 s | nessuna (controllo rapido) |
| Timbro del docente | acuti sopra 4 kHz meno suono sopra 100 Hz: **−15,4 dB** nel video, **−15,7 dB** nell'originale (limiti −9/−20) |
| Sincronia audio/video | scarto costante +0,016 s misurato su 5 pezzi del docente per correlazione con l'audio del pezzo montato (limite 0,04 s) |
| Scatto del jingle quiz | scarti +0,016/+0,017 s sui 5 quiz (`controllo_jingle.py`, limite 0,05 s) |
| Piè di pagina | solo «PSICOLOGIA» e «Pagina N» |
| Schermate ferme oltre 3 min | nessuna |
| Titolo in copertina | 3/3 parole, esatto |
| Controllo rapido | **ESITO OK** (json e foglio dei 24 fotogrammi, guardato a occhio) |

Difetti trovati e corretti durante il lavoro: pause mute di 2,6–3,2 s su schemi di ripasso, schede quiz e fine mappa (accorciati gli stacchi, scheda quiz da 3,6 s, suono di passaggio spostato); picco +0,6 dBTP e volume −14,7 (rifatta la normalizzazione in due passate); titolo lungo della slide «I disturbi del comportamento alimentare (DCA)» che andava a capo sotto la card (ora su una riga); scarto audio/video che cresceva fino a 0,4 s nei giunti (ora unione con sovrapposizione esatta, scarto costante 0,016 s).

## 2. Struttura (minuti nel video)
Sigla 0:00 · copertina con benvenuto e introduzione del docente (1:22 di docente, sotto i 3 min) 0:15 · argomenti 1–5 con titolo+jingle, docente con slide, approfondimento animato (6 in tutto, da 35,7 a 47,8 s: due sono sotto i 40 s, perché la voce della master è quella; non allungati), pillola di ripasso, schema di ripasso, quiz da 5 domande · glossario · riepilogo finale · mappa finale (ramo per ramo, ferma 4 s) · verifica di sbarramento · sigla finale con avviso diritti · intro «Compiti» con jingle · compiti letti da Kore (due schede, una sola voce COMPITI).
Tempi esatti: `timeline_Parte1.json` e `scheda_pubblicazione_Parte1.json`.

## 3. Pezzi del docente: dove finisce ognuno
Tagli agganciati alle pause (energia minima), mai a metà frase. Riordinate per argomento le letture delle slide 6–9 (spostate negli argomenti 2–5) per evitare il «già visto».
| # | Pezzo | Fine nel video (min:s) | Ultime parole | Frase finita |
|---|---|---|---|---|
| 1 | blocco 0 | 2:00.4 | …non dipendenze positive. | sì |
| 2 | blocco 1 | 2:05.2 | …Allora... | sì |
| 3 | blocco 1 | 14:02.4 | …prolungano il disturbo, come la depressione o l'isolamento. | sì |
| 4 | blocco 1 | 15:16.7 | …centro diurno, trattamento residenziale, ricovero ospedaliero. | sì |
| 5 | blocco 2 | 20:28.4 | …tentativo di sfuggire a situazioni di profonda solitudine. | sì |
| 6 | blocco 2 | 21:44.2 | …ed ecstasy, classificate in base alla loro pericolosità. | sì |
| 7 | blocco 3 | 23:15.9 | …Beh, tra le dipendenze comportamentali spicca sicuramente. | sì |
| 8 | blocco 3 | 24:21.9 | …Di divertimento. | sì |
| 9 | blocco 3 | 24:49.0 | …rendimento scolastico, sbalzi d'umore e bugie sul denaro. | sì |
| 10 | blocco 4 | 28:13.5 | …fragili o che non hanno trovato un'alternativa. | sì |
| 11 | blocco 4 | 28:56.3 | …avigazione compulsiva alla ricerca continua di informazioni. | sì |
| 12 | blocco 5 | 32:14.0 | …consapevoli, competenti (e responsabili: parole presenti nell audio, 1373,65–1374,44 s, non riconosciute dalla trascrizione) | sì |
| 13 | blocco 5 | 34:35.7 | …che ci condizionano, persone che indirettamente, come dire. | sì |
| 14 | blocco 5 | 34:46.0 | …per evitare appunto di incorrere in tutto questo. | sì |

Tolti perché non sono lezione: 1121–1133 s e 1480,9–1485,4 s (cenni all'operatore), «Hora.» a 1375,8 s. Pezzo 12: la trascrizione automatica si ferma a «competenti,» ma nell'audio c'è altro parlato fino a 1374,4 s («e responsabili», sentito, non riconosciuto dalla trascrizione): si chiude su una frase intera. Pezzo 13: il docente lascia la frase con «come dire.»; una pausa di 5 s è accorciata.

## 4. Voci Kore (della master)
Montate quelle di `vox/` della master. Riconoscimento 93–100 %, nessuna frase non agganciata; bordi inizio/fine 0,0. Nel montaggio dissolvenza breve su ogni voce. Il nome del docente non è mai detto né scritto nelle animazioni (solo nella fascia gialla).

## 5. Refusi e anomalie del materiale (da portare al docente tramite la master)
- Compito 4 del PDF dei compiti troncato («…i meccanismi di base»): riportato com'è.
- La mappa del docente scrive «LAD» invece di «IAD»: corretto nella nostra mappa. Sigle DCA, GAP, IAD scritte in maiuscolo.
- Titolo della mappa: la mappa del docente non ha la domanda; scritta una domanda con le parole del docente (da confermare).
- L'Excel dice «seconda metà degli anni Novanta», il docente dice «fine anni Novanta»: lasciato come lo dice il docente nel video; la verifica usa il testo dell'Excel.
- Il docente dice «108 strutture»: riportato così.
- Tratto 846,3–848,2 s del docente incomprensibile alla trascrizione: sottotitolo omesso; **da riascoltare**.
- Excel, domanda 8: formulata in modo strano; riportata com'è.
- **I quiz da 5 domande per argomento (25) li ho scritti io dal materiale del docente: vanno approvati dalla master** (`quiz_argomenti.json`). La verifica finale usa le domande dell'Excel (`verifica_finale.json/.xlsx`).
- Colori BES della mappa: pesca centro, paglierino disturbi, menta fattori scatenanti, lilla conseguenze della IAD.

## 6. Da ascoltare (master)
«binge eating disorder», «information overload», SerD, IAD, nomi stranieri e sigle nelle voci Kore.

## 7. Cosa NON è stato verificato
- Controllo dell'agente separato del §11: vedi sezione 8.
- Sincronia labbra misurata sulla posizione dell'audio nel montaggio, non a occhio sulle labbra; il taglio viene dalla stessa sorgente.
- Riduzione rumore con filtro standard (manca il modello di rete neurale del kit): la voce non è stata alterata (timbro misurato sopra).
- Testa del docente a contatto col bordo alto del riquadro: già così nell'originale.
- Sottotitoli: voce del docente dalla trascrizione corretta con i termini del materiale, voci Kore dal loro testo; non riletti per intero.
- Dispensa: testo invisibile verificato con `pdftotext`; non riaperta pagina per pagina dopo la correzione del titolo (pagina 3 rigenerata e riletta).
- Immagini: tutte nostre (grafiche vettoriali e schermate del docente); nessuna foto scaricata dal web, nessuna immagine di repertorio.

## 8. Controllo separato
Fatto da un agente separato, leggero (foglio, json, timeline, compiti, quiz, dispensa, mappe). **Nessun difetto bloccante.** Non nuovi bloccanti. Non bloccanti trovati:
1. Mappe PDF, pagina 1: lo strato di testo invisibile non diceva «MAPPE» → **corretto** (ora «MAPPE · PSICOLOGIA»).
2. Mappe PDF: la copertina non ha l'elenco degli argomenti della copertina delle slide → **residuo**, lo dichiaro.
3. Approfondimenti AP3 (35,7 s) e AP1b (39,3 s) sotto i 40 s → residuo, voci della master.
4. Compito 4 troncato nel PDF del docente → da confermare.
Il revisore non ha potuto vedere sul foglio quiz, mappa finale, glossario, sigla finale e intro Compiti: per questi vale il controllo rapido (nessuna pausa muta, nessuna scheda con fasce).
