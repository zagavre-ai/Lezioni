# RAPPORTO DI REVISIONE · Storia dell'arte V · «Italia: dal Divisionismo al Futurismo» · Parte 1 (unica)

Tag `storia-arte-V-lez09` · ramo `revisione-storia-arte-V-lez09` · rifacimento con il modello approvato (pipeline della lez14 di Storia dell'arte V). Riusati solo trascrizione, quiz, testi e voci Kore già presenti sul ramo `voci-`.

## Misure sul video finale
| Misura | Valore |
|---|---|
| File | `StoriaArte_Lez9_Parte1_1080p.mp4`, 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz |
| Durata | 63,31 min (3798,8 s) = una sola Parte (sotto i 65 min) |
| Fotogrammi | 113964 = 3798,8 s × 30 ✓ |
| Peso | 316 MB (sotto i 400), pezzi da 90 MB + `sha256_Parte1.txt`; sha256 del file intero in `sha256_video_intero.txt` |
| Volume | −16,0 LUFS, picco −1,3 dBTP |
| controllo_rapido.py | **ESITO OK**: pause mute nessuna, nome docente nel piè di pagina nessuno, schede con fasce nessuna, schermate ferme oltre 3 min nessuna, titolo in copertina 4/4 parole |
| Scatto jingle quiz | Q1–Q5: scarto da +0,002 a +0,005 s (controllo_jingle.py, 5/5 OK) |
| Pause del docente | nessuna oltre 2,3 s nell'originale (silencedetect −40 dB): non è stato accorciato nulla |
| Timbro voce docente | acuti >4 kHz rispetto a >100 Hz: originale −15,6 dB, pulita −13,6 dB (limite −9/−20 ✓) |

Consegnati: video a pezzi, `.vtt` (fatto sul video finale con i termini corretti), `timeline_Parte1.json` e `scheda_pubblicazione_Parte1.json` rigenerati sul video finale, `quiz_argomenti.json`, `verifica_finale.json` (10 domande dal suo Excel), `compiti.json`, foglio dei fotogrammi + json del controllo rapido, dispensa A4 e PDF delle mappe (testo invisibile), script del montaggio in `montaggio/`.

## Struttura
Sigla Storia dell'arte (15 s) → copertina con titolo esatto + introduzione del docente (0:24–1:31, sotto i 3 min) → slide degli argomenti → 4 argomenti (titolo con jingle, docente 4:3 con fascia gialla, approfondimento animato Kore, mappa dopo gli argomenti 1 e 2, pillola con jingle `repaso`, quiz da 5 domande) → glossario (11 termini) → ripasso finale → mappa finale (le due mappe) → verifica di sbarramento 80% → sigla finale con avviso diritti → intro «Compiti» con jingle → compiti letti dalla voce Kore, uno alla volta con bordo giallo, con la riga finale «Svolgi i compiti qui sotto e premi Consegna…». Transizione `trans.wav` + dissolvenza (9 fotogrammi) a ogni cambio di pezzo.

Argomenti: 1 L'Italia del primo Novecento e il Divisionismo · 2 La nascita del Futurismo · 3 Umberto Boccioni e Giacomo Balla: il movimento nella pittura e nella scultura · 4 Il Secondo Futurismo e la Città Nuova di Antonio Sant'Elia. L'argomento 3 ha due approfondimenti animati.

## Tabella dei tagli del docente (inizio e fine di ogni pezzo)
Il testo è quello della trascrizione automatica (può contenere errori di riconoscimento: non sono parole del docente cambiate). Tutti i pezzi cominciano e finiscono su frase intera; i tagli sono nelle pause, 0,15 s prima della frase seguente.

| Pezzo | Inizio (minuto) | Prime parole | Fine (minuto) | Ultime 6–8 parole | Frase finita |
|---|---|---|---|---|---|
| D0 | 0:24 | Buongiorno e benvenuti alla lezione sul… | 1:31 | …dire Va bene, vediamone quindi le caratteristiche fondamentali. | sì |
| DT1 | 2:04 | In generale, presentiamo il contesto storico… | 19:15 | …I paraghi che fanno un ritorno sono qui. | sì |
| DT2 | 21:53 | E allora dobbiamo parlare quindi di… | 26:46 | …e contrastanti accentuano la violenza cinetica. del movimento. | sì |
| DT3 | 29:35 | Umberto Boccioni… | 42:25 | …scattanti che proiettano la figura verso il futuro. | sì |
| DT3b | 43:16 | Ecco, ricordiamo anche che...… | 47:35 | …dello spostamento simultaneo nello spazio. Comunica proprio questo. | sì |
| DT4 | 49:10 | Bene, gli altri protagonisti e il… | 57:52 | …su quel mondo piuttosto che lo stile floreale. | sì |

## Immagini e fonti
- **Wikimedia Commons è irraggiungibile dalla rete di questa chat (403).** Nessuna opera è stata scaricata. Alla master è stato chiesto con `--serve_master` l'elenco di 16 opere a 1920 px. Il ramo `opere-storia-arte-V` non contiene ancora la cartella di questa lezione: **le immagini del video sono quelle delle slide del docente, estratte con `pdfimages -all`, ritagliate, ripulite (riduzione del rumore) e ingrandite 1,5–3× con filtro Lanczos e nitidezza leggera, senza cambiare le opere**. Se la master le consegna, si sostituiscono solo le immagini (nessun rimontaggio completo).
- Risoluzione d'origine (px) → dopo il miglioramento: Il Quarto Stato 800×432 → 1400×756; Lo specchio della vita 682×299 → 1400×613; La giornata dell'operaio 862×625 → 1400×1015; La città che sale 903×600 → 1400×930; Materia 480×735 → 914×1400; Forme uniche della continuità nello spazio 353×460 → 1059×1380; Bambina che corre sul balcone 515×521 → 1383×1400; Gerardo Dottori 487×569 → 1198×1400; Sant'Elia 451×686 → 920×1400; Russolo 382×297 → 1146×891; Gli addii (due versioni) 555×407 e 540×390; Quelli che vanno 385×282 e 363×267; Quelli che restano 388×280 e 364×267.
- **Le immagini piccole (Forme uniche, Russolo, Quelli che vanno/restano, Gli addii) restano di qualità limitata anche dopo il miglioramento: da sostituire quando la master le procura.** (Difetto non bloccante.)
- Webcam del docente: originale 245×137 px nel video da 1092×614; riquadro 4:3 (183×137 ritagliato, ingrandito a 412×310 con Lanczos e nitidezza leggera), colore leggermente corretto, senza sfocature. La webcam cambia posizione nel video originale (3 posizioni): seguita fotogramma per fotogramma.

## Mappe
Ridisegnate in vettoriale, colori BES con legenda in alto a destra, scritte ≥ 34 px, costruite ramo per ramo con la voce MAPPA_1 / MAPPA_2, riquadro acceso in giallo, mappa intera ferma 4 s; mappa finale = le due mappe in fila. **Le mappe del docente non hanno una domanda come titolo: ho scritto «Che cos'è il Divisionismo?» e «Che cos'è il Futurismo italiano?» con le parole delle sue mappe (da ricontrollare).** Le piccole foto/dipinti inseriti nelle sue mappe non sono riprodotti (i dipinti compaiono nelle slide). PDF delle mappe: copertina con «MAPPE», materia e titolo.

## Anomalie del materiale del docente (riportate come le dice lui)
- A voce dice «Giacomo Dottori»; nelle slide e nell'Excel è **Gerardo** Dottori: nelle nostre slide e sottotitoli «Gerardo Dottori».
- A voce «marchio Campana»; la slide dice Campari (nelle nostre slide Campari).
- A voce «Mowbridge»; il nome corretto è Muybridge (corretto nelle nostre slide e nei sottotitoli).
- Il Manifesto del Futurismo è detto pubblicato sulla «rivista parigina Le Figaro»: Le Figaro è un quotidiano; slide ed Excel dicono «giornale». Nella card è riportato come lo dice lui; la voce Kore dice «quotidiano parigino».
- Excel domanda 5: «Lacerba fondata nel 1913»: riportato come nel suo file.
- Compiti, testo 3: la parola «scultoree» (forse «scultoree/scultoriche») è nel suo PDF e resta com'è: da ricontrollare dalla master.
- La slide parla di Lampada ad arco; a voce non ne parla: non inserita come spiegazione.
- Data di «Bambina che corre sul balcone»: la slide dice 1912 (la trascrizione automatica dava un numero diverso): usato 1912.
- Una battuta a voce sulla moneta da 20 centesimi: non usata.

## Voci Kore
Voci esistenti sul ramo `voci-`: BENVENUTO, ARGOMENTI, APPROF_1…4 + APPROF_3B, PILLOLA_1…4, MAPPA_1, MAPPA_2, MAPPA_FINALE, QUIZ, GLOSSARIO, RIPASSO_FINALE, VERIFICA, COMPITI. Nessun nome del docente nelle voci o nelle animazioni (solo nella fascia gialla).
- **BENVENUTO dice «Il Futurismo» invece del titolo esatto.** Chiesta alla master la voce nuova `BENVENUTO_R2` («Benvenuto alla videolezione: Italia, dal Divisionismo al Futurismo.»), testo sul ramo `voci-`. Il video usa provvisoriamente BENVENUTO; il montaggio sostituisce da solo la voce se `vox/BENVENUTO_R2.wav` esiste (cambia solo la copertina e riconsegna rapida).
- ESITI della master del 23/11: BENVENUTO «da controllare», MAPPA_2 «durata fuori misura»: le voci sono allineate alle frasi con la trascrizione e i tempi delle card seguono la voce; il controllo parola per parola completo delle voci **non è stato rifatto**.

## Cosa NON è stato verificato (o non finito)
- Scarto labbra/voce 0,04 s: il video del docente è tagliato e rimontato con le stesse posizioni di fotogramma e di campione, ma **non ho misurato lo scarto con uno strumento**.
- Ascolto dei nomi stranieri nelle voci Kore: non fatto da me.
- Bordi delle voci (<0,03 negli ultimi 50 ms): non misurati di nuovo in questa consegna.
- Verifica fatta guardando il foglio dei 24 fotogrammi e alcuni fotogrammi mirati; controllo del testo della dispensa con strato invisibile: pagine e copertina controllate a campione.
- Quiz: le domande (4×5) sono scritte da me sul parlato del docente, **da approvare dalla master**.
- Refusi corretti nelle nostre slide: Pellizza, Sant'Elia, Muybridge, Campari, Gerardo Dottori.

## Difetti trovati e corretti in lavorazione
Card troppo alte per il testo (stima larghezza), titolo del ripasso tagliato, compiti con riga finale sovrapposta al piè di pagina, mappa 1 e 2 con riquadri fuori pagina e freccia che attraversava un riquadro, bug SVG che nascondeva frecce: tutti corretti e ricontrollati nel video finale.

## Note del controllo separato
- Agente separato (sul foglio, sui json e sul rapporto): nessun difetto bloccante. Riserve già dichiarate sopra (copertina con BENVENUTO provvisoria, immagini piccole, controlli non fatti).
- Il foglio dei 24 fotogrammi si ferma a 61:59: le schede Q1–Q5, la sigla finale, «Compiti» e i compiti con bordo giallo sono stati guardati da me su fotogrammi mirati (non consegnati); i jingle dei quiz sono misurati (scarto ≤ 0,005 s).
- Tabella tagli, DT2: la coda «violenza cinetica. del movimento.» è un doppione della trascrizione automatica; da riascoltare. «I paraghi che fanno un ritorno sono qui» (DT1) è un errore di trascrizione, non una parola cambiata.
- La didascalia sotto «Forme uniche della continuità nello spazio» è piccola (immagine d'origine piccola).
