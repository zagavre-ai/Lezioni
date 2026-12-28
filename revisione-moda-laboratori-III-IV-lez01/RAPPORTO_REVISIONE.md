# RAPPORTO REVISIONE · Laboratori tecnologici ed esercitazioni · «Modellistica»

Tag `moda-laboratori-III-IV-lez01` · rifatto da zero nel modello Gonna (15-17/12). Riusati solo: trascrizione (rifatta), voci Kore buone (190), quiz. Materia in fascia, piè di pagina e copertina: **«Laboratori tecnologici ed esercitazioni»** (deciso dalla master il 17/12; il PDF della prof dice «Laboratori tecnologici - Tecnico Sistema Moda»).

## 1. Misure (sul video finale)
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | 43.01 min (2580,7 s) | 36.98 min (2218,7 s) |
| Fotogrammi | 77421 (= 2580,7 × 30) | 66561 (= 2218,7 × 30) |
| Peso | 125 MB | 107 MB |
| Volume | -16.5 LUFS | -16.6 LUFS |
| Picco | -2.1 dBFS | -1.3 dBFS |
| controllo_rapido.py | **ESITO OK** | **ESITO OK** |
| Scatto jingle quiz | 6 schede, scarto +0,010 s | 3 schede, scarto +0,010 s |

1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz. Il picco è il «Peak» di ebur128, non una misura true-peak separata.
Parti: la lezione è di 80 minuti (voce della prof 65 min + inserti): oltre i 65 si divide, a fine argomento 6. Ogni Parte è sotto i 50 minuti perché non si allunga (CLAUDE.md §3.6). La Parte 2 si apre con lo spiegone della Parte 1 (testo Kore, solo schede di testo: nella lezione non ci sono immagini né mappe da riusare).

## 2. Pezzi (minuto d'inizio e durata, s)
Parte 1
| Pezzo | Inizio (min) | Durata |
|---|---|---|
| SIG | 0.00 | 15.0 |
| COV | 0.25 | 18.4 |
| COVprof | 0.56 | 25.3 |
| T1 | 0.98 | 3.0 |
| D1 | 1.03 | 323.0 |
| AN1 | 6.41 | 22.3 |
| P1 | 6.78 | 17.2 |
| SC1 | 7.07 | 29.2 |
| Q1 | 7.56 | 3.0 |
| T2 | 7.61 | 3.0 |
| D2 | 7.66 | 277.6 |
| AN2 | 12.29 | 19.1 |
| P2 | 12.60 | 12.4 |
| SC2 | 12.81 | 29.7 |
| Q2 | 13.31 | 3.0 |
| T3 | 13.36 | 3.0 |
| D3 | 13.41 | 287.8 |
| AN3 | 18.20 | 21.4 |
| P3 | 18.56 | 13.0 |
| SC3 | 18.77 | 34.2 |
| Q3 | 19.35 | 3.0 |
| T4 | 19.39 | 3.0 |
| D4 | 19.45 | 344.4 |
| AN4 | 25.18 | 21.3 |
| P4 | 25.54 | 12.2 |
| SC4 | 25.74 | 34.4 |
| Q4 | 26.32 | 3.0 |
| T5 | 26.37 | 3.0 |
| D5 | 26.42 | 295.7 |
| AN5 | 31.34 | 17.0 |
| P5 | 31.63 | 14.4 |
| SC5 | 31.87 | 30.4 |
| Q5 | 32.37 | 3.0 |
| T6 | 32.42 | 3.0 |
| D6 | 32.47 | 550.2 |
| AN6 | 41.64 | 22.2 |
| P6 | 42.01 | 16.6 |
| SC6 | 42.29 | 35.3 |
| Q6 | 42.88 | 3.0 |
| SIGF | 42.93 | 5.0 |

Parte 2
| Pezzo | Inizio (min) | Durata |
|---|---|---|
| SIG | 0.00 | 15.0 |
| COV | 0.25 | 17.5 |
| RCP | 0.54 | 48.7 |
| T7 | 1.35 | 3.0 |
| D7 | 1.40 | 603.9 |
| AN7 | 11.47 | 22.2 |
| P7 | 11.84 | 16.2 |
| SC7 | 12.11 | 29.7 |
| Q7 | 12.60 | 3.0 |
| T8 | 12.65 | 3.0 |
| D8 | 12.70 | 429.8 |
| AN8 | 19.87 | 18.4 |
| P8 | 20.17 | 13.8 |
| SC8 | 20.40 | 36.1 |
| Q8 | 21.01 | 3.0 |
| T9 | 21.06 | 3.0 |
| D9 | 21.11 | 763.1 |
| AN9 | 33.82 | 17.9 |
| P9 | 34.12 | 13.5 |
| SC9 | 34.35 | 39.6 |
| Q9 | 35.01 | 3.0 |
| GLO | 35.06 | 54.8 |
| RIE | 35.97 | 38.5 |
| VER | 36.61 | 11.2 |
| FIN1 | 36.80 | 5.8 |
| SIGF | 36.89 | 5.0 |

COV = copertina con voce di benvenuto; COVprof = introduzione della prof sulla copertina (25 s; il tondo compare quando comincia a parlare); T = titolo; D = prof con card; AN = approfondimento; P/SC = pillola e schema di ripasso; Q = quiz (5 domande, soglia 80%, domande in `quiz_argomenti.json`); RCP = spiegone; GLO = glossario; RIE = ripasso finale; VER = verifica di sbarramento (10 domande dal test Excel della prof, `verifica_finale.json`, soglia 80%); FIN1 = chiusura con voce; SIGF = sigla finale con avviso diritti.

## 3. Tabella dei pezzi della prof (inizio e fine)
Tutti i tagli cadono tra due segmenti della trascrizione (pausa), 0,15 s prima della frase seguente; dissolvenza video 0,3 s, audio 20 ms solo nella pausa. Quattro tagli del lavoro di novembre cadevano a metà frase (circa 15:14, 21:00, 35:05, 45:08): ricalcolati.
| Pezzo | Inizio (orig.) | Inizio, prime parole | Fine (orig.) | Fine, ultime parole | Frase finita |
|---|---|---|---|---|---|
| COV (intro prof) | 0:00.0 | Il percorso dedicato alla conoscenza della | 0:25.3 | …questa filiera della filiera dell'abbigliamento e del tessile. | sì |
| D1 | 0:25.3 | Diciamo che il modellista possiede il | 5:48.4 | …avere una determinante precisione nel rilievo delle misure. | sì |
| D2 | 5:48.4 | Abbiamo già nominato quindi più volte | 10:26.0 | …a quello che potrebbe essere il prodotto ultimo. | sì |
| D3 | 10:26.0 | Nel momento in cui quindi noi | 15:15.2 | …della dell'industria tessile. | sì |
| D4 | 15:15.2 | I sistemi principali | 20:59.7 | …avere a che fare con i modelli fisici. | sì |
| D5 | 20:59.7 | Arriviamo quindi allo studio dell'armonia umana | 25:55.3 | …come possiamo realizzare al meglio il capo richiesto. | sì |
| D6 | 25:55.3 | Nel momento in cui invece abbiamo | 35:05.5 | …abbiamo già detto essere la normativa N tredi. | sì |
| D7 | 35:05.5 | In questo caso quindi parliamo del | 45:09.4 | …un 8 americana e infine una sette giapponese. | sì |
| D8 | 45:09.4 | La fibra tessile, quindi diciamo che | 52:19.9 | …poi applicati nella fase di progettazione del modello. | sì |
| D9 | 52:19.9 | Arriviamo così alla descrizione dei nostri | 65:02.9 | …produzioni inerenti alle gonne o anche ai pantaloni. | sì |

(Le «ultime parole» sono quelle del riconoscimento vocale, con i suoi errori, es. «N tredi» = EN 13402.)

## 4. Cosa è stato fatto sulla voce della prof
- Filtro dei bassi 70 Hz + riduzione leggera del rumore (afftdn 6 dB), poi volume portato a circa −16 LUFS. **Timbro misurato** (rapporto acuti >4 kHz / 100 Hz–4 kHz): originale −11,5 dB, dopo la pulizia −11,9 dB (differenza 0,5 dB; limite −9/−20). Misura mia, su tutta la registrazione: non ho il metodo esatto della master.
- Pause oltre 1,2 s: solo 3 in tutta la lezione (13:37, 47:07 e un'altra a 0:00); accorciate a 0,6 s le due interne (13:38 e 47:07 del file originale), nelle pause. Resto della registrazione non toccato.
- Sincronismo: video e audio della prof sono tagliati con gli stessi istanti; non ho misurato lo scarto labbra/voce con uno strumento: **non verificato**.
- Il tondo: la sorgente è 852×480 e il tondino misura circa 62 px. Ritagliato, ingrandito con lanczos + nitidezza leggera a circa 2× (118 px di diametro nel video 1080p) con anello blu, in colonna destra con fascia gialla. Resta piccolo e morbido: è il limite della sorgente.

## 5. Card, voci, regole
- Card = frasi intere del PDF della prof (max 3 per slide, 40 px, alte quanto il testo); la card in corso ha bordo e pallino gialli; le altre restano visibili, attenuate. **Il tempo di ogni card è approssimato:** la prof parla a braccio e non legge il PDF; ho allineato il testo del PDF alla sua voce con un confronto automatico parola per parola. Non ho fatto il controllo dei 10 punti con la trascrizione richiesto dal §11: **non verificato** il rispetto di ±1 s.
- Le frasi lunghe stanno su una card sola; due card restano accese a lungo: una card sola oltre 60 s (stato più lungo 70 s in D6, 57 s in D7; non bloccante §12). Nessuna schermata identica oltre 90 s.
- Sigle spiegate sullo schermo nelle card: CAD, CAM, TNT, v.v. A voce lo fa solo la prof, non io. UA / U.A., EN, a.C. e altre non rispiegate sullo schermo: **da completare**.
- Voci Kore: tutte riusate dal 19/11 tranne 3 nuove (INTRO_P1_R2, INTRO_P2_R2, VER_0). Verificate dalla master (controllo_voci.json); io non le ho riascoltate né ritrascritte. INTRO_P1_R2/P2_R2 non nominano la prof; le vecchie INTRO1/INTRO_P1/INTRO_P2 (che la nominavano) non sono usate. Il nome della prof compare solo nella fascia gialla.
- Pause mute: il controllo rapido non segnala pause oltre 2,5 s. Pezzi blu con piccolo movimento (deriva di pochi pixel).
- Nessun compito (la release non ne ha): niente intro «Compiti» e nessun `compiti.json`; la voce COMP non è usata (deciso dalla master).
- Nessuna mappa della prof: ogni argomento chiude con pillola + schema di ripasso, poi quiz. Nessun PDF delle mappe.

## 6. Dispensa
`Dispensa_Laboratori_Parte1_A4.pdf` (67 pagine) e `Parte2` (60): A4 orizzontale, una pagina per slide (con tutte le card piene), stessa grafica del video, strato di testo invisibile. Copertina con materia e titolo; piè di pagina «materia · Pagina N». La copertina della dispensa è la copertina delle slide, che per scelta mostra anche l'elenco degli argomenti. **Non verificato** l'aspetto del testo invisibile con un lettore vocale.

## 7. DIFETTI E LIMITI NOTI (da decidere alla master)
1. **Immagini del PDF della prof non presenti nel video.** Il PDF (32 pagine) contiene figure vere: plat/figurini a p. 5 e 7, griglia di Policleto in otto parti, due figure delle misure del corpo (p. 15 e 27) e la **tabella delle taglie** (p. 27). Le card parlano di queste cose ma non le mostrano. Vanno aggiunte come inserti (figure alla massima risoluzione; la tabella e gli schemi da rifare in vettoriale con controllo separato, §8). Non l'ho fatto per non inventare numeri dalle immagini piccole senza controllo: aspetto istruzioni.
2. **Niente acquerelli e niente animazioni tecniche** negli inserti: gli approfondimenti AN sono schede di testo con 3 punti sincronizzati alla voce Kore. Non ho mandato `immagini.json`: servono i soggetti da decidere con la master. Il «ritmo» Caputi (animazioni dopo le parti tecniche) è quindi solo parziale.
3. **Agente separato di controllo**: vedi sezione 8.
4. **Sottotitoli** `.vtt` fatti sul parlato della prof dal riconoscimento vocale con 4-5 correzioni automatiche: contengono ancora errori di trascrizione (es. «dei pri / mi principi», «N tredi»). Vanno ricontrollati.
5. Colori BES / mappe: non applicabile.
6. Anomalie del PDF della prof (nulla corretto nei numeri):
   - il testo di p. 9–10 ha frasi fuse: «…consente inoltre di La costruzione di un tracciato…» e «applicazione della tecnica del moulage. permette al modellista…»: ricostruite le due frasi («L'integrazione coordinata di tutti questi strumenti permette…», «A livello industriale, l'uso di software avanzati consente inoltre di visualizzare…»);
   - «lana pesante … (+2 v.v.) La fibra tessile…»: due frasi unite, separate;
   - la parte finale (p. 25–32) ripete argomenti già detti (tessuti a rete, diritto/rovescio/verso, vestibilità): lasciato come nel PDF;
   - «la lunghezza della persona viene vestita dai fili di ordito (disposizione in piedi)»: frase poco chiara, riportata com'è;
   - titolo del PDF «Laboratori tecnologici - Tecnico Sistema Moda», diverso dal nome di programma;
   - ultime card di Parte 2 (finale del PDF): i tempi sono distribuiti per lunghezza del testo, perché l'allineamento automatico non li trova.
7. Il titolo in copertina «Modellistica» è quello del PDF.

## 8. Controllo separato
Fatto da un agente che non ha montato (vedi file `CONTROLLO_AGENTE.md`). Esiti e difetti sono lì.

## 9. Esito del controllo separato (agente che non ha montato) e cosa ne è seguito
Il file completo è `CONTROLLO_AGENTE.md`. Punti principali:
- **BLOCCANTE da portare alla master:** la **sigla iniziale** del kit (`kit/sigle/Sigla_Laboratori_moda_15s.mp4`, 15 s) riporta «LABORATORI TECNOLOGICI ED ESERCITAZIONE» al singolare. È un file del kit, non mio: non l'ho modificato. Va rifatta la sigla o deciso il da farsi.
- Fascia gialla e copertina scrivono «Laboratori tecnologici ed esercitazioni · Tecnico Sistema Moda» (copertina anche «III-IV anno»): la master dica se tenere il completamento.
- Sottotitoli: solo parlato della prof (non le voci Kore); corretto «EN 13402» e tolte le sovrapposizioni dopo il controllo; restano errori del riconoscimento vocale.
- Approfondimenti 17–22 s (richiesti 40–60 s) e pillole 12–17 s: sono schede di testo, senza immagini.
- «Nessuna schermata identica oltre 90 s»: l'unica misura è la durata degli stati nel montaggio (massimo 70 s, D6); il controllo rapido misura solo 3 minuti. Una slide di D6 con più card resta 110 s ma cambia la card accesa.
- Sigla finale con avviso diritti anche alla fine della Parte 1 (Parte intermedia). Avviso su riquadro blu: dimensione 24 px non misurata.
- Picco: Peak di ebur128, non true-peak (Parte 2: margine 0,3 dB).
- Quiz: la risposta giusta è la più lunga in 34 domande su 45: da rivedere dalla master (domande approvate a novembre, non toccate).
- Refusi corretti nelle nostre card: nessuno nel testo del PDF oltre a quelli elencati al §7; nessuna correzione di numeri o nomi.
- Schede di approfondimento (31:21 Parte 1, 11:33 Parte 2): nel foglio compaiono a inizio animazione, con una sola card visibile.


## Mappe inserite 27/12 (Mappe della prof ritrovate · chat mappe Laboratori 1-2)
Partenza: video della consegna del 17/12 (non rifatto il montaggio). Sono state aggiunte solo scene nuove ai confini dei pezzi, tagliando al fotogramma esatto nel nero tra due pezzi; ricodificate le sole due Parti (x264 veryfast CRF 19, AAC 192k 48 kHz). Il parlato della prof e le altre voci sono ricodificati una volta in AAC (da AAC a AAC): non rielaborati.

| | Durata | Fotogrammi | Peso | Volume | Picco | controllo_rapido |
|---|---|---|---|---|---|---|
| Parte 1 | 45.75 min | 82353 | 130 MB | -16.6 LUFS | -1.9 | OK |
| Parte 2 | 40.71 min | 73281 | 115 MB | -16.6 LUFS | -1.8 | OK |

Dove sono le mappe (dopo l'approfondimento, prima della pillola; la mappa che copre più argomenti sta dopo l'ultimo):
- Parte 1: mappa «Il modellista» prima di P1 (dopo argomento 1); «Figurino e progettazione» prima di P2; «Strumenti di lavoro e costruzione del modello» prima di P4 (copre argomenti 3 e 4).
- Parte 2: dopo lo spiegone, riepilogo delle mappe della Parte 1 (voce RCP_MAPPE_PARTE1, mappe 1-3 accese una alla volta); «Anatomia e standardizzazione delle taglie» prima di P7 (copre 5, 6 e 7); «Tessuti e vestibilità» prima di P9 (copre 7, 8 e 9); mappa finale «Modellistica» prima della verifica.
- Ogni mappa: scheda bianca con legenda BES in alto a destra, riquadro per riquadro con la sua freccia mentre la voce Kore lo legge, giallo sul riquadro letto, mappa intera ferma circa 4-6 s con una riga finale a voce. Dissolvenza dal/al nero 0,4 s e `trans.wav` a ogni inizio, come gli altri pezzi. Mappe e scene: `scambio/mappe_caputi/` sul ramo di lavoro (`json/`), strumenti in `kit/tools_mappe_albero/`.
- Voci: MAPPA_1..5, MAPPA_FINALE, RCP_MAPPE_PARTE1 della master. Ho trascritto ogni voce (sherpa-onnx) e confrontato con il testo: somiglianza [('L01_M1', 0.93), ('L01_M2', 0.88), ('L01_M3', 0.89), ('L01_M4', 0.77), ('L01_M5', 0.9), ('L01_F', 0.96), ('L01_P1', 0.93)]. Le differenze sono errori di riconoscimento e cifre scritte in numeri (84 cm, 42, 168 cm, 45) che corrispondono alle parole del testo. **Non ho riascoltato le voci a orecchio**: non verificati pronuncia di Sketch, Plat, Moulage, Drop, Crochet, Tulle, «E N tredicimilaquattrocentodue» e possibili parole saltate dal riconoscimento (es. «pittogrammi», «corpo», «torace seno vita» in MAPPA_4). Bordi delle voci (ampiezza negli ultimi 50 ms) non misurati; dissolvenza 30 ms applicata nel montaggio.

Cosa cambia rispetto alle mappe della prof (da dichiarare, la master ricontrolla):
- Stesse parole, stessa gerarchia (titolo, rami, riquadri). I titoli sono quelli della prof (non c'era una domanda come titolo: **non ho scritto domande**, ho tenuto i titoli della prof).
- Disposizione: in «Anatomia e standardizzazione delle taglie» e «Tessuti e vestibilità» i due riquadri viola in alto a destra della prof (Classificazione delle misure; Vestibilità) sono diventati rami normali accanto agli altri, perché a 34 px non entrano nella posizione originale. Riquadri con molte voci divisi in due riquadri affiancati (Competenze, Dotazione tecnica, Tipologie di figurino) o con le frecce dal ramo a ogni riquadro.
- Refusi/uniformità corretti: «campana, trapezio, linea Y» scritti con la maiuscola; «Ibrido», «Elastan», «Moulage» tenuti come nel PDF/nella mappa. «CAD» spiegato sullo schermo («progettazione assistita dal computer») come nella lezione; «v.v.» spiegato una volta nel riquadro («gradi di vestibilità») e a voce ogni volta; «U.A.» = unità antropometriche già nella frase.
- Colori: titolo pesca, rami paglierino, elenchi menta/celeste, vestibilità e misure lilla (la prof aveva colori propri, qui tradotti nei cinque colori BES).
- Mappa finale: sintesi con i soli titoli e rami delle 5 mappe della prof, nessuna parola nuova (da confermare dalla master).

Non fatto / limiti:
- **Controllo dell'agente separato (§11) non eseguito**: solo controllo_rapido OK e foglio fotogrammi guardato da me. Dichiaro che non è la verifica indipendente richiesta.
- Dispensa A4 non aggiornata: le mappe sono nel PDF a parte `Mappe_Modellistica.pdf` (copertina = prima pagina della dispensa con «MAPPE»; elenca gli argomenti della sola Parte 1). La dispensa non è quindi identica al video.
- Sottotitoli .vtt: solo spostati nel tempo; le voci Kore delle mappe non hanno sottotitoli (come per le altre voci Kore).
- Fotogrammi = durata × 30 entro 3 fotogrammi.
- Spiegone della Parte 2: non ho toccato il suo testo; le mappe della Parte 1 vengono dopo, in una scheda a parte.

## Coda compiti 28/12 (Parte 2)
Prima la lezione non aveva i compiti. Aggiunti dopo la sigla finale: intro «Compiti» 3,5 s con jingle e voce COMP1, poi le 5 domande della prof («Lezione 1: Modellistica», PDF nello zip COMPITI della release moda-laboratori-III-IV-materiale, parole esatte) lette dalla voce COMPITI (Kore, master; somiglianza con il testo 1,00), una card alla volta con il bordo giallo, e la riga finale «Svolgi i compiti qui sotto e premi Consegna…». `compiti.json` con le 5 domande. Ricodificata la sola Parte 2: 41.50 min, 116 MB, -16.7 LUFS, picco -1.5 dBTP, controllo_rapido OK (limitatore sul solo audio della coda). Voce non riascoltata a orecchio; controllo dell'agente separato non eseguito.
