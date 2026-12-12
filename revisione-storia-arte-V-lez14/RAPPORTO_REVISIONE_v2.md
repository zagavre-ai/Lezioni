# RAPPORTO DI REVISIONE · Storia dell'arte V · «I nuovi realismi» · Parte 1 (unica) · v2 (11/12)

Rifacimento della consegna del 23/11 (che aveva voci provvisorie): stesso montaggio e grafica del modello approvato, ora con le **22 voci Kore vere**. File nuovi con `_v2`. Una sola Parte: 46 min 52 s (sotto i 50: il materiale del docente è di 31 min 52 s; non si allunga e non si inventa, CLAUDE.md §3.6). Verifica di sbarramento e compiti in fondo.

## Misure sul video finale (misurate)
| Voce | Valore |
|---|---|
| File | `StoriaArte_Lez14_Parte1_1080p_v2.mp4` (4 pezzi da 90 MB + sha256) |
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19 (una sola codifica), AAC 192k 48 kHz |
| Durata / fotogrammi | 46:52,1 (2812,1 s); 84.362 fotogrammi = durata × 30 (OK) |
| Peso | 359 MB |
| Volume / picco | −16,0 LUFS / −1,2 dBTP |
| `controllo_rapido.py` | **ESITO OK**: nessuna pausa muta oltre 2,5 s, nessun nome nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, titolo in copertina 2/2 parole. Foglio e json consegnati; **il foglio l'ho guardato** (fondo bianco, schede scure a tutto schermo, riquadro 4:3 con fascia gialla, card intere, piè di pagina «STORIA DELL'ARTE V · Pagina N», intro «Compiti»). Il foglio non mostra la sigla finale, la scheda quiz, la verifica né la slide degli argomenti: per questi punti mi appoggio al json del controllo rapido e alla timeline. |
| Scatto jingle Quiz (`controllo_jingle.py`) | Q1–Q7 scarto massimo +0,008 s (OK, limite 0,05); log in `jingle.log` |
| Timbro docente (>4 kHz rispetto a >100 Hz) | originale −15,7 dB; nel video −13,9 dB (dentro −9/−20; filtro bassi 80 Hz, riduzione rumore FFT leggera, compressore dolce 2,5:1) |
| Labbra/voce | audio e webcam vengono dallo stesso file originale, tagliati sugli stessi fotogrammi (30 fps), nessun ritardo aggiunto. Non misurato con uno strumento separato. |

## Struttura (CLAUDE.md §3)
Sigla *Storia dell'arte* 15 s → copertina con benvenuto Kore (senza riquadro) → introduzione del docente sulla copertina (1 min 36 s, sotto i 3 minuti) → slide degli argomenti (voce Kore, senza riquadro) → 6 argomenti, ognuno: titolo con jingle, docente con card (max 3, bordo giallo all'inizio della frase), approfondimento animato Kore, [mappa], pillola con jingle `repaso`, quiz da 5 domande (soglia 80%) → glossario animato (10 voci) → ripasso finale → mappa finale → verifica di sbarramento (10 domande dall'Excel del docente, 80%) → sigla finale con avviso diritti → intro «Compiti» con jingle → 4 compiti letti da Kore con le parole esatte del docente (bordo giallo, uno alla volta) e riga finale «Svolgi i compiti qui sotto e premi Consegna…». `trans.wav` e dissolvenza a ogni cambio di pezzo.
Mappe del docente (3), ridisegnate con le sue parole e la sua struttura, colori BES con legenda, costruite ramo per ramo con la voce: M2 «Che cosa succede all'arte moderna sotto il nazismo?» dopo l'argomento 1, M1 «Che cosa sono i nuovi realismi?» dopo l'argomento 2, M3 «Come raccontano la realtà Picasso, Frida Kahlo ed Edward Hopper?» come mappa finale (è unica per gli argomenti 3–6, che chiudono con la pillola: non ne inventiamo). **Le tre mappe del docente non hanno la domanda come titolo: i titoli sono scritti da noi con le sue parole.**

## Tagli del docente (minuti sul video finale; tutti su frase finita tranne D6, vedi nota)
| Pezzo | Inizio (minuto) | Prime parole | Fine (minuto) | Ultime 6–8 parole | Frase finita |
|---|---|---|---|---|---|
| D0 | 0:29 | Buongiorno e benvenuti alla lezione su… | 2:05 | …parte. Vediamo quindi di capire un po meno. | sì |
| D1 | 2:35 | Allora, il fenomeno dei realismi, appunto,… | 7:55 | …città. Il tema è sociale, economico, politico, d'accordo? | sì |
| D2 | 9:44 | Otto Dix e il trittico di… | 13:54 | …sull'arte degenerata che il poi il regime compie. | sì |
| D3 | 15:58 | E non ci resta che tornare… | 23:30 | …quest'opera. Però era giusto farla a tempo debito. | sì |
| D4 | 25:11 | Proseguiamo e concludiamo in realtà la… | 29:15 | …la rivendicazione della propria identità personale e culturale. | sì |
| D5 | 31:03 | L'America del Nord?… | 38:13 | …dell'incomunicabilità e dell'alienazione all'interno delle grandi metropoli moderne. | sì |
| D6 | 39:49 | Parallelamente alla pittura, la drammatica realtà… | 41:37 | …della nostra passeggiata all'interno appunto della storia dell'A. | no (interrotto nell'originale) |

Nota: l'ultimo pezzo (D6) è «no, interrotto nell'originale»:  finisce con «…storia dell'A.»: la registrazione del docente si interrompe lì (è l'ultima frase del suo file, a 1910,6 s su 1911,7 s); non l'ho completata. Tolte solo 3 pause oltre 2,2 s (a 599,6; 1117,1; 1614,0 s dell'originale), ridotte a circa 1 s. Nessuna parola del docente tolta o riassunta.

## Voci Kore (22 voci, APPR_5 sostituita con la R2)
Tutte trascritte e confrontate con il testo (`testi_voci_usati.json`): differenze solo di formato (cifre al posto delle lettere) o di riconoscimento dei nomi stranieri; bordi iniziali e finali sotto 0,03 (APPR_5 sostituita):
- **`APPR_5` rifatta (12/12):** la prima versione finiva troncata; ho montato `APPR_5_R2` (57,6 s, ampiezza 0,0 ai bordi, trascrizione completa fino a «non comunicano tra loro»). Rimontato tutto il video (clip in cache) e ripetuti controllo rapido (ESITO OK), jingle, volume, sottotitoli, timeline e scheda sul file nuovo.
- ESITI della master «da controllare» per PILL_5, PILL_6, MAP3: la trascrizione coincide con il testo; la durata di PILL_5 (22,0 s per 244 caratteri) è normale.
- **Non ho riascoltato le voci**: la pronuncia di Neue Sachlichkeit, Entartete Kunst, Guernica, Straight Photography, Sheeler, Kahlo, Nighthawks va ascoltata dalla master (la trascrizione automatica le scrive «schiller», «kalo», «street»: errori del riconoscimento, non verificabili senza ascolto).

## Immagini e fonti
(Come richiesto dalla master: opere del docente migliorate, perché l'alta risoluzione non c'è.)
**Wikimedia Commons non è raggiungibile dalla rete di questa chat** (proxy 403) e la master non ha caricato opere per la lezione 14 sul ramo `opere-storia-arte-V`: **nessuna immagine d'archivio**. Uso solo le opere delle slide del docente (`pdfimages`), ritagliate e ingrandite 2–3× con Lanczos + nitidezza leggera, senza cambiare l'opera. **Risoluzione d'origine** (px): Metropolis 1427×632; Guernica 1352×606; Kahlo (due autoritratti in un'immagine) 312×797; Sheeler + Wood 722×322 insieme (Sheeler ~415×319, Wood ~267×319); Nighthawks 892×542. Sono basse per un 1080p: Sheeler, Wood e Kahlo restano morbide. Particolari (pannelli di Metropolis, gruppi di Guernica) sono ritagli delle stesse immagini.
**Opere nominate dal docente senza immagine** (non erano nelle sue slide, resta la card di testo): *Office at Night* (Hopper, 1940), *Migrant Mother* (Lange, 1936), *Sharecropper's Family* (Evans, 1936), *Autoritratto in smoking* (Beckmann, 1927). Se la master le procura, si aggiungono ai relativi punti.
Nessuna foto di persone reali tranne il docente. Webcam del docente: origine 245×137 px, ritaglio 4:3 di 183×137 ingrandito a 412×309 (2,25×) con nitidezza leggera; la testa è già tagliata in alto nell'originale.

## Anomalie nel materiale del docente (da portare a Sara)
- Parlato: la Nuova Oggettività «nata nel 1905» (circa 2:20 dell'originale): data che non torna (è degli anni Venti). Non è ripetuta nelle voci né nelle card; nei sottotitoli il parlato resta com'è.
- Nomi dettati in modo sbagliato dal docente o dalla trascrizione, scritti giusti nelle nostre grafiche e sottotitoli: Georg Gross → George Grosz, Backman → Beckmann, Schiller → Sheeler, Grand Hood → Grant Wood, Hooper → Hopper, Walt Evans → Walker Evans, Foreign Security Administration → Farm Security Administration, Albert Spur → Albert Speer. La master li ricontrolla.
- Slide: *Nighthawks* 1942, *American Gothic* e *American Landscape* 1930 come nelle domande.
- Compiti: dal foglio `LEZIONE 14.pdf` (4 compiti, testo esatto). Verifica: le 10 domande dell'Excel, testi invariati.

## Sottotitoli e dispense
`.vtt` (829 righe, spenti all'avvio): le frasi del docente dalla trascrizione (nomi corretti con un elenco di sostituzioni) e i testi delle voci Kore, con i tempi del montaggio finale. **Non riletti riga per riga**; i tempi del docente sono per frase (±0,5 s).
Dispensa A4 orizzontale (79 pagine, stesse schede del video, con strato di testo invisibile) e PDF delle mappe (copertina «MAPPE» + 3 mappe): copertine con solo materia e titolo, piè di pagina senza nome del docente.

## NON verificato
- **Controllo di un agente separato (§11):** vedi la sezione finale.
- Ascolto del docente e delle voci (pronuncia, punti di taglio): non fatto.
- Evidenziazione delle card: i tempi sono quelli della trascrizione (inizio frase); non ho controllato 10 punti a mano uno per uno.
- Sincronia labbra-voce senza strumento separato; nessun fermo immagine del docente: la webcam cambia a ogni fotogramma (ritaglio fotogramma per fotogramma), non misurato a parte.
- Pagina per pagina «dispensa uguale al video»: costruita dalle stesse schede del montaggio, non confrontata a mano.
- Fondo blu delle schede scure fisso (non animato); le immagini degli approfondimenti non si muovono.
- Tempi: rifacimento completo in circa 1 ora dalla ripresa (trascrizione, webcam, 205 schede, 129 clip, codifica, controlli).

## File in questa cartella (`revisione-storia-arte-V-lez14/`)
`StoriaArte_Lez14_Parte1_1080p_v2.mp4.parte_00–03` (ricomporre con `cat`) + `.sha256`; `StoriaArte_Lez14_Parte1_v2.vtt`; `timeline_Parte1_v2.json`; `scheda_pubblicazione_Parte1_v2.json`; `quiz_argomenti.json`; `verifica_finale.json` + `verifica_finale_prof.xlsx`; `compiti.json`; dispensa e mappe `_v2.pdf`; `foglio_fotogrammi_…_v2.jpg` e `controllo_rapido_…_v2.json`; `jingle.log`; `tabella_tagli.md`; `testi_voci_usati.json`. I file senza `_v2` sostituiscono quelli della consegna precedente (contenuto uguale o migliorato).
