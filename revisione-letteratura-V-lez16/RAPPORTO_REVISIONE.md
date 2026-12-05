# RAPPORTO REVISIONE · Letteratura italiana V · Lezione 16 · Umberto Saba — correzioni 22/11 fatte (consegna 23/11)
Video `Letteratura_Lez16_Parte1_1080p.mp4` in parti da 90 MB (`cat …parte_* > …mp4`, sha256 nel file `.sha256`). 1920×1080, 30 fps, durata 55:05, −16,3 LUFS, picco −1,1 dBTP (misurati da `controllo_rapido.py`).

## Correzioni della master (22/11 21:40) — stato
1. **Card sole troppo lunghe** (pag. 21 e pag. 48): unite alle slide vicine / card di contesto; nessuna schermata ferma oltre 3 min (controllo: lista vuota).
2. **Mappa**: testo a 36–38 px nelle 5 schermate (prima ~24), ognuna ferma 2,5 s più suono di passaggio (non 6,5 s).
3. **Finale**: sigla del kit con avviso dei diritti e il suo audio, poi intro «Compiti» con jingle; schede quiz/verifica con «Rispondi · premi Controlla · poi Continua».
4. **Pause lunghe** a 11:43, 12:53, 15:06, 26:41, 26:45, 42:39, 44:33, 48:23, 49:00, 52:10, 53:42 accorciate; ora le pause mute >2,5 s sono eliminate tranne la lettura dei compiti (vedi sotto).

## controllo_rapido.py
Nome del docente nel piè di pagina: nessuno · fasce gialle sulle schede: nessuna · schermate ferme >3 min: nessuna · titolo copertina 2/2 parole.
**ESITO: DA CORREGGERE per una sola voce** — `pause_mute: 53:30 (94,7 s)`: è la lettura dei compiti del prof. La voce Kore `COMPITI` (testo in `testi_voci.json` sul ramo voci-) non è ancora stata generata dalla master: le schermate dei compiti sono pronte, l'audio no. Appena arriva `COMPITI.wav` rigenero solo la coda (≈10 min). Per il controllo elastico del 23/11 12:50 è un difetto non bloccante (pausa muta).
Foglio fotogrammi e json allegati: `foglio_fotogrammi_*.jpg`, `controllo_rapido_*.json`.

## Non verificato
Pronuncia delle voci Kore non ascoltata a orecchio (solo controllo ASR; MB07 e MB26 incerte); tagli tra approfondimenti senza dissolvenza; foto di Saba leggermente morbida; sincronia misurata per correlazione sull'originale.

## DA CONFERMARE COL PROF
- Padre di Saba: «cristiano» nelle slide, «cattolico» nella mappa (restano come li dicono).
- «Ernesto»: la mappa dice 1975; le slide «scritto nel 1953 e pubblicato postumo».
- La mappa aggiunge fatti non nelle slide (1906 Firenze, 1908 libreria, 1909 Lina, 1955 clinica a Gorizia).

## Correzione 25/11 (urgente)
**1. Mappa (48:56–51:54, durata invariata 3305,37 s: timeline, scheda e .vtt restano validi).** Rifatta **una sola mappa intera** (niente più 5 schermate), con le stesse parole e la stessa struttura della mappa del prof (Umberto Saba → Vita / Pensiero / Opere → Poesie → 1921 Canzoniere; Prosa). Colori BES con legenda in alto a destra; scritte a **34 px** (misurate nel codice: 34 px in tutti i riquadri); costruita ramo per ramo con la voce Kore già in lezione, riquadro in giallo finché la voce lo legge (tempi presi dalle evidenziazioni del video precedente). Resta intera dopo l'ultimo ramo per 2,8 s (non 4: la durata non può cambiare senza rifare l'audio).
Ricodifica unica: x264 veryfast CRF 19, audio copiato senza toccarlo. Controllato il fotogramma a 50:25 e a 51:40: mappa completa.
Per far stare tutto a 34 px la mappa usa due colonne di foglie (il messaggio della master del 22/11 vietava colonne con testo piccolo: qui il testo non è piccolo). Il titolo è «Mappa · Umberto Saba», non la domanda del prof (non l'ho inventata).
**2. Riquadro del docente: DIFETTO TROVATO, NON CORRETTO.** Nelle slide con le card a tutta larghezza (voce del prof, card accese) il riquadro con la fascia gialla manca per lunghi tratti: circa 10:35–15:00, 21:23–26:43, 37:46–44:34 e nelle slide fino a 48:50 (dove è presente solo in 0:15–10:34, 15:09–21:22, 26:44–37:45, 44:35–46:10 circa). Controllo fatto con un campionamento a 1 fotogramma/s della fascia gialla; i tratti senza fascia che sono schede Kore (ripasso, titoli, quiz, mappa, glossario) sono normali. Per correggerlo serve il **video originale del prof**, che in questa chat non c'è: richiesto alla master.
## Controllo rapido (25/11)
ESITO: DA CORREGGERE per la stessa unica voce di prima: `pause_mute 53:30 (94,7 s)` = lettura dei compiti (voce Kore COMPITI non ancora generata dalla master). Nessun altro errore; foglio e json aggiornati.
## Non verificato
Voce della mappa non riascoltata; sincronia di ogni ramo con la voce affidata alle evidenziazioni del video precedente, non a una nuova trascrizione.

## Correzione 26/11 (solo mappa finale) — 26/11/2026, ore 09:17 UTC
**File nuovo: `Letteratura_Lez16_Parte1_1080p.mp4`** (a pezzi `.parte_00` e `.parte_01`, sha256 nel file `.sha256`; sostituisce quello del 25/11). Durata 3305,37 s e 99161 fotogrammi identici; audio identico (stesso md5 del flusso AAC, copiato senza toccarlo): timeline, scheda e `.vtt` restano validi.
- **Mappa rifatta in 2 schermate** (49:50–51:38 circa): «Mappa · 1 di 2» (Vita, Pensiero) e «Mappa · 2 di 2» (Opere: Poesie/1921 Canzoniere, Prosa). Stesse parole e struttura della mappa del prof, colori BES con legenda in alto a destra.
- Titolo in alto a sinistra intero, con margine di 80 px su tutti i lati; tutti i riquadri dentro lo schermo (controllo automatico sulle misure: nessuno fuori margine). **Scritte dei riquadri a 36 px** (centro e rami 34–36 px), frecce con punta nitida.
- Costruita ramo per ramo, riquadro acceso in giallo finché la voce lo legge; tempi presi dal video precedente. Ogni schermata resta intera ferma 4,0 s alla fine.
- Anteprime: `mappa_1di2.png`, `mappa_2di2.png`.
- Controllo rapido rifatto: foglio e json aggiornati. Unico errore: `pause_mute 53:30 (94,7 s)` = lettura dei compiti (voce COMPITI non ancora arrivata), già nota e fuori da questa correzione.
- **Non toccato:** tutto il resto del video. Il PDF delle mappe e la dispensa non sono stati aggiornati (non richiesto): mostrano ancora la mappa precedente; pagina 82/83 della mappa e glossario a pagina 87 (numeri 84–86 non usati).
- **Non verificato:** la sincronia di ogni riquadro con la voce è affidata ai tempi del video precedente (voce non riascoltata); «Opere» compare circa 1 s dopo la voce per tenere 4 s di mappa 1 ferma.

## Correzione 05/12 (messaggio master 05/12 18:13) — 05/12/2026, ore 23:51 (Italia)
**File nuovo: `Letteratura_Lez16_Parte1_1080p.mp4`** (a pezzi `.parte_00` e `.parte_01`, sha256 nel file `.sha256`: `906ae9a1…069a`; sostituisce quello del 26/11, commit 6a8be22, su cui ho lavorato). 99161 fotogrammi come prima, 1920×1080 30 fps, 175 MB, −16,6 LUFS, picco −1,4 dBTP.

**1) Riquadro del docente grigio e vuoto — corretto.**
- Causa: in 6 giunzioni del montaggio (codifica a gruppi) il fotogramma del webcam manca per 1–2 fotogrammi, e resta il segnaposto grigio. Il video prima e dopo è continuo (stessa posa).
- Scansione di **tutti i 99161 fotogrammi** del riquadro (412×309): 10 fotogrammi grigi in 6 punti, nei minuti del messaggio: 4:36,47 (1 fotogramma, n. 8294) · 9:03,13 (2, n. 16294–16295) · 19:35,90 (2, n. 35277–35278) · 28:57,43 (2, n. 52123–52124) · 31:10,77 (1, n. 56123) · 35:37,43 (2, n. 64123–64124). Non ce ne sono altri.
- Correzione: nel grigio ho rimesso il webcam del fotogramma vicino (prima per il primo, dopo per il secondo). Ricodificati solo 6 tratti da 8–17 s (x264 veryfast CRF 19, uguale all'originale); il resto del video è copiato senza ricodifica.
- Ricontrollo fotogramma per fotogramma sul file nuovo: **0 fotogrammi grigi**; cambiati esattamente i 10 fotogrammi e nessun altro nel riquadro.

**2) `trans.wav` ripetuto — corretto.** Trovati con correlazione sul suono del kit, con ampiezze e tempi misurati:
| punto | prima | ora |
|---|---|---|
| 48:53 [Q4] | 48:53,33 e 48:56,13 (a 2,8 s) | resta solo quello di 48:56,13 (stacco verso la mappa) |
| 49:42 | 49:42,37 e 49:44,17 | resta 49:44,17 |
| 50:20 | 50:20,17 e 50:21,97 | resta 50:21,97 |
| 50:49 | 50:49,27 e 50:51,07 | resta 50:51,07 |
| 51:27 | 51:27,10 e 51:28,90 | resta 51:28,90 |
| 51:52–51:53 | 51:51,57, 51:53,37 e 51:54,50 (tre) | resta solo 51:53,37 |
Il suono doppio è stato sottratto dall'audio con la sua ampiezza misurata; l'audio intorno è intatto (ricontrollato: dove c'era il primo suono ora c'è silenzio). Ho rifatto la codifica **dell'intero flusso audio** (AAC 192k, 48 kHz) e ho abbassato tutto di 0,3 dB, perché la ricodifica aveva portato il picco a −0,8 dBTP (oltre −1): ora −1,4.

**Scheda di pubblicazione:** `t_verifica` = 3199,333 s (inizio della scheda «Verifica finale», controllato sul fotogramma). Era già così e la durata non è cambiata: file invariato.

## Controllo rapido (05/12, 23:51)
ESITO: DA CORREGGERE, per due pause mute: **53:30 (94,7 s)** = lettura dei compiti, già nota e non in questo messaggio; **48:53 (2,9 s)** = **conseguenza della correzione 2**: tolto il primo suono del punto Q4, restano 2,9 s di silenzio tra il jingle del quiz e lo stacco (pausa non bloccante). Se la master preferisce, si può rimettere un suono diverso lì.

## Visti ma non toccati
- Il riquadro del docente manca ancora nelle slide con le card a tutta larghezza mentre il prof parla (per esempio 21:48, 24:06, 26:23, 37:52, 40:10, 42:27, 47:03 sul foglio dei fotogrammi): già segnalato il 25/11.
- Compiti: lettura muta (voce Kore COMPITI sul ramo voci-, non inserita: il messaggio di oggi non la chiede).
- Schede di ripasso, quiz, compiti e intro «Compiti» bianche: lasciate (blu e lampi li fa la master).
- Il PDF delle mappe e la dispensa mostrano ancora la mappa precedente.
- Picco audio del file del 26/11: −0,8 dBTP ricodificando; sistemato come scritto sopra.
