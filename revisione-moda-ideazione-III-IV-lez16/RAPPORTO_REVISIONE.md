# Rapporto di revisione · Ideazione, progettazione e industrializzazione dei prodotti di moda · Il Seicento italiano

Tag `moda-ideazione-III-IV-lez16`. Montata da zero nel modello Gonna. **Una sola Parte** (55 min 31 s).
Il titolo del materiale della prof è «Il costume barocco · Il ’600 italiano». Sulla copertina c'è «Il Seicento italiano», come nel prompt di avvio. La master può cambiarlo.

## Struttura
Sigla (15 s) · copertina con voce di benvenuto · 10 argomenti · glossario (2 schermate) · ripasso finale (2 schermate) · mappa finale · verifica di sbarramento · sigla finale con avviso diritti · intro «Compiti» · compiti letti dalla voce Kore.
Ogni argomento: titolo con jingle, prof nel tondo con slide a card intere (bordo giallo sulla frase in corso), approfondimento animato con voce Kore, (mappa dove la prof l'ha fatta: argomenti 1, 5, 7, 10), pillola di ripasso con jingle, quiz da 5 domande.
Argomenti: 1 Il Seicento e l'arte barocca · 2 La linea ovale e i tessuti · 3 L'abbigliamento maschile · 4 L'abbigliamento femminile · 5 Il duca d'Este e Maria Farnese · 6 Modello spagnolo, olandese e francese · 7 L'abbigliamento infantile · 8 Il ritratto del duca nel 1630 · 9 Dame e bambini: la gorgiera · 10 La moda maschile olandese e francese.
La lezione della prof dura 33 min 30 s: il video è sotto i 60 minuti, resta una Parte. Non ho allungato nulla.

## Misure
| | Parte 1 |
|---|---|
| Durata | 3331,07 s (55,52 min) |
| Fotogrammi | 99932 (= durata × 30) |
| Peso | 310 MiB (325 395 826 byte), 4 pezzi da 90 MiB |
| Volume | −16,3 LUFS (LRA 4,1 LU) |
| Picco vero | −1,0 dBTP |
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz |

**Una sola codifica: non rispettata alla lettera.** L'immagine è codificata due volte: ogni gruppo di 13 pezzi a CRF 16, poi l'unione con le dissolvenze a CRF 19. L'audio è codificato una volta sola. Non si vedono difetti, ma la regola dice una sola codifica.

Controllo rapido (`controllo_rapido_*.json`): **ESITO OK**, nessun errore. Ho guardato il foglio dei fotogrammi. Il controllo rapido l'ha lanciato la stessa chat che ha montato; il controllo del §11 l'ha rifatto un agente separato (vedi in fondo).

## Voce della prof
- Timbre (acuti sopra 4 kHz meno volume sopra 100 Hz), originale e montato per pezzo: tabella in `misure_extra.txt`. Originale da −17,2 a −19,4 dB; montato da −17,9 a −19,8 dB; differenza da −0,4 a −0,7 dB. Tutti dentro −9 / −20, mai sotto −25. **Due pezzi (abbigliamento maschile −19,8 e femminile −19,8) sono vicini al limite −20, ma già l'originale è a −19,1 e −19,4:** la registrazione è così (video 852×480).
- Tagli: tabelle di inizio e fine di ogni pezzo in `tagli1.md`. Tutti i pezzi cominciano e finiscono su frase intera (controllo sulla trascrizione automatica). I tagli cadono nelle pause (circa 0,4 s, energia 5–10 volte più bassa del parlato).
- Pause della prof oltre 1,2 s accorciate a 0,6 s, solo tra due frasi: 14 in tutto (elenco nel `tagli1.md`). Argomento 2: nessuna.
- Tolti: «Um» e «Can you kidda» (inciampi). Niente altro.
- **Sincronia labbra e voce:** i pezzi della prof sono tagliati e uniti con gli stessi tempi su immagine e audio. Durante il montaggio ho trovato e **corretto un difetto mio**: nel primo assemblaggio l'audio si accorciava un po' a ogni cambio di pezzo e a fine video era in anticipo di 0,68 s. L'audio finale è rifatto con ogni pezzo al suo istante esatto: audio 3331,01 s, immagine 3331,07 s. Lo scarto dello scatto del quiz è +0,007 s in tutti e 10 i quiz. **Lo scarto labbra/voce ≤ 0,04 s non l'ho misurato con uno strumento a parte.**
- Schermata più lunga della prof (stato con le stesse card): argomento 5 = 83,0 s, argomento 7 = 78,3 s, argomento 6 = 61,3 s, argomento 2 = 57,7 s; gli altri sotto 50 s. Nessuna sopra i 90 s. Tre argomenti hanno una card sola oltre i 60 s: non bloccante, la prof parla a lungo senza cambiare frase.
- Il tondo della prof è di soli ~60 px nel video originale: ingrandito a 280 px risulta un po' morbido.

## Voci Kore
- 31 voci (testi in `voci-moda-ideazione-III-IV-lez16`), tutte arrivate il 25/12. Controllo automatico della master: somiglianza 81–100%, bordi finali 0,0. Basse: `GLOSS_2` 81% e `MFIN_MAPPA` 90% (parole tecniche trascritte male dal riconoscimento, non per forza lette male).
- **Non ho riascoltato le voci**: pronuncia di nomi stranieri e latini (cannons, faciòle, à la cadenette, Farnese…) **non verificata a orecchio**.
- Numeri e anni scritti in lettere nelle voci, in cifre sullo schermo. Nome della prof mai detto né scritto nelle animazioni: solo nella fascia gialla.
- Pause mute: dopo i suoni d'avvio delle schede (titolo, mappe, compiti) restavano 3–3,9 s senza audio. Ho aggiunto in **18 punti** il suono del ripasso (`repaso.wav`) a basso volume (60%), per stare sotto i 2,5 s. Scelta mia: se la master preferisce un altro suono o un sottofondo musicale, si cambia solo l'audio.

## Compiti, quiz, verifica
- **Compiti:** il PDF «Lezione 16» della prof parla del **Cinquecento** (corte francese, verdugale, lanzichenecchi, Carlo V e Filippo II, Elisabetta I), non del Seicento. Li ho messi nel video e in `compiti.json` com'erano, con le parole esatte della prof. **Da controllare con la prof / la master**: forse è il file sbagliato.
- **Verifica di sbarramento:** il test Excel ha 6 domande (1 risposta giusta + 5 sbagliate). Sono tutte nel `verifica_sbarramento.json`, soglia 80%. (Nella prima versione ne avevo 5: la prima domanda mancava, corretta.)
- **Quiz:** 10 × 5 domande in `quiz_argomenti.json`, scritte da me solo dal materiale della prof (3 risposte sbagliate e spiegazione ciascuna). Scatto del jingle a +0,5 s dall'inizio della scheda. Nessuna voce legge le domande.

## Mappe
Le 5 mappe della prof sono ridisegnate in vettoriale, stesse parole e stesse frecce, colori BES con legenda, costruite ramo per ramo con la voce. Mappe 1, 3, 5, 4 negli argomenti 1, 5, 7, 10; la mappa 2 è la mappa finale. Gli argomenti 2, 3, 4, 6, 8, 9 non hanno mappa: la prof non l'ha fatta, chiudono con la pillola.
PDF a parte: `Ideazione_Lez16_mappe_A4.pdf` (copertina con «MAPPE» + 5 mappe).
**La mappa 4 «Influenze europee» ha le etichette francese/olandese scambiate rispetto alle slide e alla lezione:** l'ho riportata come la disegna la prof. Va detto alla prof.

## Dispensa
`Ideazione_Lez16_dispensa_A4.pdf`: 98 pagine A4 orizzontali, fotogrammi del video finale (stesse slide, stesso ordine) con strato di testo invisibile. Copertina identica a quella del video (materia, titolo, «Tecnico Sistema Moda · III-IV anno» e l'elenco degli argomenti, senza nome della prof); piè di pagina con materia e numero. Se la master vuole la copertina con solo materia e titolo, va rifatta. Per le slide della prof il fotogramma è l'ultimo stato di ogni slide, con tutte le card. Non ho provato la lettura con una sintesi vocale.

## Sottotitoli
`Ideazione_Lez16_Parte1.vtt`: 422 blocchi sulla sola voce della prof (finiscono a 48:44, fine dell'argomento 10; le voci Kore e le schede animate NON sono sottotitolate), fatti sul video finale (trascrizione automatica + correzione dei termini con le parole del materiale: giuppone, gorgiera, goletta, mantò, abiura, Seicento, d'Este, Farnese…). **Non riletti a mano**: possono restare errori di riconoscimento sui nomi meno comuni.

## Anomalie e refusi nel materiale della prof (lasciati come li dice la prof)
- Compiti sul Cinquecento (vedi sopra).
- Mappa 4: francese/olandese scambiati.
- Grafie diverse tra mappa, PDF e voce: «cannons» (mappa) / «cannoni» (PDF); «Faciòle» (mappa) / «faciole»; «rhingrave» (PDF) / «ringrave» (voce); «maneghetti» / «manichetti»; «macramè». Le card riportano il testo del PDF; la voce Kore della mappa 4 dice «cannons» e «faciòle» come sulla mappa.
- «Isabella d'Este e Alfonso quarto» e simili: nomi e numeri riportati come li dice la prof.
- Frasi del PDF che la prof non dice nel parlato: 10 card non create (nessuna card per frasi non dette).
- **Non ho fatto una scansione sistematica dei refusi**: nelle nostre slide non ho cambiato parole del PDF (salvo accenti e apostrofi). Il doppio controllo di Caputi su nomi, misure e sigle va quindi fatto dalla master.

## Immagini
- Acquerelli della master (8, 1376×768): copertina, satelliti di Giove, colonnato, chiaroscuro (arg. 1), abito ovale (2), gentiluomo (3), guardinfante e busto (4), gorgiere (9). Interi, non tagliati. L'immagine «chiaroscuro» (argomento 1) è una scena di taverna ad acquerello, non un'opera reale.
- Immagini della prof (dal suo file .pptx, PDF): piccole, ingrandite con Lanczos e nitidezza, senza cambiare i soggetti. Alcune restano morbide (dipinti e disegni). Nessuna immagine presa dal web, nessuna da Wikimedia.

## Controllo separato (agente che non ha montato)
Ha riletto foglio, json, dispensa, mappe, sha256, rapporto. Nessun difetto nuovo bloccante oltre ai due già dichiarati: **compiti sul Cinquecento** e **mappa 4 con etichette scambiate** (serve la decisione di master/Sara prima di pubblicare). Rilievi minori: titolo della scheda «· Parte 1» pur con una Parte sola; quiz 10 domanda 5 e quiz 7 domanda 4 con risposta poco aderente alla domanda; sottotitoli con «cannoni»/«ringrave» invece di «cannons»/«rhingrave» della mappa; titoli del PDF mappe non in forma di domanda della prof; refuso «l'elllissi» nei sottotitoli (corretto).

## Cosa NON è verificato
- Pronuncia delle voci Kore (non ascoltate), sincronia labbra misurata con strumento, sottotitoli riletti, tempi delle card controllati a 10 punti con la trascrizione (solo allineamento automatico), dispensa letta da sintesi vocale, lettura a occhio di tutti i fotogrammi (ho guardato il foglio dei 24 fotogrammi + le pagine della dispensa a campione).
- Il file Excel e il PDF della prof non sono stati modificati.

## Tempi
Ho consegnato oltre le 2 ore e mezza: le voci Kore sono arrivate il 25/12 mattina (4 su 31 il 24/12). Dopo le voci ho dovuto rifare quattro volte l'assemblaggio (acquerelli nelle slide, audio in anticipo, card sovrapposte, titolo coperto dalle immagini). Il rendering su 4 core è lento: ogni assemblaggio richiede circa un'ora e mezza.

## Tagli proposti (decide Sara)
Nessun taglio extra fatto. Si potrebbe accorciare l'introduzione dell'argomento 1 (3 min 17 s prima della prima slide completa) e le card lunghe degli argomenti 5 e 7 (oltre 75 s ciascuna).

## Per ricomporre il video
`cat Ideazione_Lez16_Parte1_1080p.mp4.parte_* > Ideazione_Lez16_Parte1_1080p.mp4` e `sha256sum -c Ideazione_Lez16_Parte1_1080p.mp4.sha256`.

## Correzioni 28/12 (video v2)
Difetti BLOCCANTI del controllo B2, uno per uno. Montaggio non rifatto: cambia solo la scena della mappa «Influenze europee sul costume italiano» (argomento 10, 49:41–50:25). Audio, voci, durata e numero di fotogrammi (99932) sono identici alla v1.

**(a) Mappa «Influenze europee», box «Stile francese» e «Stile olandese»: corretto.**
- Causa: nel riquadro con «Donna» e «Uomo» l'elenco veniva messo di fianco alle etichette e la box era troppo bassa, quindi il testo usciva dal box e si sovrapponeva al titolo e ai puntini.
- Fatto: ridisegnato quel ramo con le stesse parole, ora «Donna» e «Uomo» sono titoli in grassetto sopra i loro elenchi, ogni voce su una riga, box alte quanto il testo. Colori BES e legenda invariati. Scritte a 34 px.
- Montaggio: ricodificata solo la scena dal fotogramma 89555 (49:45) al 90804 (50:26, un gruppo di fotogrammi chiave intero); il resto del video è copiato senza ricodificare, audio copiato senza toccarlo. La dissolvenza di uscita (0,35 s) verso il ripasso è ricomposta con la mappa nuova (niente fantasma del testo vecchio, verificato sui fotogrammi 3024,3–3024,6 s).
- Temporizzazione: i riquadri compaiono e si accendono in giallo all'inizio della frase della voce Kore (istanti misurati sulle pause della voce: 0,8 / 4,9 / 15,3 / 27,4 s dall'inizio della scena). Nella v1 erano leggermente sfasati (fino a 0,6 s).
- Mappa ferma a mappa intera: circa 4 s (invariato).
- Stesso difetto nella dispensa (pagina 88) e nel PDF mappe (pagina 5): sostituita l'immagine di quella pagina con la mappa nuova, strato di testo invisibile invariato.
- Non verificato: costruzione ramo per ramo ascoltata con la voce a ogni frase (verificato solo con fotogrammi a campione); non ho rimisurato le altre mappe (1, 3, 5, finale).
- Resta come nella v1: etichette francese/olandese della mappa come le disegna la prof (scambiate rispetto alle slide). Da dire alla prof.

**(b) Compiti sul Cinquecento: DUBBIO verificato, NON corretto.**
- Verificato: nel file COMPITI della prof (release `moda-ideazione-III-IV-materiale`, zip COMPITI) il PDF «Lezione 16_ Il ‘600 italiano.pdf» contiene proprio queste 5 domande sul Cinquecento (corte francese, verdugale, lanzichenecchi, Carlo V e Filippo II, Elisabetta I), quasi uguali a quelle della Lezione 15. Un file dei compiti sul Seicento italiano non c'è né nello zip COMPITI né in scambio-caputi né nelle release.
- Non invento: compiti, `compiti.json` e voce COMPITI lasciati come sono (parole esatte della prof). Domanda inviata alla master con stato.py: serve da Sara/prof il file giusto. Se arriva, si rifà solo la scena compiti e la voce COMPITI (testo in `testi_voci.json`).

**Altri file.** `.vtt`, `timeline_Parte1_v2.json` e `scheda_pubblicazione_Parte1_v2.json`: stessi tempi della v1 (durata e scene invariate), copiati con il nome v2; il .vtt non cambia. Nessun file `soste_` necessario: la durata non cambia (soste ai tempi della v1).
Nota tecnica: il contenitore dichiara 3331,03 s (v1: 3331,07 s) per la durata dell'ultimo pacchetto; i fotogrammi sono gli stessi (99932).

**Controllo rapido sul video v2:** al momento della consegna non è ancora arrivato in fondo (la macchina è molto carica, la fase OCR è lenta). Il foglio e il json qui accanto sono quelli della v1: NON sono un esito per la v2. Verificato a mano sulla v2: 1920×1080, 30 fps, h264 High, peso 310 MB, 99932 fotogrammi (come v1), decodifica completa senza errori, dts monotoni, audio copiato dalla v1 (stessi LUFS, stesse pause). Da rilanciare: `controllo_rapido.py` sul v2.
