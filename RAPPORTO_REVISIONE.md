# RAPPORTO REVISIONE · Letteratura V · lez. 9 · Giovanni Pascoli (Parti 1 e 2) · v2

Base di partenza: il 1080p scaricato da Vimeo (ID 1252960864 per la Parte 1, 1252961848 per la Parte 2). Non esisteva il ramo `revisione-letteratura-V-lez09` e non ci sono le sorgenti del montaggio. Le correzioni sono interventi locali sul video finale, con ricodifica x264 veryfast CRF 19, AAC 192k 48 kHz, 1920×1080, 30 fps. L'audio e le parole del docente non sono stati toccati, tranne i tagli di silenzio descritti sotto.

## Correzioni 28/12 (solo BLOCCANTI)

### Parte 1
| Difetto | Esito |
|---|---|
| Pause mute oltre 5 s sulle mappe (51:07 con 6,2 s, 51:36 con 5,9 s; 52:08 con 4,9 s) | **Fatto.** Tolti 2,3 s, 2,0 s e 1,0 s di fotogrammi fermi e di silenzio, in tratti statici (fotogrammi identici, silenzio audio). Ora le pause sono 3,92 s, 3,95 s e 3,88 s (misura con silencedetect). Le parole del docente e le voci non sono toccate. |
| «Verifica finale» a fine Parte 1 senza test | **Verificato: era vero.** La scheda stava in una Parte non finale; le soste della pagina sono solo Q1–Q4. **Tolta** la scheda (era muta, con il jingle di transizione). Dopo «Fine della prima parte» il fotogramma sfuma in nero (0,5 s) e parte la sigla finale con l'avviso dei diritti. La verifica di sbarramento resta in fondo alla Parte 2. |
| Testo troppo piccolo nelle slide a 3 card («La visione del mondo e Il fanciullino», «I simboli e la poesia «pura»») e nella pagina T2 | **Fatto** per le slide p. 19 e p. 20 e per T2 (tutte le schermate dal minuto 23:08 al 34:14 della Parte 1, circa). Ridisegnate con le stesse parole, il corpo ora è 38 px (titolo 40 px) invece di circa 24 px. Il bordo giallo si accende agli stessi fotogrammi di prima, ricavati dal video originale. Pagina T2: testo vero in serif a 38 px, al posto dell'immagine sgranata, con i numeri di nota. Le schermate di T2 con la frase evidenziata erano già grandi e non sono toccate. La scritta «Lo stile di Pascoli» e le altre slide a 37 px di riga non erano da toccare. **Non fatto (non bloccante):** le card degli approfondimenti (14:29–16:43, 39:01–41:14, 47:56) e la tabella del glossario (corpo circa 26–29 px) restano come erano. |

### Parte 2
| Difetto | Esito |
|---|---|
| Le quattro schede «Ripasso» mostrano contenuti della Parte 1 con intestazione sbagliata | **Fatto senza voci nuove.** Ho confrontato l'audio di ciascuna scheda con le voci Kore già generate (correlazione dell'inviluppo): le quattro voci sono già S5, S6, S7, S8 (correlazione 1,00 / 0,98 / 0,94 / 0,95), cioè quelle giuste. Era sbagliato solo il testo sullo schermo. Ho rifatto le schede: «01 · X Agosto», «02 · L'assiuolo e Temporale», «03 · Novembre, Il lampo e Il gelsomino notturno», «04 · I Poemetti e le ultime raccolte». Ogni riga è una frase del testo della voce corrispondente e si accende all'inizio della frase (tempi presi dalle pause della voce; scarto stimato 0,2–0,6 s). Le dissolvenze di ingresso e uscita sono corrette fotogramma per fotogramma, per non lasciare in trasparenza il testo vecchio. Anni in cifre sullo schermo. **Nessun testo voce nuovo da generare: la master non deve fare nulla qui.** |
| Tre pause mute oltre 5 s sulle mappe dello spiegone (3:44, 4:14, 4:45) | **Fatto.** Tolti 2,2 s, 2,0 s e 1,7 s di fotogrammi statici e silenzio. Ora le pause sono 4,02 s, 3,95 s, 3,98 s. |
| Pagina «Il gelsomino notturno» illeggibile | **Fatto.** Rifatta in testo vero a due colonne, serif 34 px (prima circa 19 px), con numeri di verso e note. L'evidenziazione per strofa è alle stesse ore del video originale (6 strofe). Testo della poesia trascritto da me sul materiale visibile: la master lo ricontrolli (refusi possibili solo nei segni di nota). |

## Cosa cambia per le pagine (non toccate da me)
- **Parte 1:** durata nuova 3200,87 s (prima 3210,73). Le soste restano uguali, perché tutti i tagli sono dopo Q4: `soste_letteratura-V-lez09-p1.json`.
- **Parte 2:** durata nuova 3348,83 s (prima 3354,73). I tagli sono all'inizio (spiegone), perciò tutte le soste scalano di −5,9 s: `soste_letteratura-V-lez09-p2.json` (Q1 1169,33; Q2 2013,07; Q3 2910,83; Q4 3259,1; VF 3331,97). Ho controllato su fotogramma che le schede quiz e verifica comincino circa 2,2 s prima di questi tempi, come nella pagina originale.
- `CFG.dur` e `tappe.t` della pagina vanno aggiornati dalla master: i nuovi tempi sono in `timeline_ParteN_v2.json` e in `scheda_pubblicazione_ParteN_v2.json`.

## Controllo rapido (`controllo_rapido.py`)
- Parte 1: ESITO **DA CORREGGERE**, solo per pause mute oltre 2,5 s: 17:42 (2,9), 23:01 (2,9), 23:05 (2,6), 42:55 (2,9) sulle schede quiz e titolo; 50:11 (4,0), 51:07, 51:34, 52:03 (3,9) sulle mappe. Erano MIGLIORIE (2,5–5 s) e non sono state toccate, tranne le mappe portate sotto i 4 s. Nessun altro errore: LUFS −16,5, picco −1,9 dBTP, 1920×1080 30 fps, 181 MB, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, titolo in copertina 2/2.
- Parte 2: ESITO **DA CORREGGERE**, solo per pause mute: 0:26 (2,7), 3:44 (4,0), 4:11 (3,9), 4:41 (4,0), 19:29, 33:33, 48:31 (3,0), 48:35 (2,7), 54:19 (3,0), 55:31 (3,7), 55:40 (3,0), 55:44 (4,5). Sono MIGLIORIE non bloccanti. LUFS −16,1, picco −1,5 dBTP, 212 MB, niente nome del docente nel piè di pagina.
- Il foglio dei fotogrammi e il json di ciascuna Parte sono in questo ramo. Ho guardato il foglio della Parte 1 (a vista: schede blu a tutto schermo, nessuna fascia). Il foglio della Parte 2 è prodotto ma **non l'ho riguardato per intero**; ho guardato a mano i fotogrammi delle schede di ripasso e delle dissolvenze (`controllo_dissolvenze_P2_ripassi.png`).
- Un controllo con agente separato (§11) **non è stato fatto**: l'ho svolto io stesso.

## Non fatto / non verificato
- **Parte 2, fine video** (MIGLIORIA nell'elenco, ma i compiti mancanti sono bloccanti nel §12): dopo «Verifica finale» e «Ora tocca a te» non c'è la sigla finale, i 4 compiti non si vedono né si leggono nel video; c'è solo la scheda «Compiti». **Non l'ho corretto**, perché la nota di controllo lo classifica MIGLIORIA. Servono la voce `COMPITI` (la voce `COMPITI.wav` non risulta nei wav del ramo voci: va generata dalla master) e la sigla finale; decida la master.
- MIGLIORIE non fatte: pause 2,5–5 s residue, ordine dell'apertura Parte 1, mappa del docente divisa in tre mappe (non confrontata con l'originale del docente), titolo «MAPPA DEL PROFESSORE», legenda piccola, titolo doppio a 21:10 (P1).
- Non verificati (come nel controllo): tagli a metà frase, sincronismo labiale, timbro, pronuncia delle voci Kore (Myricae, Canti di Castelvecchio), risoluzione delle fotografie.
- Sottotitoli `.vtt`: sono i sottotitoli della pagina (CUES) con i tempi spostati per i tagli; **non rigenerati** con `sub_finale.py` (mancano le sorgenti). Possono contenere gli errori della trascrizione automatica (ad esempio «Carlata la nostra passeggiata»).
- `timeline_ParteN_v2.json` e `scheda_pubblicazione_ParteN_v2.json` sono ricostruiti dalle tappe e dalle soste della pagina (nessuna timeline originale disponibile), con la durata misurata sul video finale.
- `compiti.json`: non pertinente (Parte 1 non finale; per Parte 2 la pagina ha già `CT.ap`).
- Dispensa e PDF delle mappe: non toccati.
- Le diciture «Pagina N» nelle schede di ripasso della Parte 2 vengono dal video originale e non sono state cambiate.

## Come è stato fatto (per la master)
Ricodifica con filtro overlay (immagini renderizzate con i caratteri del kit) e tagli per fotogrammi esatti (audio e video con gli stessi fotogrammi). Fotogrammi: Parte 1 = 96026 (= 96322 − 296), Parte 2 = 100465 (= 100642 − 177); durata audio = durata video. Pezzi da 90 MB con `.sha256` (pezzi e file intero): ricomporre con `cat NOME.mp4.parte_* > NOME.mp4`.
