# RAPPORTO DI REVISIONE · Pantalone · Laboratori tecnologici ed esercitazioni

Lezione di Prof.ssa Caputi. Consegna in **due Parti** (divisione approvata dalla master: Parte 1 fino all'odalisca, Parte 2 da «pantaloni alla turca» con lo spiegone). Stato: REVISIONATA. Rapporto onesto: ogni voce dice cosa è stato verificato e cosa **no**.

## 1. Misure sul video finale

| | Parte 1 | Parte 2 |
|---|---|---|
| durata | 45.05 min | 41.91 min |
| formato | 1920x1080 30/1 | 1920x1080 30/1 |
| peso | 156 MB | 154 MB |
| volume | -16.0 LUFS, picco -2.6 dBTP | -16.0 LUFS, picco -2.9 dBTP |
| fotogrammi (letti, durata × 30) | 2703.100000,81093 | 2514.633333,75439 |
| controllo rapido | ESITO OK | ESITO OK |
| scatto del quiz | 4 su 4 a 0,0 s (controllo_finale) | 4 su 4 a 0,0 s |

Codifica unica x264 veryfast CRF 19, AAC 192k 48 kHz. Il volume è stato ottenuto con un compressore leggero e un limitatore, perché la voce della prof è già al limite nell'originale.

**Le Parti sono sotto i 50 minuti** (45 e 42): la lezione è tutta qui, non si allunga e non si inventa (§3.6).

## 2. Struttura (come da CLAUDE.md §3)
- Sigla, copertina con titolo «Pantalone», introduzione della prof (2:29, sotto i 3 minuti).
- Per ogni argomento: titolo con jingle, pezzi della prof con card, **cartamodello animato con voce Kore** (inserto dopo ogni capo), approfondimento animato, pillola di ripasso, quiz da 5 domande.
- Fine: glossario animato, ripasso finale, verifica di sbarramento, sigla finale con l'avviso dei diritti. Parte 2 si apre con lo spiegone della Parte 1.
- **Mappe: non ci sono**. Il PDF della prof si chiama «NO.MAPPE», non ne ha fatte; ogni argomento chiude con la pillola. Non c'è PDF delle mappe.
- **Compiti: non ci sono**. Nessun compito nella release della prof: niente intro «Compiti», niente `compiti.json`.
- **Verifica di sbarramento**: il test Excel della prof ha 15 domande su tutta la lezione. Le ho divise: **10 domande a fine Parte 1, 5 a fine Parte 2** (domande dei capi di ciascuna Parte). La master può cambiare la divisione. Le domande sono in `quiz_P1.json` / `quiz_P2.json` (chiave `VER`) e nella `scheda_pubblicazione` (chiave `verifica`).
- Quiz: 4 per Parte, 5 domande, scritte da me dal materiale della prof (sigle rispiegate); **vanno approvati dalla master**.

## 3. Materia e titolo
- Nel video e nella dispensa ho scritto «Laboratori tecnologici ed esercitazioni» (nome dato dalla master il 17/12). Il PDF della prof dice **«Laboratori tecnologici - Tecnico Sistema Moda»**. Differenza da decidere.
- Titolo della lezione: «Pantalone».

## 4. Cartamodelli e schemi (§8)
- Sono stati ridisegnati in SVG dai supporti D, E, F e consegnati sul ramo `supporto-lab04-capi` (cartella `figure/`). Io non ho ridisegnato nulla; li ho montati come inserti con voce Kore, ingranditi figura per figura, con una frase a schermo. Gli SVG sono usati vettoriali nel montaggio.
- **Il controllo al millesimo (4×, rette 1,5 px, curve 2 px) NON è dimostrato**: le figure originali sono raster sfocati; scarti massimi 2–4,5 px; i capi 6, 8 e 10 (davanti) **non passano** al secondo giro; i capi 11–14 sono consegnati come **bozza** (controllo non ripetuto sul file finale). Il dettaglio per capo è in `figure_controlli/` (file `capoN_controllo.md`, `capoN_verifica.md`, `STATO_D/E/F.md`). Elenco sintetico dei residui:
  - Capo 1: zona G/G3 e tratto verticale da G4 non ricostruiti; massimi 3,8–4,5 px vicino alle pince.
  - Capi 2, 3, 4, 5: residui bassi/minori (tratteggi rossi sfalsati 3–5 px, punta pince 2–3 px, forbici e angolo D arrotondati, lettere dei punti circa 30% più grandi nel capo 5). Il capo 2 non è montato (vedi sotto).
  - Capo 6: tacca a U (~5 px), punta fianco, tacche della mappa dietro (2,5–3 px). Non passa.
  - Capo 7: passa. Capo 9: passa (residui ≤ 2 px).
  - Capo 8: gradini 4–5 px nelle pieghe della 3ª fase. Non passa (piccolo).
  - Capo 10: dietro passa; davanti: punta pince 3 px, punto presso A 3,3 px, filo in alto aggiunto a mano e non ricontrollato.
  - Capi 11–14: tracciamento semi-automatico, difetti gravi segnalati dal controllo, corretti solo in parte: linee doppie vicine, tratteggi pallidi e tratti sottili resi peggio; nei capi 11–14 sono comprese le figure «Plat» e «Rappresentazione dei volumi» (illustrazioni) tracciate con lo stesso metodo.
  - Scritte: identiche come testo, ma in carattere Figtree al posto del serif dell'originale; in alcune figure sotto i 22 px (nell'originale sono 10–17 px).
- **Capo 2 (pantalone con pinces) non è montato**: la prof non ne parla a voce (è solo nel PDF). Non ho inventato niente; il capo è nella dispensa solo se compare nel video: **non compare**.
- Zoom sulle figure: la frase a schermo e la figura inquadrata seguono l'ordine di lettura della pagina; **una frase può cadere su una figura vicina a quella descritta**. Non l'ho ricontrollato figura per figura.

## 5. Anomalie del materiale della prof (riportate come le dice lei, NON corrette)
1. Zampa di elefante: a voce «anni 60», il PDF dice «anni Settanta».
2. Pantalone con pinces (capo 2): nel PDF e nello scorrimento, mai detto a voce.
3. Capri: elenco iniziale (a voce e PDF) «UA × 3 + 5 cm»; nel capitolo del Capri la lunghezza è 63 cm = UA × 3. Il quiz e le schede usano 63 cm (UA × 3) come nel capitolo.
4. Palazzo: punto di rotazione C a «UA − 11 cm» davanti e «UA − 9 cm» dietro; a voce chiama l'ultimo «centimetri maggiori».
5. Pantalone 1b (zampa), 1j (bermuda, capo 11) e «11» (capo 13): scritte delle sagome riportate identiche. «1j» potrebbe essere un refuso.
6. Misura: 13,5 cm del pinocchietto (il riconoscimento aveva scritto «15,3»): corretto sul parlato.

## 6. Correzioni dei refusi e del riconoscimento vocale (solo nelle nostre card e slide)
Vessilità→vestibilità, pinza/pinze→pince, cartomodello→cartamodello, centravanti→centro davanti, drittofilo→diritto filo, balsa→balza, arrecciatura→arricciatura, inguide/inguino→inguine, fondocamba→fondogamba, «taglia 142»→42, «3,5 mm»→3,5 cm, «alla tua»→«alla turca», «15,3»→«13,5» cm, e tolti i riempitivi («ehm», «um», «eh», «uh»). I file originali non sono stati toccati. **Le card sono corrette con un dizionario di errori noti, non riletto tutto a mano**: possono restare errori del riconoscimento.

## 7. Immagini
- Acquerelli: 12 generati dalla master (`immagini.json`), usati interi, senza tagli, nei fondi 1376×768. Nessuna foto o ritratto di persone, nessuna immagine presa dal web da me.
- Cartamodelli: SVG dei supporti (vettoriali).

## 8. Tabelle di fine pezzo della prof (§2.2)
Taglio sempre nelle pause, su frase intera (controllato sulla trascrizione). **Il rapporto per i pezzi più lunghi propone tagli solo se Sara li vuole: non ne ho fatti oltre alle pause lunghe accorciate (28 pause oltre 1,2 s portate a 0,6 s, solo tra due frasi).**

### Parte 1
| pezzo | inizio (parole) | fine (minuto sorgente) | ultime parole | frase finita |
|---|---|---|---|---|
| P1intro | Dopo aver parlato di tutte le | 2:30 | …Il pantalone può avere diverse denominazioni. | sì |
| P1a1a | E questa denominazione deriva in sostanza | 5:26 | …della gonna, i nostri standard si relazioneranno sempre. | sì |
| P1a1b | Alla stessa taglia e quindi alla | 11:19 | …pure i modelli di bermuda molto più ampi. | sì |
| P1a2a | Nel momento in cui invece parliamo | 15:41 | …che parte da terra fino al suo sviluppo. | sì |
| P1a2b | Questo modello quindi si caratterizza proprio | 19:36 | …altezza e come lunghezza il doppio della semicirconferenza. | sì |
| P1a3a | Per quanto riguarda la realizzazione dei | 24:31 | …tasche, della controtasca, dei passanti e così via. | sì |
| P1a3b | Arriviamo così ai pantaloni lunghi, tasca | 28:49 | …che richiederà l'inserimento della bottoniera e della controbottoniera. | sì |
| P1a4 | I pantaloni lunghi da odalisca invece | 33:27 | …elementi per avere appunto questi pantaloni a odalisca. | sì |

### Parte 2
| pezzo | inizio (parole) | fine (minuto sorgente) | ultime parole | frase finita |
|---|---|---|---|---|
| P2b1 | Per quanto riguarda i pantaloni lunghi | 37:37 | …linea molto morbida caratteristica del pantalone alla turca. | sì |
| P2b2a | Arriviamo quindi ai pantaloni diciamo più | 40:53 | …pinocchietto di avere appunto, ripeto, questa linea affusolata. | sì |
| P2b2b | Arriviamo quindi ai nostri pantaloni alla | 43:26 | …questa linea affusolata particolare anche del pantalone capri. | sì |
| P2b3a | Arriviamo così ai pantaloni bermuda sopra | 46:47 | …il nostro pantalone in maniera anche molto decorativa. | sì |
| P2b3b | Vediamo invece il bermuda con balza. | 53:17 | …Caratteristico appunto del pantalone bermuda con balze. | sì |
| P2b4a | Infine arriviamo ai nostri pantaloncini corti. | 57:55 | …Arriviamo infine ai pantaloncini con pannello a portafoglio. | sì |
| P2b4b | Questi hanno una linea morbida e | 64:00 | …diversi modelli rispetto appunto ai diversi indumenti richiesti. | sì |

## 9. Controlli
**Fatti e arrivati in fondo:**
- `controllo_rapido.py` su entrambe le Parti: **ESITO OK** (nessuna pausa muta oltre 2,5 s, nessuna scheda con fasce, nessun nome della docente nel piè di pagina, nessuna schermata ferma oltre 3 minuti). Fogli: `foglio_fotogrammi_*.jpg`.
- `controllo_finale.py`: scatto del quiz 0,0 s (4/4 per Parte); durata e fotogrammi coerenti (letti: 2703.100000,81093 e 2514.633333,75439); volume del parlato −15,6 LUFS.
- Timbro della voce (acuti sopra 4 kHz contro tutto sopra 100 Hz): **−16,0 dB sull'originale, −17,3 dB sul video** (introduzione Parte 1, misurato su 149 s): dentro la fascia −9…−20. **Misurato solo sull'introduzione**, non su ogni Parte.
- Agente separato (non ha montato la lezione): ha guardato i fogli, i json, le tabelle, il VTT e la dispensa (senza aprire i video). Difetti trovati e **corretti**: scheda dello spiegone (bianca, card tagliate) rifatta in blu scuro; cartamodelli tagliati ai bordi, ora ritagliati nello spazio vuoto tra le figure; scritte dei numeri; decimali dei quiz con il punto (ora virgola); manca la verifica nella scheda (aggiunta).
- Numeri sullo schermo e nei sottotitoli in cifre (le voci li dicono in lettere).

**NON verificato o non a posto:**
- **Fermi immagine del docente:** `controllo_finale` segnala molti intervalli di 1 s o più (freezedetect molto sensibile sull'intero fotogramma). Misurando **solo il tondo** della prof, sia sull'originale sia sul video, **non risultano fermi** (0 intervalli): il tondo è sempre il suo video, non un fotogramma ripetuto. Il segnalatore sull'intero schermo non lo distingue dalla slide ferma.
- **Sottotitoli:** 546 e 523 blocchi (2 sovrapposti nella Parte 1, 0 nella 2); l’attacco sulla voce entro 0,3 s è verificabile solo su 15–18 blocchi e risulta 44% (Parte 1) e 73% (Parte 2): i blocchi dei pezzi della prof sono divisi in proporzione ai caratteri della card, non parola per parola. **Da migliorare**, non bloccante.
- Sincronismo labbra-voce entro 0,04 s: **non misurato**. Video e audio di ogni pezzo vengono dagli stessi spezzoni, quindi non dovrebbero scostarsi, ma non l'ho misurato.
- Bordo giallo a ±1 s dalla frase (10 punti sulla trascrizione): non controllato.
- «Già visto» e sigle rispiegate: guardati a campione dai fogli.
- Pronuncia dei nomi stranieri e bordi delle voci Kore: controllo della master (`controllo_voci.json`); non riascoltati da me.
- Il controllo al millesimo dei cartamodelli: vedi §4.
- Card della prof lunghe: alcune card della prof sono lunghe (fino a 9 righe, circa 60 s) perché la frase del docente è lunga; non spezzate per non cambiare le sue parole. **Non bloccante** (§12).
- Il testo invisibile della dispensa usa un carattere standard (Helvetica non incorporato), solo per lo strato nascosto.

## 10. File consegnati
- `Laboratori_Lez4_Parte1_1080p.mp4`, `Laboratori_Lez4_Parte2_1080p.mp4` a pezzi da 90 MB con `*.sha256`.
- `Laboratori_Lez4_Parte1.vtt`, `Laboratori_Lez4_Parte2.vtt` (sottotitoli, spenti all'avvio).
- `timeline_Parte1.json`, `timeline_Parte2.json`, `scheda_pubblicazione_Parte1.json`, `scheda_pubblicazione_Parte2.json` (con la verifica).
- `Dispensa_Laboratori_Lez4_Parte1.pdf`, `Dispensa_Laboratori_Lez4_Parte2.pdf`: A4 orizzontale, identiche al video (un fotogramma per slide), copertina con **solo materia e titolo**, piè di pagina materia + numero, strato di testo invisibile. Nella Parte 2 la prima pagina è lo spiegone (nel video viene prima della copertina).
- `foglio_fotogrammi_*.jpg`, `controllo_rapido_*.json`, `*.controllo.txt`, `*.miniature.jpg`.
- `quiz_P1.json`, `quiz_P2.json`, `quiz_tutti.json`.
- `figure_controlli/` (rapporti dei supporti sui capi).

## 11. Tempi
Non rispettato il limite di 2 ore e mezza per lezione (§13): la lezione è doppia (due Parti), con 13 cartamodelli montati e voci/acquerelli prodotti dalla master. Lo avevo scritto alla master.

## Aggiornamento 28/12 · Coda «Compiti» (Parte 2, ultima Parte)
- **Cosa c'è ora in fondo:** sigla finale del kit (5 s, con l'avviso dei diritti), poi l'intro «Compiti» (3,9 s, jingle `titolo.wav`), poi i compiti della prof uno alla volta con bordo e pallino gialli, letti dalla voce Kore `COMPITI` della master (parole esatte, tempi dalla trascrizione della voce), poi la riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», a voce e sullo schermo. Mai il nome della prof.

- **Testi:** i compiti sono quelli di `mappe/compiti_altre_lezioni.json` (ramo `mappe-caputi-27-12`), identici; stesso testo in `compiti.json`. Sulla scheda sono scritti come nel json; nella voce numeri e sigle sono quelli del testo inviato alla master. Voce non riascoltata da me: la master l'ha trascritta e confrontata (r 0,95–1,00).
- **Montaggio:** nessun rimontaggio. Il video consegnato è copiato così com'è e la coda è accodata (x264 veryfast CRF 19, AAC 192k 48 kHz, stessi parametri). Durata 42:44.7, fotogrammi 76941 (= durata × 30), 166 MB. Pezzi da 90 MB e sha256 rifatti.
- **Controllo rapido sul video nuovo: ESITO OK.** -16.0 LUFS, picco -2.6 dBTP, nessun errore. Foglio dei fotogrammi guardato (ultimo fotogramma: scheda compiti con bordo giallo).
- **Timeline, scheda di pubblicazione e sottotitoli** rigenerati: `timeline_Parte2.json` con CI/CO/CH, durata misurata sul file nuovo, `.vtt` con i blocchi dei compiti e della riga finale in fondo.
- **Non fatto / non verificato:** dispensa A4 e PDF delle mappe non rigenerati (la dispensa non ha le pagine dei compiti); le slide dei compiti non hanno «Pagina N» nel piè di pagina (c'è solo la materia); controllo dell'agente separato non ripetuto; la voce della coda non è stata riascoltata da me.
