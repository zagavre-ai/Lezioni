# RAPPORTO DI REVISIONE · Scienze umane · «Il mondo del lavoro e le sue trasformazioni» · Parte 1 (unica)

Stato: REVISIONATA. Video 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz. Durata 43.33 min, 272 MB. Lezione più corta di 50 minuti con il solo materiale del prof: non allungata.

## Misure (controllo_rapido.py, arrivato in fondo: ESITO OK)
- Volume -16.2 LUFS, picco -1.4 dBTP. Pause mute oltre 2,5 s: nessuna. Nome del docente nel piè di pagina: nessuno. Schede con fasce: nessuna. Schermate ferme oltre 3 minuti: nessuna. Titolo in copertina 5/5 parole.
- Jingle Quiz (controllo_jingle.py): scarto +0,005 s su Q1–Q4, OK.
- Timbro (acuti sopra 4 kHz meno volume sopra 100 Hz): originale −16,4 dB, finale −16,8 dB (misura su 120 s di parlato), dentro −9/−20.
- Fotogrammi e durata misurati dal programma sul file finale; timeline e scheda rifatte sul video finale; .vtt fatto sul video finale (693 cue) con i nomi corretti (Marx, Ricardo, Garraty, Eurostat, plusvalore, quaternario, Welfare State).

## Pezzi (minuto di inizio, durata)
| Pezzo | Inizio (min) | Durata (s) |
|---|---|---|
| SIGLA | 0.00 | 15.0 |
| COPERTINA | 0.25 | 9.2 |
| INTRO_PROF | 0.40 | 73.3 |
| ARGOMENTI | 1.62 | 31.9 |
| T1 | 2.16 | 4.2 |
| APPROF1 | 7.80 | 60.5 |
| MAPPA1 | 8.81 | 26.4 |
| RIPASSO1 | 9.25 | 31.5 |
| Q1 | 9.77 | 4.2 |
| T2 | 9.84 | 4.2 |
| APPROF2 | 16.03 | 65.4 |
| MAPPA2 | 17.12 | 33.2 |
| RIPASSO2 | 17.67 | 29.2 |
| Q2 | 18.16 | 4.2 |
| T3 | 18.23 | 4.2 |
| APPROF3 | 26.52 | 60.8 |
| MAPPA3 | 27.54 | 31.5 |
| RIPASSO3 | 28.06 | 35.6 |
| Q3 | 28.65 | 4.2 |
| T4 | 28.72 | 4.2 |
| APPROF4 | 37.74 | 57.0 |
| MAPPA4 | 38.69 | 29.6 |
| RIPASSO4 | 39.18 | 26.9 |
| Q4 | 39.63 | 4.2 |
| GLOSSARIO | 39.70 | 70.6 |
| RIPASSO_FINALE | 40.88 | 35.0 |
| MAPPA_FINALE | 41.46 | 16.2 |
| VERIFICA | 41.73 | 4.0 |
| SIGLA_FINALE | 41.80 | 5.0 |
| INTRO_COMPITI | 41.88 | 3.5 |
| COMPITI | 41.94 | 83.6 |

## Tagli del prof (fine di ogni pezzo)
| Pezzo | Inizio (min) | Fine (min) | Ultime parole (trascrizione) | Frase finita |
|---|---|---|---|---|
| INTRO_PROF | 0.40 | 1.62 | «…che definisce profondamente l'essere umano.» (inizia: «Buongiorno e benvenuti alla lezione Il…») | sì |
| PROF1 | 2.23 | 7.80 | «…e una massa di lavoratori sempre più poveri e alienati.» (inizia: «Secondo Karl Marx è proprio l'attività…») | sì |
| PROF2 | 9.91 | 16.03 | «…amministrazione. (trascrizione automatica: «administración»; il prof dice «pubblica amministrazione»)» (inizia: «Lavoro salariato nel XX secolo, smentite…») | sì |
| PROF3 | 18.30 | 26.52 | «…e forme di integrazione del reddito come la cassa integrazione.» (inizia: «Mercato del lavoro, leggi del mercato.…») | sì |
| PROF4 | 28.79 | 37.74 | «…imprese riconducibili attraverso il potenziamento dell'orientamento scolastico e della formazione.» (inizia: «Questione di genere, certamente, è importante…») | sì |

Pause oltre 2,5 s accorciate a circa 1 s (solo tra frasi); nessun'altra parola tolta. Dissolvenze 0,35 s in coda e in testa a ogni pezzo.

## Come è fatta
- Slide: card intere dalle slide del prof, al massimo 3 per slide (le slide lunghe sono divise in più schermate), 40 px, card in corso con bordo giallo e pallino, parole chiave a destra (max 5).
- Riquadro 4:3 (412×309 a x=1428, y=148), fascia gialla «Giorgio Mazzotti · PROF. DI SCIENZE UMANE». Nei primi 44,6 s della sorgente la webcam stava in un'altra posizione (poi il prof si sposta): il ritaglio segue lo spostamento.
- Mappe: le 4 del prof ridisegnate in vettoriale, ramo per ramo con la voce, colori BES con legenda; nel PDF delle mappe le stesse. Ogni mappa resta intera circa 4 s (ultimo riquadro acceso in giallo, poi mappa ferma 1–1,6 s) per non superare 2,5 s di silenzio.
- Quiz: 4 quiz da 5 domande (quiz_argomenti.json), scritte da me solo dalle slide: **da approvare dalla master**. Verifica: le 10 domande dell'Excel del prof (verifica_finale.json, soglia 80%). Compiti: 4 dal PDF del prof (compiti.json), letti dalla voce Kore; sullo schermo il testo del prof, la voce legge una versione senza parentesi.
- Glossario: 12 termini in 3 schermate. Ripasso finale, mappa finale (le 4 mappe intere), sigla finale con avviso dei diritti, intro «Compiti».
- Sigla: quella pronta della master (Sigla_Scienze_umane_15s).
- Voci Kore: 19, generate e trascritte dalla master (somiglianza 0,927–1,0; bordi 0,0). Non ho riascoltato le pronunce dei nomi stranieri: ci si affida al controllo della master.

## Anomalie e refusi (da ricontrollare)
- Nella mappa del prof: «le legge della domanda e dell'offerta» → scritto «la legge».
- Il prof a 1002 s legge «Tasso di disoccupazione» per il tasso di occupazione (la slide dice giusto); montato com'è detto, le slide mostrano il testo corretto.
- Il prof dice «Karl Mark», «Davide Riccardo», «Garity», «quaternale», «datistat»: corretti nelle slide e nei sottotitoli.
- Il prof, tra 1171 e 1235 s, torna dalla slide Keynes a quella delle interpretazioni e poi di nuovo a Keynes: le slide seguono ciò che dice.
- «IA» nella mappa 2: aggiunto sotto il riquadro «IA = intelligenza artificiale»; «STEM»: spiegato nelle parole chiave. «turn over» lasciato come nel testo del prof.
- Nelle slide del prof «Welfare State» e «Eurostat» come scritti.

## Limiti dichiarati (cosa NON è stato verificato o è fuori misura)
- Scheda Quiz 4,2 s e Verifica 4,0 s (invece di 5 s): il jingle dura 1,7 s e oltre 2,5 s di silenzio il controllo respinge.
- Approfondimenti: 57–65 s (il secondo 65 s, oltre i 60); un solo approfondimento per argomento.
- Sincronia labbra/voce: audio e video vengono dallo stesso file e dagli stessi istanti, ma lo scarto numerico (0,04 s) non è stato misurato.
- Nell'intro a 44,4–44,9 s la webcam sorgente scorre da una posizione all'altra: c'è circa mezzo secondo con un'inquadratura intermedia nel riquadro.
- Il riquadro del prof è ingrandito da circa 184×138 px sorgente: resta un po' morbido (migliorato con nitidezza leggera).
- Controllo dell'agente separato (sul foglio, sul json e sui file): nessun difetto certo; ha segnalato che la tabella dei tagli aveva gli orari di una versione precedente (corretta) e che sigla finale, verifica e schede blu non si vedono sul foglio (controllate sulla timeline: presenti; sigla finale e jingle verificati dal controllo rapido).
