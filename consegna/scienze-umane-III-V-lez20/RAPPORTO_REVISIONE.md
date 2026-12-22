# RAPPORTO REVISIONE · Scienze umane · «La ricerca: concetti e problemi» · Parte 1 (unica)
Tag `scienze-umane-III-V-lez20` · Prof. Mazzotti · lezione nuova (nessun lavoro precedente riusato).

## Misure sul file finale `Scienze_umane_Lez20_Parte1_1080p.mp4`
- 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, **194 MB**, durata **36:15** (2175,04 s = 65 251 fotogrammi). Una sola Parte (sotto i 50 minuti: solo materiale del prof, non allungata).
- Volume **−16,7 LUFS**, picco **−1,6 dBTP**.
- `controllo_rapido.py`: **ESITO OK** (nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min, titolo copertina 3/3 parole). Foglio dei fotogrammi guardato a occhio (rifatto dopo la correzione A2): fondo bianco, schede blu a tutto schermo, card intere a 40 px, riquadro 4:3 con fascia gialla, mappe con legenda, pagine progressive coerenti.
- `controllo_jingle.py`: scatto quiz a +0,5 s, scarti Q1 −0,002 · Q2 +0,004 · Q3 −0,009 · Q4 +0,001 s (OK, < 0,05).
- Sincronia labbra/voce: ritardo audio misurato per correlazione con l'originale in 8 punti, da 0,000 a 0,037 s (≤ 0,04); compensata la latenza del filtro (0,029 s).
- Timbro: rapporto energia > 4 kHz / > 100 Hz = −15,7 / −15,6 / −16,6 dB nel finale contro −15,5 / −15,2 / −16,2 nell'originale (entro −9…−20, scarto ≤ 0,5 dB). Filtro dei bassi 80 Hz + riduzione leggera del rumore (afftdn nr 6) + limitatore; guadagno +7,7 dB (D0 +10,3 dB).

## Struttura (timeline_Parte1.json)
Sigla (15 s, quella della master, abbassata di 6 dB: aveva picco +4 dBTP) → copertina animata con benvenuto Kore → introduzione del prof sulla copertina (**2:38**, < 3 min) → slide argomenti (Kore) → per ognuno dei 4 argomenti: titolo (jingle) · prof con slide · approfondimento animato (Kore) · mappa/e del prof · pillola (jingle) · quiz 5 domande → glossario → ripasso finale → mappa finale («I DATI») → verifica (test Excel del prof, 10 domande, 80%) → sigla finale con avviso diritti → intro «Compiti» → compiti letti da Kore. `t_verifica` = 2065,6 s, `t_compiti` = 2080,5 s.
Argomenti: 1 La natura della ricerca e il senso comune · 2 Che cosa significa fare ricerca · 3 Caratteri, scale e metodi di rilevazione (mappe 5 e 6) · 4 Statistica e validità (mappa 4). Mappa 1 e 2 negli argomenti 1 e 2; la mappa 3 è la mappa finale.

## Tagli del prof (fine di ogni pezzo)
| Pezzo | Sorgente | Inizio (prime parole) | Fine (min:s nel video) | Ultime 8 parole | Frase finita |
|---|---|---|---|---|---|
| D0 | 0.8–159.2 s | Buongiorno e benvenuti alla lezione La | 2:52 | perché tanto sotto gli occhi di tutti. Attenzione. | sì |
| D1 | 160.0–483.6 s | Storicamente, un'idea altrettanto semplificata si ritrova | 8:46 | aspettative e teorie preesistenti nella mente del ricercatore. | sì |
| D2 | 485.1–728.5 s | Bene, che cosa significa però fare | 14:56 | attraverso il riscontro con i dati della realtà. | sì |
| D3 | 732.4–1079.8 s | i caratteri appunto e la scala | 22:48 | appunto. è meglio l'osservazione partecipante direttamente sul campo. | sì |
| D4 | 1082.2–1366.5 s | e quindi la statistica. Allora. Dicevo | 30:19 | carpito. è scientificamente rilevante e corretto oppure no. | sì |

Tagli interni: tolti solo «Um», «Mm», «Okay», «Quay» e pause > 2,5 s (accorciate a circa 1 s); i tagli cadono nelle pause. Le parole del prof non sono toccate. Il prof ripete la lezione («riavvolgiamo il nastro»): per non mostrare la stessa slide due volte («già visto») la prima esposizione ha schermate «Anteprima» di parole chiave che si accendono con la sua voce, e le slide a card compaiono quando rilegge. Nessun taglio dell'esposizione, nemmeno delle ripetizioni (decisione di Sara se accorciare).

## Materiale e correzioni
- Slide: card intere, max 3 per slide, 40 px, «Pagina N» e materia nel piè di pagina. Slide 3 divisa in due (4 card), slide 7 e 9 divise in due (testo lungo).
- **Refusi corretti nelle nostre slide:** «Ostacoli del metodo sperimentali» → «sperimentale». Nei sottotitoli corretti i nomi storpiati dalla trascrizione automatica: Dilthey, Windelband, Skłodowska Curie, Jocelyn Bell Burnell, Feyerabend, Émile Durkheim, «areogrammi», «canne d'organo».
- **Da ricontrollare dalla master:** il prof dice «Maria Skłodowska [Curie]» e «Paul Feyerabend» (trascrizione incerta, ascoltato solo tramite trascrizione), «dichiarazione di Lisbona», «33%» e «15%» (riportati come dice lui). «Areogrammi» (come scrive il prof; la forma comune è anche «aerogrammi»).
- Mappe: le 6 del prof, ridisegnate in vettoriale, colori BES con legenda, ramo per ramo con la voce, mappa intera ferma 4 s. **La mappa 6 non ha titolo-domanda nel PDF del prof: ho scritto «Quali sono gli altri strumenti di ricerca?»** con parole sue (da confermare).
- Quiz: 20 domande scritte da me dal materiale del prof (approvazione delegata alla master): `quiz_argomenti.json`. Verifica: le 10 domande dell'Excel del prof, senza modifiche (`verifica.json`). Compiti: `compiti.json` (4), letti da Kore con le parole del prof, senza nome.
- Approfondimenti (A1–A4): solo da fatti detti dal prof (nessuna immagine di repertorio, tutto vettoriale). Nel testo dell'A2 ho scritto «DNA, cioè acido desossiribonucleico» per rispiegare la sigla (la spiegazione per esteso non è nelle parole del prof).
- Dispensa A4 (`Dispensa_…pdf`, 42 pagine, testo invisibile) e PDF mappe (`Mappe_…pdf`, 7 pagine, copertina con «MAPPE»): copertina solo materia e titolo.
- Sottotitoli `.vtt`: prof dalla sua trascrizione (corretta), voci Kore dal testo con tempi proporzionali alle frasi.

## Cosa NON è stato verificato / limiti
- Le voci Kore non sono state riascoltate da me (controllate dalla master); verificate solo le trascrizioni per i tempi.
- Il riquadro del prof viene da un video di 1092×614: il volto è ritagliato 4:3 da un riquadro di 180×135 px e ingrandito 2,3× (lanczos + nitidezza leggera): resta morbido. Immagine di bassa risoluzione all'origine, non migliorabile.
- Sincronia misurata solo in 8 punti, non su ogni taglio. Fine dei pezzi controllata su trascrizione automatica (errori di trascrizione possibili sui nomi).
- Sottotitoli delle voci Kore con tempi approssimati.
- Il quiz e la verifica interattivi dipendono dal lettore (schede nel video: 4 s con jingle). Il controllo separato del §11 è stato fatto da un agente che non ha montato la lezione (sul foglio e sui json, senza video).

## Controllo separato (agente) · esito e seguito
Nessun difetto bloccante. Minori: (1) rapporto incompleto → completato; (2) titolo della scheda con «· Parte 1» → tolto; (3) D3 e D4 iniziano in minuscolo: sono l'inizio reale della frase del prof dopo una pausa (la frase del titolo di slide «…i caratteri appunto e la scala di misurazione» e «e quindi la statistica»), non tagli a metà frase del discorso; (4) numeri di pagina: crescono nell'ordine delle slide (4,7 poi 8…), uguali a quelli della dispensa; (5) sigla DNA: ora spiegata anche sullo schermo (approfondimento A2 e risposta del quiz) → video ricodificato, controllo rapido e jingle rifatti con ESITO OK; (6) «areogramma» come scrive il prof, da decidere alla master; (7) scarto dello scatto quiz: misurato ≤ 0,009 s.
