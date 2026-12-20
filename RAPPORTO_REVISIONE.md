# RAPPORTO DI REVISIONE · Psicologia · Parte 1 (unica Parte)
Lezione `psicologia-I-II-lez18` · titolo usato in copertina: **«Psicologia ambientale e società dei consumi»** (quello di slide e prof; il file video si chiama «Psicologia sociale e società dei consumi»: **la master decide**).

## 1. Misure sul video finale (misurato)
- `Psicologia_Lez18_Parte1_1080p.mp4`: 1920x1080 30/1, 31.22 min, 256 MB (una sola codifica x264 veryfast CRF 19, AAC 192k 48 kHz).
- Volume -16.8 LUFS, picco -4.6 dBTP. Pause mute oltre 2,5 s: nessuna. Schermate uguali oltre 3 min: nessuna.
- **controllo_rapido.py: ESITO OK** (foglio e json consegnati). Foglio guardato a occhio.
- Scatto dei quiz (`controllo_jingle.py`):
```
Q1 atteso 764.933 trovato 764.937 scarto +0.004 OK
Q2 atteso 945.233 trovato 945.237 scarto +0.004 OK
Q3 atteso 1245.000 trovato 1245.004 scarto +0.004 OK
Q4 atteso 1624.800 trovato 1624.804 scarto +0.004 OK
```
- Timbro del docente (misurato su un tratto di 280 s): acuti >4 kHz meno >100 Hz = −16,1 dB nell'originale e −16,1 dB dopo la pulizia (fascia ammessa −9/−20).
- Voci Kore: controllo della master (`controllo_voci.json`: somiglianza 0,93–1,0, bordo finale 0,0). Approfondimenti 42–48 s.

## 2. Struttura (misurato, tempi nel video finale)
| scena | inizio | durata s |
|---|---|---|
| SIGLA | 0:00 | 15.0 |
| COP | 0:15 | 20.1 |
| INTRO | 0:35 | 175.5 |
| T1 | 3:30 | 3.4 |
| T1a | 3:33 | 275.3 |
| AP1 | 8:09 | 49.2 |
| T1b | 8:58 | 162.9 |
| MAP1 | 11:41 | 25.4 |
| P1 | 12:06 | 37.7 |
| Q1 | 12:44 | 2.9 |
| T2 | 12:47 | 3.4 |
| T2a | 12:50 | 46.9 |
| T2b | 13:37 | 46.4 |
| AP2 | 14:24 | 48.2 |
| P2 | 15:12 | 32.5 |
| Q2 | 15:44 | 2.9 |
| T3 | 15:47 | 3.4 |
| T3a | 15:51 | 97.3 |
| AP3 | 17:28 | 50.1 |
| T3b | 18:18 | 107.2 |
| P3 | 20:05 | 38.9 |
| Q3 | 20:44 | 2.9 |
| T4 | 20:47 | 3.4 |
| T4a | 20:50 | 162.2 |
| AP4 | 23:33 | 44.1 |
| T4b | 24:17 | 45.8 |
| T4c | 25:02 | 94.9 |
| P4 | 26:37 | 26.5 |
| Q4 | 27:04 | 2.9 |
| GLOSS | 27:07 | 71.5 |
| RF1 | 28:18 | 15.4 |
| RF2 | 28:34 | 12.8 |
| RF3 | 28:46 | 13.6 |
| RF4 | 29:00 | 15.7 |
| MAPF | 29:16 | 25.4 |
| VER | 29:41 | 10.9 |
| SIGFIN | 29:52 | 5.0 |
| COMPINTRO | 29:57 | 3.3 |
| COMPITI | 30:00 | 72.3 |

Una sola Parte di 31 min: lezione corta, con solo il materiale del prof, non allungata. 4 argomenti, 4 approfondimenti animati, mappa del prof dopo l'argomento 1 (e mappa finale), 4 pillole, 4 quiz da 5 domande, glossario (10 voci in 3 schede), ripasso finale, verifica (10 domande dell'Excel del prof, soglia 80%), sigla finale con avviso diritti, intro «Compiti» con jingle, compiti del prof letti da Kore.

## 3. Tagli del docente: fine di ogni pezzo (trascrizione automatica)
| pezzo | inizio | fine | inizio (prime parole) | ultime 8 parole | frase finita |
|---|---|---|---|---|---|
| INTRO | 0:35 | 3:30 | ongiorno e benvenuti all' | …in stretta relazione con il contesto di vita. | sì |
| T1a | 3:34 | 8:08 | Affondando le proprie radici | …ta disposizione di banche e di cattedre. | sì |
| T1b | 8:59 | 11:40 | Insomma, abbiamo parlato di societ | …poi così tanto. Um Han già questa impostazione. | sì |
| T2a | 12:51 | 13:37 | Comunque, questo sforzo di prog | …ì detti, vabbè, trenta gloriosi. | sì |
| T2b | 13:38 | 14:23 | La consumo di massa, tutti i | …'acquisto di beni non strettamente necessari. | sì |
| T3a | 15:51 | 17:27 | In avanti, avanti, il motore | …regolate a livello europeo dal GDPR. | sì |
| T3b | 18:19 | 20:05 | Il ruolo persasivo della pubblic | …gli utenti per evitare abusi di marketing. | sì |
| T4a | 20:51 | 23:32 | Il consumismo di massa ha per | …diani da parte di ogni singolo cittadino. | sì |
| T4b | 24:17 | 25:02 | Consumismo, sostenibilità | …per evitare di generare rifiuti e sprechi. | sì |
| T4c | 25:03 | 26:37 | Cosa c'entra con la psic | …materiale di studio. delle scienze umane. | sì |

Tagli nelle pause (silencedetect), 0,15 s prima della prima parola; tolti solo «Yeah», «Um», «U» isolati e pause oltre 2,5 s. Per ordine di slide i pezzi T2b/T3b/T4b si prendono dalla seconda lettura delle slide da parte del prof (secondi 936–1133 dell'originale) e T2a/T3a/T4a dalla prima: ogni pezzo comincia e finisce su frase intera, ma l'**ordine dei pezzi è diverso da quello dell'originale** (decisione mia, per avere una slide per argomento): la master controlla che i raccordi reggano.

## 4. Mappa
Mappa del prof (1 sola, argomento 1) ridisegnata in vettoriale: stesse parole e stessa struttura (3 riquadri a catena con 2 frecce + 3 riquadri finali senza frecce, come nel suo file), colori BES con legenda, ramo per ramo con voci M1–M6, riquadro acceso in giallo, mappa intera ferma 4 s. Il suo file non ha una domanda come titolo: ho scritto **«Che cos'è la psicologia ambientale e dove si applica?»** con le parole della sua prima domanda dei compiti. Per gli altri argomenti non c'è mappa del prof: chiusi con la pillola.

## 5. Refusi e anomalie del materiale (DA CONFERMARE COL PROF / MASTER)
1. Titolo: file video «Psicologia sociale e società dei consumi» ≠ slide/prof «Psicologia ambientale e società dei consumi».
2. Excel domanda 3: risposta sbagliata 3 con il testo ripetuto due volte; corretta nel test del video (`verifica_finale.json`); l'xlsx originale è copiato com'è.
3. Slide 4: «incremento democratico» (forse «demografico»): lasciato com'è sulla slide; la voce Kore non lo dice.
4. Il prof dice «Edward Levin»; l'Excel scrive «Lewin»: nei sottotitoli e nel quiz «Lewin».
5. Date lette dal prof e usate negli approfondimenti (1987 per il rapporto Brundtland, Carosello 1957–1977, Rai dal 3 gennaio 1954): prese dal parlato, non verificate altrove.
6. Sigle spiegate sullo schermo: Rai (nella card e a voce), GDPR (striscia in basso mentre il prof ne parla; la spiegazione «regolamento europeo sulla protezione dei dati personali» non è nel materiale ma serve al disciplinare BES).
7. Le card delle parti in cui il prof parla «a braccio» (non legge la slide) si accendono sull'argomento più vicino, non su una frase letta: sono punti approssimati. Le parti in cui legge la slide sono agganciate ai tempi della trascrizione.
8. Nell'intro il riquadro «Argomenti» resta come card unica con righe evidenziate: nessuna card intera del prof (parlato libero).

## 6. Immagini e fonti
Nessuna immagine esterna: solo grafiche tipografiche e il materiale del prof. Nessuna foto di persone reali oltre al prof (dal suo video).

## 7. Consegne
Video a pezzi da 90 MB + sha256, `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json` (con `verifica_s` e `compiti_s`), `quiz_argomenti.json`, `verifica_finale.json` + xlsx del prof, `compiti.json`, dispensa A4 (33 pagine, testo invisibile), PDF mappe, foglio fotogrammi e json del controllo rapido, strumenti usati in `strumenti_lezione/`.

## 8. Cosa NON ho verificato
- **Il controllo separato del §11** non è stato fatto da un agente diverso: l'ho fatto io stesso (foglio e json). Va fatto dalla master.
- Sincronia labbra/voce: per costruzione (video e audio tagliati insieme dallo stesso originale, stessi istanti) ma **non misurata** a 0,04 s.
- Pronuncia dei nomi stranieri nelle voci Kore (Humboldt, Proshansky, Ittelson, Brundtland, Gestalt, Pacific Trash Vortex, place identity, Maslow): non ho ascoltato, si fida del controllo della master.
- Sottotitoli: fatti dalla trascrizione automatica con correzione dei nomi (Proshansky, Ittelson, Lewin, Brundtland, Maslow, Gestalt, Carosello, Shinrin-yoku, Kaplan…). **Non riletti riga per riga**: restano errori di riconoscimento nel parlato del prof; i sottotitoli sono spenti all'avvio. Il tratto «Rachel e Stephen Kaplan» è una mia ricostruzione da confermare.
- Immagine del prof a 1092×614 nell'originale, webcam ingrandita 2,2×: leggermente morbida (limite dell'originale). Nei primi 11 s la webcam dell'originale si sposta: ritaglio seguito a mano, piccolo ballo visibile nel passaggio (0:46–0:47 circa).
- Riduzione del rumore: filtro `afftdn` (il modello `arnndn` non c'è nell'ambiente).
- Le 20 domande dei quiz sono scritte da me dal materiale: **la master le approva**.
- Nessun controllo del «piè di pagina» oltre al foglio (solo «PSICOLOGIA» e «Pagina N»).
