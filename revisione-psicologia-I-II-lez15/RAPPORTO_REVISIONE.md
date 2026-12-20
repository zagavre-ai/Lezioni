# RAPPORTO DI REVISIONE · Psicologia · La ricerca nelle scienze umane: principi e procedure · Parte 1

Lezione `psicologia-I-II-lez15` (I e II anno, Liceo delle scienze umane). Una sola Parte: 48 min 59 s (meno di 50 minuti con il solo materiale del docente: non si allunga).

## Misure sul video finale
- File: `Psicologia_Lez15_Parte1_1080p.mp4`, 1920×1080, 30 fps, x264 veryfast, AAC 192k 48 kHz, **347 MB** (sotto 400). Durata 2939,2 s, 88175 fotogrammi video.
- Volume **−16,5 LUFS**, picco **−2,6 dBTP**.
- `controllo_rapido.py`: **ESITO OK** (nessuna pausa mute oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, titolo in copertina 6/6 parole). Il foglio dei fotogrammi è stato guardato: fondo bianco, schede blu scuro a tutto schermo, riquadro 4:3 con fascia gialla, mappe con legenda BES, intro «Compiti» in fondo.
- `controllo_jingle.py`: scatto del quiz a +0,5 s dall'inizio di Q1, Q2, Q3, scarto +0,005 s (OK).
- Struttura: sigla, copertina, introduzione del docente (2 min 21 s, sotto i 3 minuti), 3 argomenti (titolo con jingle, docente, approfondimenti animati, mappe del docente, pillola di ripasso, quiz da 5), glossario, ripasso finale, mappa finale, verifica di sbarramento (10 domande del test Excel, soglia 80%), sigla finale con avviso diritti, intro «Compiti», compiti del docente (4) letti con la voce Kore.

## Tagli del docente (fine di ogni pezzo)
| Pezzo | Minuto | Tempi nell'originale (s) | Ultime parole | Frase finita |
|---|---|---|---|---|
| INTRO | fine 2:50 | 0.1–141.2 | …corso, ma capiamo bene come fare cosa fare. | sì |
| D1a | fine 9:32 | 141.4–518.0 | …Sui genitori c'è scritto tanto, ma sui nonni? | sì |
| D1b | fine 16:43 | 519.2–906.4 | …D'accordo? | sì |
| D2a | fine 23:31 | 906.4–1214.8 | …e dalle aspettative dell'intervistatore. | sì |
| D2b | fine 28:26 | 1214.8–1464.8 | …non strutturata con un colloquio libero e adattabile. | sì |
| D3a | fine 35:24 | 1465.0–1727.9 | …o disaccordo attraverso una scala di valutazione. | sì |
| D3b1 | fine 39:33 | 1728.1–1931.1 | …loro dopo giorni di, diciamo così, di isolamento. | sì |
| D3b2 | fine 42:32 | 1931.1–2064.1 | …che le cose avrebbero preso con la piega. | sì |

Nota: nella prima versione D1a finiva su «Per dire» (frase lasciata a metà dal docente). Corretto: il pezzo ora finisce su «Sui genitori c'è scritto tanto, ma sui nonni?» e il frammento «Per dire» è stato tolto come incespicamento. D3b2 finisce con «…che le cose avrebbero preso con la piega»: la frase è finita a voce; la trascrizione automatica potrebbe aver sbagliato l'ultima parola.

## Timbro della voce del docente (rapporto tra acuti sopra 4 kHz e voce sopra 100 Hz, prime 100 s di ogni pezzo)
- INTRO: originale -15.3 dB, finale -16.0 dB
- D1a: originale -14.6 dB, finale -14.9 dB
- D1b: originale -16.0 dB, finale -16.5 dB
- D2a: originale -17.1 dB, finale -17.7 dB
- D2b: originale -17.6 dB, finale -18.2 dB
- D3a: originale -17.5 dB, finale -18.0 dB
- D3b1: originale -17.1 dB, finale -17.8 dB
- D3b2: originale -15.2 dB, finale -15.8 dB

Tutti tra −9 e −20 dB, differenza dall'originale sotto 1 dB.

## Anomalie nel materiale del docente (da portare a Sara)
- Mappa 2 (osservazione): «partecipante» e «non partecipante» sono scambiati rispetto alle sue slide. Disegnata come nel suo file, segnalato alla master.
- Mappa 8: «variabile indipendente» compare due volte (la seconda doveva essere «dipendente»?). Riportata come la dice il docente.
- La trascrizione automatica ha sbagliato alcuni nomi; nei sottotitoli e nelle slide sono corretti: Eichmann, Rorschach, Likert, «macchie», «Introduzione».

## Cosa è stato scritto da noi (la master lo approva)
- I tre quiz da 5 domande (`quiz_argomenti.json`) sono scritti da me dal materiale del docente.
- La verifica di sbarramento è il test Excel del docente (10 domande, `verifica_finale.json`).
- `compiti.json`: 4 compiti del docente, letti con la voce COMPITI (tempi dalla master).
- Voci Kore: le ha generate la master. Per `A5_APPROF` e `A2_MAPPA` ho chiesto la ripetizione (R2): la prima leggeva le istruzioni ad alta voce e la seconda era troncata. Le R2 sono montate.

## File consegnati
Video a pezzi da 90 MB con sha256, `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json` (rigenerati sul video finale), `compiti.json`, `quiz_argomenti.json`, `verifica_finale.json`, dispensa A4 con testo invisibile, PDF delle mappe (copertina «MAPPE»), foglio dei fotogrammi e json del controllo rapido.

Nella dispensa le pagine delle schede scure hanno il «Pagina N» aggiunto solo nel PDF; nel video i numeri di pagina non sono sempre crescenti (le slide del docente tornano indietro tra un argomento e l'altro, per esempio «L'origine della ricerca»), mentre il PDF segue l'ordine degli argomenti: l'ordine delle pagine non coincide al 100% con quello del video.

## Correzioni dopo il controllo dell'agente separato
- Dispensa pagina 2 («Di cosa parliamo»): era quasi bianca, ora mostra le tre card come nel video.
- Mappe: l'etichetta di rami multipli («può essere», «converge», «che si confronta con») ora è disegnata per ultima, così le linee non la coprono. Scritte delle mappe a 34 px.
- D1a: vedi nota sulla tabella dei tagli.

## Cosa NON è stato verificato
- Quiz, verifica, glossario e mappa finale non sono visibili sul foglio dei fotogrammi: non guardati a occhio.
- Il sincrono labbra/voce non è stato misurato con uno strumento: audio e video del docente escono dallo stesso istante dell'originale per costruzione.
- Non ho ascoltato le voci Kore: pronuncia dei nomi stranieri non controllata da me (bordi e trascrizione: report della master, similarità 1,0).
- I sottotitoli sono automatici, corretti solo sui nomi propri e sui termini sopra.
- Il timbro è misurato solo sui primi 100 s di ogni pezzo.
- L'agente separato del §11 controlla solo foglio, json e file di consegna (vedi sotto).
