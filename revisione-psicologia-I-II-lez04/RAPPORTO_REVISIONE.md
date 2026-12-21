# RAPPORTO DI REVISIONE · Psicologia · La memoria · Parte 1

Docente: Prof. Giorgio Mazzotti (nome solo nella fascia gialla). Una sola Parte, 38:59.

## Misure
- Video `Psicologia_Lez4_Parte1_1080p.mp4`: 1920×1080, 30 fps, 2339,07 s (38,98 min), 302 MB, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica.
- Volume −16,1 LUFS, picco −3,1 dBTP.
- Controllo rapido: **ESITO OK** (pause mute: nessuna; nome del docente nel piè di pagina: nessuno; schede con fasce: nessuna; schermate ferme oltre 3 min: nessuna; titolo in copertina 1/1 parole). Foglio fotogrammi guardato: fondo bianco, riquadro 4:3 con fascia gialla, schede blu scuro a tutto schermo, card intere a 40 px, mappe con legenda BES.
- Jingle `quiz.wav`: scarto +0,000 s su Q1–Q5 (`controllo_jingle.py`).
- Introduzione del docente sulla copertina: 68 s (massimo 3 minuti). Nessun riquadro del docente prima che parli.

## Tagli del docente (tutti su frase intera)
| Pezzo | Minuto | Originale (s) | Ultime parole | Frase finita |
|---|---|---|---|---|
| D0 | 1:28 | 0.00–67.95 | …negativi, da lì quindi condizionamenti, e via dicendo. | sì |
| D1 | 8:32 | 68.35–470.60 | …regola il flusso informativo e coordina i processi. | sì |
| D2 | 14:13 | 471.45–729.00 | …come si fa a andare in bici, eccetera. | sì |
| D3 | 25:05 | 729.80–1300.45 | …emotiva e il normale svolgimento delle relazioni sociali. | sì |
| D4 | 33:43 | 1302.40–1651.30 | …ancora di più le basi fondamentali del corso. | sì |

Nell'originale non c'erano pause oltre 2,5 s nei tratti usati: nessun accorciamento. Il vecchio taglio a 1599,6 s cadeva dentro «eccetera»: l'ultimo pezzo è stato unito e finisce a 1651,3 s.

## Audio del docente
Filtro dei bassi 80 Hz, riduzione leggera del rumore, −16 LUFS. Timbro (volume sopra 4 kHz meno volume sopra 100 Hz): originale −14,6 dB, pulito −14,7 dB; sul video finale D1 −13,6 (originale −14,7), D3 −13,8 (−14,5), D4 −13,6 (−14,4). Tutti entro −9…−20 dB.

## Voci Kore (17, dalla master)
Controllate dalla master (somiglianza 0,916–1,0; bordo finale 0,0 su tutte). Numeri e anni in lettere nei testi, in cifre sullo schermo. Mai il nome del docente. Approfondimenti 42–44 s, solo dal materiale del docente.

## Struttura
Sigla, copertina «LA MEMORIA» con argomenti e benvenuto; per ciascuno dei 4 argomenti: titolo con jingle, docente con slide sincronizzate (max 3 card, bordo giallo all'inizio della frase), approfondimento animato, mappa (mappe del docente: due nell'argomento 3 e una nel 4; gli argomenti 1 e 2 non hanno mappa del docente e chiudono con la pillola), pillola di ripasso, quiz da 5 domande. Poi glossario animato, ripasso finale, mappa finale, verifica di sbarramento (10 domande del test Excel del docente, soglia 80%), sigla finale con diritti, intro «Compiti» e compiti letti da Kore. Dispensa A4 e PDF mappe nella cartella.

## Da confermare / anomalie (per la master)
1. **Memoria sensoriale**: nella slide del docente c'è «meno di un secondo», a voce dice «due secondi». Le card seguono la voce.
2. **Refusi corretti**: test Excel «como» → «come»; mappa 2 del docente «progresse» → «pregresse».
3. **«Sindrome ipertimesica»**: il termine viene dalla trascrizione automatica («ipertonica timesica»): da ricontrollare.
4. **Titoli delle mappe**: scritti da me con le parole del docente (titoli suoi: «Studi e indagini sulla memoria», «Dimenticanze fisiologiche e strategie di memorizzazione», «Le disfunzioni della memoria»).
5. **Compiti**: le 4 domande del PDF «LEZIONE 4» (confermato dalla master).
6. **Quiz 4×5**: scritti da me da slide e parlato; la master li approva.
7. Le conclusioni del docente (1602–1651 s) stanno in fondo all'argomento 4, con una slide «Conclusioni».
8. Sottotitoli: solo il parlato del docente, nomi propri corretti con regole; tempi delle righe proporzionali, quindi approssimativi.
9. La webcam originale è morbida: limite della sorgente (1092×614, 246×138 px).

## Non verificato
- Sincronia labbra e voce non misurata con strumento: per costruzione video e audio vengono dallo stesso intervallo.
- Sottotitoli non riletti per intero.
- Pronuncia dei nomi stranieri nelle voci Kore: ascolto non fatto da me (controllo della master).
- Dispensa guardata a campione.

## Controllo dell'agente separato
Vedi sotto.
Agente separato, controllo leggero su foglio, json e file di consegna: nessun difetto. Foglio OK; controllo rapido ESITO OK; json validi (4 quiz da 5 domande, verifica 10 domande soglia 80, compiti 4); sha256 delle parti uguale; il nome del docente non compare nei json per lo studente né nel .vtt; copertine di dispensa e mappe giuste. Non controllato dall'agente: audio, sincronia, testi delle voci, scritte a 34 px su 4 fotogrammi.
