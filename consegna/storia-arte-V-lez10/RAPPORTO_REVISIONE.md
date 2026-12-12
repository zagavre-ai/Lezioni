# RAPPORTO DI REVISIONE · Storia dell'arte V · «LE AVANGUARDIE RUSSE E BAUHAUS»

Tag `storia-arte-V-lez10` · una sola Parte · rifatta da zero con il modello approvato (grafica e strumenti di Letteratura V lez 19). Dei vecchi lavori sono stati riusati solo trascrizione, tagli, quiz-testi e voci Kore già presenti sul ramo `voci-storia-arte-V-lez10` (nessuna voce nuova richiesta).

## Misure (sul video finale)
| Voce | Valore |
|---|---|
| File | `Storia_arte_Lez10_Parte1_1080p.mp4`, 1920×1080, 30 fps, h264 + AAC 48 kHz |
| Durata | 2795,8 s = 46,6 min (lezione sola Parte, sotto i 65 min) |
| Fotogrammi | 83874 = 2795,8 × 30 |
| Peso | 294 MB (sotto i 400). Codifica x264 veryfast **CRF 22**, non 19: con CRF 19 si rischiava il tetto dei 400 MB |
| Volume | −16,2 LUFS, picco −4,1 dBTP |
| Jingle quiz (controllo_jingle) | Q1 614,200 · Q2 1046,833 · Q3 1927,800 · Q4 2495,733: scarto +0,000 s su tutti |
| Timbro della voce (energia >4 kHz rispetto a >100 Hz, campioni da 120 s, originale / finale) | D1 −15,8 / −15,1 dB · D2 −16,5 / −15,7 · D3 −16,3 / −15,4 · D4 −17,3 / −16,2: tra −9 e −20, voce non alterata |
| controllo_rapido.py | **ESITO OK**: nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min, titolo in copertina 3/3 parole. Foglio dei fotogrammi guardato a occhio |

Struttura: sigla 15 s → copertina (voce Kore di benvenuto) → introduzione del docente (163 s, sotto i 3 min, senza riquadro del docente finché non parla) → per ognuno dei 4 argomenti: titolo con jingle, docente (4:3 con fascia gialla), approfondimento animato, pillola di ripasso, quiz da 5 domande → glossario → ripasso finale → 2 mappe → verifica di sbarramento (10 domande dall'Excel del docente, soglia 80%) → sigla finale con avviso dei diritti → intro «Compiti» → compiti del docente letti da Kore (voce COMPITI). Ogni cambio di pezzo ha `trans.wav` e dissolvenza di 0,9 s.

Istanti principali (s): glossario 2508 · ripasso finale 2569 · mappa 1 2610 · mappa 2 2644 · verifica 2669 · sigla finale 2682 · intro compiti 2688 · compiti 2693.

## Tabella: fine di ogni pezzo del docente (dalla trascrizione)
| Pezzo | Minuto nel video | Ultime parole | Fine frase / taglio | Frase finita |
|---|---|---|---|---|
| D0 | 3:23 | …con altri riferimenti ideologici. | frase finisce a 162,34 s (sorgente), taglio a 163,10 s | sì |
| D1 | 8:35 | …costruttivismo e Vladimir Tatlin, il superamento della bidimensionalità. | 470,47 s / 470,90 s | sì |
| D2 | 15:26 | …di questa sperimentazione, almeno di Lisinsky o Lissizij. | 766,69 s / 767,50 s | sì |
| D3 | 30:14 | …quello che stavamo delineando a proposito del neoplasticismo. | 1519,20 s / 1519,56 s | sì |
| D4 | 40:01 | …all'esterno il lavoro della comunità scolastica. | 1975,11 s / 1975,90 s | sì |

Le parole del docente non sono state toccate. Il docente non ha pause oltre 2,5 s: nessun accorciamento applicato. Labbra e voce vengono dalla stessa sorgente con lo stesso istante di partenza (sincronia per costruzione, scarto 0 s; non misurata con uno strumento a parte).

Nota tecnica rilevante: in una prima versione la webcam risultava ferma (difetto di campionamento nel filtro); corretta forzando 30 fps sul fondo, e il movimento del riquadro del docente è stato verificato confrontando fotogrammi a 0,1/0,5/2 s in 5 punti della lezione. Il controllo rapido e il foglio sono stati rifatti sul video definitivo.

## Dichiarazioni e anomalie
1. **Immagini.** Wikimedia Commons non è raggiungibile da questa macchina (proxy 403): **nessuna opera scaricata dagli archivi liberi, nessuna fonte Commons**. Tutte le opere vengono dalle slide del docente, ritagliate una per una, ingrandite e ripulite (doppio ingrandimento bicubico + nitidezza). Le risoluzioni di partenza sono al massimo circa 1076 px: sono nitide a schermo ma **non in altissima risoluzione**. La master può decidere se far sostituire le opere con scansioni da Commons.
2. **Webcam.** Il ritaglio del docente è 184×138 px dalla sua webcam (ingrandito 2,24×) per ottenere il riquadro 4:3 412×309: è la massima qualità disponibile nel suo video.
3. **Una sola Parte**: niente spiegone. Verifica e compiti sono alla fine.
4. **Mappe.** Le 2 mappe del docente sono di lezione (non per argomento): per questo gli argomenti si chiudono con la pillola e le mappe stanno insieme in fondo (la voce MAPPA unica è divisa in due a 29,3/29,5 s). **Le mappe del docente non hanno la domanda come titolo: i due titoli sono scritti da me con le sue parole** («Come cambia l'arte con le Avanguardie russe e il Neoplasticismo?» e «Che cosa sono il gruppo De Stijl e il Bauhaus?»): da confermare. Ogni mappa resta ferma 4 s con il jingle `repaso.wav`. Colori BES con legenda. PDF delle mappe a parte (copertina con «MAPPE»).
5. **Quiz (`quiz_argomenti.json`, 4×5 domande)**: scritti da me dal materiale del docente; **vanno approvati dalla master**. Verifica finale: le 10 domande dell'Excel del docente.
6. **Slide.** Le carte della pagina 3 (e parti delle pagine 5, 6b, 14b, 15a, 12) non sono pronunciate dal docente: sono mostrate attenuate, senza accensione gialla. La pagina 5 ha solo 7+13 s di schermo.
7. **«Già visto».** L'immagine della Haus am Horne compare solo in A4, anche se il docente la nomina anche in A3 (838–875 s); il grattacielo compare solo in A2, anche se il docente lo nomina a 32–46 s mentre è in onda la copertina/argomenti (introduzione).
8. **Refusi.** Nel testo del docente non ne ho trovati da correggere. La didascalia «Haus am Horne» è presa dal PDF; il docente dice «Haus am Horn».
9. **Compiti**: testo esatto del docente (`compiti.json`), tutti visibili sullo schermo; nessun nome del docente in voci e animazioni.
10. **Dispensa** (36 pagine A4 orizzontale): stesse slide e stesso ordine del video, senza il riquadro della webcam, con strato di testo invisibile; copertina solo materia + titolo; piè di pagina solo materia e numero. Nome del docente assente.
11. **Sottotitoli (.vtt, 503 blocchi)**: ricavati dalla trascrizione originale del docente mappata sulla timeline finale, con dizionario di correzione dei nomi (Malevič, Lissitzky, Mondrian, De Stijl, van Doesburg, Rietveld, Schröder, Haus am Horne, Proun, Breuer…) e filtro dei riempitivi. **Non** ritrascritti dal video finale (lo strumento `sub_finale.py` non gira qui).

## Cosa NON è stato verificato
- **Il controllo dell'agente separato (§11) non è stato fatto**: nessun agente indipendente ha riletto la consegna. Ho fatto io il controllo rapido e la lettura del foglio.
- **Pronuncia dei nomi stranieri** nelle voci Kore (Vorkurs, Lissitzky, De Stijl, Mondrian…) **non ascoltata**: le voci sono trascritte e coincidono col testo (somiglianza 0,8–0,96, differenze di ortografia dell'ASR), ma da ascoltare a cura della master.
- Bordi delle voci (ultimi 50 ms < 0,03) e dissolvenze 20–40 ms: non misurati uno per uno.
- Sincronia labbra/voce: per costruzione, non misurata con strumento.
- Bordo giallo all'inizio della frase: controllato a campione sul foglio, non sui 10 punti con la trascrizione.
- Il controllo di pausa dell'audio è quello del controllo rapido; nessun controllo severo lungo.

## File della consegna
Video in 4 pezzi da 90 MB + `.sha256`, `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json` (con t_verifica, t_sigla_finale, t_compiti), `compiti.json`, `quiz_argomenti.json`, `verifica_finale.json` e `.xlsx`, `Storia_arte_Lez10_dispensa.pdf`, `Storia_arte_Lez10_mappe.pdf`, `controllo_rapido_*.json`, `foglio_fotogrammi_*.jpg`, `controllo_jingle.txt`.

## Aggiornamento 12/12 (risposta della master)
- **Voci Kore:** le 18 voci sul ramo `voci-storia-arte-V-lez10` (confronto byte per byte) sono identiche a quelle già montate; `testi_voci.json` invariato. Nessun rimontaggio necessario. La master le segna «vecchia» e non ricontrollate: l'ascolto della pronuncia dei nomi stranieri resta a cura della master.
- **Quiz:** approvati dalla master.
- **Opere:** alta risoluzione non disponibile (Commons bloccato da questa rete); come da indicazione della master restano le immagini del docente, migliorate (ingrandimento e nitidezza). Risoluzioni d'origine fino a circa 1076 px. Nessuna fonte Commons.
- Restano non fatti: controllo dell'agente separato, misura dei bordi delle voci, pronuncia ascoltata.
