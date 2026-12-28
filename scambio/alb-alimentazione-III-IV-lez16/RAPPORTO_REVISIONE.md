# Rapporto di revisione · Scienza e cultura dell'alimentazione · «Alimenti» · Parte 1

Video: `Alimenti_Lez16_Parte1_1080p.mp4` (3 pezzi da 90 MB, sha256 in `*.sha256`). 45:38,7 · 1920×1080 · 30 fps · 82160 fotogrammi (= durata × 30) · 251 MB · x264 veryfast CRF 19 · AAC 192k 48 kHz.
Struttura: sigla, copertina con benvenuto Kore, introduzione della prof (17,8 s), 5 argomenti (titolo con jingle, prof con slide, approfondimenti animati, ritorno alla prof, mappa BES ramo per ramo, pillola di ripasso, quiz), glossario, ripasso finale, mappa finale, verifica di sbarramento, sigla finale, intro «Compiti», compiti letti dalla voce Kore.

## Misure
- Volume −16,5 LUFS, picco vero −1,5 dBTP (il sorgente della prof è saturo, +3,3 dBTP: limitatore).
- Timbro della prof (energia sopra 4 kHz meno quella sopra 100 Hz): originale −13,1 dB, finale −13,5 dB (limite −9…−20). Misurato su un solo tratto di 40 s dell'argomento 1.
- `controllo_rapido.py`: **ESITO OK** (nessuna pausa muta oltre 2,5 s, nessun nome nel piè di pagina, titolo in copertina 1/1, nessuna schermata uguale oltre 3 min). Foglio e json in consegna.
- `controllo_jingle.py` (con il percorso del jingle di questo ambiente): Q1–Q5 scarto +0,003 s, OK. `controllo_finale.py` scrive «quiz: jingle di riferimento non trovati» solo perché cerca il file in `/home/claude/...` che qui non esiste: non è un difetto del video.
- Nessun fermo immagine della prof. Sincronia labbra/voce: audio e video della prof vengono dallo stesso file sorgente, tagliati negli stessi punti; **non misurata** con uno strumento.
- Bordi delle voci Kore: ultimi 50 ms a 0,000 (soglia 0,03) su tutte le 25 voci. Dissolvenza 30 ms nel montaggio.
- Sottotitoli `.vtt`: 587 cue, nessuna sovrapposizione. Per la prof tempi a livello di parola. Il controllo automatico dà «DA GUARDARE» (attacco sulla voce entro 0,3 s: 72% di 25 casi verificabili).

## Tagli dei pezzi della prof (fine di ogni pezzo)
Nessun taglio oltre alle pause (pause della prof oltre 1,2 s accorciate a 0,6 s, solo tra due frasi).
| Pezzo | Inizio (min) | Fine (min) | Prime parole | Ultime 6–8 parole | Frase finita |
|---|---|---|---|---|---|
| INTRO | 0:48.6 | 1:06.4 | Un'ultima attenzione si rivolge agli alimenti | …specifici che vengono presi diciamo da altre prospettive. | sì |
| A1a | 1:10.2 | 3:42.3 | Partiamo con quello che abbiamo già | …102 cm e nelle donne gli 88 cm. | sì |
| A1b | 4:38.1 | 5:56.1 | Nel momento in cui facciamo un | …la pesante invece verso, per esempio, gli agricoltori. | sì |
| A2a | 8:28.3 | 10:49.5 | Nel momento in cui io ho | …dei cali di vitamine o di sali minerali. | sì |
| A2b | 11:42.2 | 12:25.1 | Nel momento in cui invece pongo | …per la percentuale dell'energia che deve essere ripartita. | sì |
| A3a | 14:40.9 | 16:08.4 | Nel momento in cui parliamo di | …rossa, abbiamo detto 1 o 2 a settimana. | sì |
| A3b | 16:53.7 | 19:09.2 | Arriviamo quindi. | …risultato finale a quel determinato alimento o piatto. | sì |
| A3c | 19:37.2 | 22:30.6 | Nel momento in cui parliamo però | …quello successivo e quindi a delle nuove sensazioni. | sì |
| A3d | 23:28.4 | 24:50.3 | Nel momento in cui invece abbiamo | …vista che vengono presi nell'analisi sensoriale del vino. | sì |
| A4a | 26:59.1 | 29:23.1 | Nel momento in cui invece devo | …alimenti e dove poter riscontrare la loro presenza. | sì |
| A4b | 30:32.5 | 31:27.9 | Nel momento in cui, invece, vado | …quindi di riconoscere quell'alimento come sicuro, come sano. | sì |
| A5a | 33:16.7 | 34:05.2 | Cosa avviene in questo caso? Possono | …facciamo riferimento a una macchia traslucida su carta. | sì |
| A5b | 35:00.6 | 36:29.4 | Nel momento in cui, invece, dovessi | …della della derrata appunto nei punti vendita. | sì |
| CHIUS | 38:29.4 | 40:25.9 | Nel momento in cui comunque io | …deriva più che altro da queste risorse digitali. | sì |

### Tagli PROPOSTI a Sara (non applicati: decide lei)
Esitazioni o frasi lasciate a metà dalla prof, nei tempi del video originale: 411,6–413,3 s «diciamo ehm»; 418,8–420,2 «Questo grafico…»; 1060,9–1064,5 frase abbandonata; 1233,2–1234,1 «diversa.»; 1253,5–1260,5 frammento abbandonato (prima della parte su turismo e comunicazione digitale); alcune ripetizioni lunghe.

## Anomalie e refusi (master: da ricontrollare)
- **Nome della materia:** la slide della prof dice «Scienze…», la cartella dei compiti e l'avvio «Scienza e cultura dell'alimentazione». Usato quest'ultimo ovunque (domanda già inviata alla master).
- Refusi del PDF corretti nelle nostre slide: «L'acqua è la componente esterna viene apportata» → «L'acqua esterna viene apportata…»; «il Pastiera»; «Blanc manger». Sigle spiegate: kcal, LAF, DOP, IGP, TID, MB, FE, IMC.
- Valori riportati come li dice la prof, senza calcoli: metabolismo 1850–3500 kcal e 2000–2700 kcal (due intervalli nel PDF); «1–3 porzioni di grassi da condimento».
- «FAO-WHO-LARN» non è sciolto nel materiale: lasciato com'è.
- La verifica di sbarramento ha solo 4 domande (file Excel della prof): con soglia 80% servono 4 su 4.
- Le mappe della prof non hanno la domanda come titolo: scritte con le sue parole (una per argomento).
- La quarta mappa («Territorio») è completata a fine lezione col ramo «Comunicazione digitale», perché la prof ne parla alla fine.
- Quiz di argomento: scritti da noi dal materiale, **in attesa di approvazione della master** (`quiz_argomenti.json`).

## Immagini e fonti
Cinque acquerelli generati dalla master (copertina, bilancia, degustazione, territorio, laboratorio). Nessuna immagine presa dal web. Il tondo della prof è ritagliato dal video originale (64×64 pixel, ingrandito con pulizia e nitidezza: resta morbido).

## Controllo separato (agente che non ha montato)
Nessun difetto bloccante. Punti segnalati: (1) il quiz e la verifica nel video sono schede di 4,6 s e 12 s, le domande sono nel json interattivo, come da modello; (2) sottotitoli: 72% di attacco sulla voce; (3) card con lista che si costruisce (es. 19:58 «analisi visiva,»): fotogramma preso a metà costruzione; (4) fondo bianco nelle brevi schede «Ora torniamo dalla professoressa» (come il modello Gonna).

## NON verificato
- Ascolto delle voci Kore (pronuncia di nomi stranieri: Fehling, Quevenne, Slow Food, Sichèry…): controllate solo con trascrizione automatica; i numeri tornano ma la trascrizione scrive cifre e sbaglia alcuni termini.
- Trascrizione della prof (ASR): corretti i termini noti (LAF, alizarina, Sichèry, Slow, De.Co.) ma non riascoltata tutta: i sottotitoli possono avere errori.
- Sincronia labbra/voce misurata a 0,04 s; bordo giallo delle card sui 10 punti; refusi a campione nelle slide oltre quelli indicati.
- Dispensa e PDF mappe: copertine e alcune pagine viste; le altre non una per una. Il testo invisibile c'è (2907 parole).
- Sigla finale con avviso diritti: presente nella timeline (5 s), fotogramma non guardato singolarmente.
- Tempi: consegna oltre le 2 ore e mezza perché le voci Kore sono arrivate in due giorni.

## Correzioni 28/12 (v2)
- **Bloccante 1 · approfondimento «Che cosa raccontano le sigle sulle etichette?» (1762,7–1829,1 s): corretto.** Verificato sul video v1: scheda bianca col solo titolo per ~60 s (le tre card DOP/IGP/STG comparivano solo negli ultimi 3 s). Scena rifatta, stessa grafica degli altri approfondimenti (fondo bianco, card a 40 px, bordo giallo sulla frase in corso, sigilli/icone vettoriali), costruita sulla voce Kore già consegnata (testo A4_APPROF, tempi misurati sull'audio):
  - slide 1: DOP, IGP, STG con la loro spiegazione; slide 2: vini (DOC, DOCG, IGT), PAT + presìdi Slow Food, De.Co. con spiegazione; slide 3: «marchi di qualità»; slide 4 «E il territorio?»: paesaggio, cereali, carni e salumi; slide 5: olio, vini (DOP e IGP rispiegate). Al massimo 3 card per slide; nessuna schermata ferma oltre ~15 s.
  - Voce, durata (82160 fotogrammi = 2738,667 s) e ritorno «Ora torniamo dalla professoressa» **identici al v1**: audio copiato senza ricodifica; ricodificati solo i fotogrammi 52847–55097 (1761,6–1836,6 s), il resto del video è copiato. Dissolvenza di ingresso e uscita come l'originale. Nessuno spostamento dei tempi → **nessun `soste_` da aggiornare**, durata invariata, vtt/timeline/scheda identici (copiati come `_v2`).
  - Nessuna immagine nuova richiesta alla master (solo grafica vettoriale disegnata da noi). Nessuna voce nuova.
- Da riportare alla master: DOC/DOCG/IGT sono scritte sullo schermo senza espansione perché né la voce né il materiale della docente le spiegano (la slide della docente scrive «DOC / DOCG / IGT (per i vini)»); non inventate. Se serve rispiegarle, serve una voce nuova.
- **Non verificato:** `controllo_rapido.py` non rilanciato sul v2 (macchina carica, tesseract assente): il foglio fotogrammi e il json consegnati restano quelli del v1, valido per il resto del video che è invariato; guardati a mano i fotogrammi dell'intera scena (1 ogni 4 s) e i bordi di taglio; non rimisurati LUFS/picco (audio copiato bit per bit, quindi invariato); sincronia card/voce a ±0,3 s stimata dalle pause dell'audio, non su trascrizione automatica; gli altri bloccanti/migliorie di C2 non toccati.
- Sorgente del rendering: `correzioni_28_12/render_approf_A4.py`.
