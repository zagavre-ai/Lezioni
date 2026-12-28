# RAPPORTO DI REVISIONE · Storia dell'arte V · Il Realismo (rifacimento con il modello approvato)

Consegna sul ramo `revisione-storia-arte-V-lez03`, cartella `consegna/`. File nuovi con `_v2` dove ne esistevano di vecchi (bozza del 23/11: foglio, json e dispensa/mappe provvisori, ora tolti). Video a pezzi da 90 MB (`.part00`, `.part01`…): si ricompongono con `cat StoriaArte_Lez3_Parte1_1080p.mp4.part* > StoriaArte_Lez3_Parte1_1080p.mp4` e si controllano con il `.sha256` (il primo hash è quello del file intero).

## Versione v3 (correzioni della master, 11/12 22:41)
Corretti solo i punti elencati; il resto è invariato (solo ricodificato).
1. **Mappe** (Francia, Italia, mappa finale): titolo-domanda intero sotto il logo (46 px), legenda BES in alto a destra a 28 px (prima 21), mappa spostata sotto il titolo; testo dei riquadri e delle didascalie sempre a 34 px o più (nessuna scritta sotto i 34 px); il piè di pagina è stato abbassato per far entrare tutto. Le mappe si costruiscono ancora ramo per ramo e restano intere a fine voce.
2. **Schede blu** (pillole P1 8:38, 21:00, 43:38; P2 17:18, 31:21; schede dei quiz e della verifica): titolo, filetto giallo e sottotitolo ora sono in un unico blocco in fila; il filetto sta sotto l'ultima riga del titolo, anche con 2 o 3 righe, e il sottotitolo sotto il filetto.
3. **Approfondimenti**: l'immagine sta dentro un pannello con margine di 18 px, non tocca più il bordo (Crystal Palace, Macchiaioli e le altre).
Audio della Parte 2: stesso limitatore di picco della v2 (−16,4 LUFS, −1,9 dBTP). Controllo rapido rifatto: ESITO OK per entrambe le Parti, nessuna schermata uguale oltre 3 minuti. Dispense e PDF delle mappe rigenerati con le stesse correzioni (`_v3`). Verificato a vista sui fotogrammi delle pillole, dei quiz, delle mappe e degli approfondimenti; non rivisti uno per uno tutti gli altri minuti.

## Struttura
Due Parti. **Parte 1** = argomenti 1–3 (44:31). **Parte 2** = argomenti 4–5 (35:14), si apre con lo spiegone della Parte 1 (voce SPIE) dopo la sigla; glossario, ripasso finale, mappa finale, verifica di sbarramento (10 domande dall'Excel del docente, soglia 80%, identiche a `verifica_finale.json`), sigla finale, intro «Compiti» e compiti (voce COMPITI) sono solo in fondo alla Parte 2.
In ogni argomento: scheda titolo + jingle, docente (riquadro 4:3 con fascia gialla) con slide sincronizzate, approfondimento animato con voce Kore e immagini HD, pillola con jingle, quiz da 5 domande. Mappe del docente ridisegnate in vettoriale, costruite ramo per ramo con la voce, solo per gli argomenti 4 (Francia) e 5 (Italia): per gli argomenti 1, 2, 3 il docente non ha fatto mappe e si chiudono con la pillola.
Copertina con voce INTRO senza riquadro del docente; introduzione del docente 1:11 (limite 3 min).
Nell'argomento 1 l'approfondimento è inserito a metà della spiegazione del docente (dopo «…nel corso del lungo secolo diciannovesimo.»), per non avere la stessa schermata oltre 3 minuti: il docente è comunque tagliato solo tra due frasi.

## Misure sui video finali
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | 44:30,9 (2670,90 s) | 35:13,9 (2113,87 s) |
| Fotogrammi / durata×30 | 80127 / 80127 | 63416 / 63416 |
| Formato | 1920×1080, 30 fps, x264 veryfast, AAC 48 kHz ~190 kb/s | idem |
| Peso | 380,4 MB (CRF 22) | 291,5 MB (CRF 22) |
| Volume | −16,2 LUFS, picco −2,3 dBTP | −16,4 LUFS, picco −1,9 dBTP |
| Pause mute oltre 2,5 s | 0 | 0 |
| Timbre (>4 kHz meno >100 Hz) | originale −17,3 dB, finale −17,7 dB | originale −17,9 dB, finale −16,3 dB |
| Scarto labbra/voce (inviluppo, 6 s) | max 0,010 s | max 0,012 s |
| Scatto jingle quiz | 0,000 s su Q1–Q3 | +0,005 s su Q4, Q5, Verifica |
| Controllo rapido | ESITO OK | ESITO OK |
Con le voci nuove la Parte 2 usciva a +1,9 dBTP di picco vero (dopo l'AAC): ho rifatto solo l'audio dal file prima della codifica con un limitatore di picco (0,72) e +0,9 dB di guadagno, e l'ho rimontato sul video senza ricodificarlo (−16,4 LUFS, −1,9 dBTP).
Nota: la Parte 1 a CRF 20 pesava 477 MB (oltre i 400): entrambe le Parti sono codificate a CRF 22 (non 19: con 19 la Parte 1 supera i 400 MB). Dopo il primo controllo ho ricodificato la Parte 1 (approfondimento 1 a metà argomento, per evitare una schermata uguale oltre 3 minuti) e la Parte 2 (tolta la scritta «MAPPA DEL PROFESSORE» dal piè di pagina delle mappe: ora solo la materia); i file consegnati sono questi ultimi, controllati dopo l'ultima codifica. Le Parti durano meno di 50 minuti: con il solo materiale del docente (video di 79 min complessivi, tagliati i vuoti) non si allunga né si inventa (CLAUDE.md §3.6); la lezione non entra in una sola Parte (>65 min), quindi due Parti da 44 e 35 minuti.

## Tagli del docente: fine e inizio di ogni pezzo
Parte 1:
| pezzo | minuto fine | ultime parole (trascrizione) | frase finita |
|---|---|---|---|
| D0 | 1:46.9 | …in particolare. | sì |
| A1a | 4:33.8 | …in generale nel corso del lungo secolo diciannovesimo. | sì |
| A1b | 8:32.7 | …in Italia come movimento artistico, letterario e culturale. | sì |
| A2 | 19:53.8 | …Un passaggio urbanistico dal volto nuovo, appunto. | sì |
| A3 | 42:24.8 | …a seconda poi delle città e dei casi. | sì |
Parte 2:
| pezzo | minuto fine | ultime parole (trascrizione) | frase finita |
|---|---|---|---|
| A4 | 15:24.7 | …con una composizione fortemente simbolica ed unitaria. | sì |
| A5 | 29:07.8 | …del realismo. | sì |

Inizio di ogni pezzo (sempre su inizio frase, 0,15 s prima…): D0 «Buongiorno e benvenuti alla lezione sul realismo», A1a «Allora, prima di tutto capiamo che cos'è…», A1b «Vediamo.», A2 «Sezione dedicata all'architettura del ferro, del vetro…», A3 «Ecco, l'Italia non è esclusa da questo…», A4 «Ma adesso ci spostiamo completamente…», A5 «Ecco, il realismo nasce in Francia, ma…».
Le frasi sono quelle della trascrizione automatica (VAD): «sì» significa che l'ultima frase termina con punto nella trascrizione e il taglio cade in una pausa. Non ho riascoltato a mano i 7 bordi.

## Sincronia card (10 punti, `tabella_sincronia_card.md`)
Card accesa entro ±1 s dall'inizio della frase del docente in tutti i 10 punti campionati (scarti da +0,05 s a −0,85 s: la card si accende leggermente prima della frase).

## Voci Kore (della master)
Montaggio rifatto con le voci rigenerate dalla master l'11/12 (ramo `voci-storia-arte-V-lez03`, 26 wav, stessi testi). Controllo mio (trascrizione automatica e bordi): bordi iniziali e finali 0,000 su tutte le voci (limite 0,03), trascrizione coerente con i testi (somiglianza 0,80–1,00; la più bassa, R5 e S5, per i nomi stranieri trascritti male dal riconoscitore). Numeri e anni scritti in lettere nei testi.
**Non verificato:** la pronuncia dei nomi stranieri (Millet, Daumier, Courbet, Barbizon, Haussmann, boulevards, plein air, Garnier, Honoré, Jean-François, Fontainebleau…) perché il riconoscimento automatico li trascrive in modo approssimativo: serve l'ascolto della master. Nei sottotitoli e sullo schermo i nomi sono scritti nella forma corretta.

## Immagini e fonti
Opere da Wikimedia Commons, 1920 px sul lato lungo, fornite dalla master (`FONTI.md`):
| File | Commons | Licenza |
|---|---|---|
| 01_Nash_Royal_Pavilion_Brighton.jpg | [File:The Royal Pavilion Brighton UK.jpg](https://commons.wikimedia.org/wiki/File:The_Royal_Pavilion_Brighton_UK.jpg) | CC BY-SA 3.0 |
| 02_Millet_Angelus_1857-59.jpg | [File:Jean-François Millet (II) 001.jpg](https://commons.wikimedia.org/wiki/File:Jean-Fran%C3%A7ois_Millet_(II)_001.jpg) | Public domain |
| 03_Lega_Il_pergolato_1868.jpg | [File:Silvestro lega, il pergolato, 02.jpg](https://commons.wikimedia.org/wiki/File:Silvestro_lega,_il_pergolato,_02.jpg) | CC BY-SA 4.0 |
| 04_Signorini_Sala_delle_agitate_1865.jpg | [File:(Venice) Telemaco Signorini - La sala delle agitate al Bonifacio di Firenze - Museo d'arte moderna.jpg](https://commons.wikimedia.org/wiki/File:(Venice)_Telemaco_Signorini_-_La_sala_delle_agitate_al_Bonifacio_di_Firenze_-_Museo_d%27arte_moderna.jpg) | CC BY-SA 4.0 |
| 05_Daumier_La_lavandaia_1863.jpg | [File:Honoré Daumier 016.jpg](https://commons.wikimedia.org/wiki/File:Honor%C3%A9_Daumier_016.jpg) | Public domain |
| 06_Lega_Lo_stornello_1867.jpg | [File:Silvestro Lega - Il canto di uno stornello - 1868.jpg](https://commons.wikimedia.org/wiki/File:Silvestro_Lega_-_Il_canto_di_uno_stornello_-_1868.jpg) | Public domain |
| 07_Borrani_Cucitrici_camicie_rosse.jpg | [File:Women sewing red shirts (1863), by Odoardo Borrani.jpg](https://commons.wikimedia.org/wiki/File:Women_sewing_red_shirts_(1863),_by_Odoardo_Borrani.jpg) | Public domain |
| 08_Fattori_Libecciata_1880.jpg | [File:Giovanni fattori, libecciata 01.jpg](https://commons.wikimedia.org/wiki/File:Giovanni_fattori,_libecciata_01.jpg) | CC BY 3.0 |
| 10_Millet_Spigolatrici_1857.jpg | [File:Jean-François Millet - Gleaners - Google Art Project 2.jpg](https://commons.wikimedia.org/wiki/File:Jean-Fran%C3%A7ois_Millet_-_Gleaners_-_Google_Art_Project_2.jpg) | Public domain |
| 11_Courbet_Atelier_del_pittore_1855.jpg | [File:Courbet LAtelier du peintre.jpg](https://commons.wikimedia.org/wiki/File:Courbet_LAtelier_du_peintre.jpg) | Public domain |
| 12_Courbet_Spaccapietre_1849.jpg | [File:Gustave Courbet 018.jpg](https://commons.wikimedia.org/wiki/File:Gustave_Courbet_018.jpg) | Public domain |
| 13_Daumier_Vagone_terza_classe.jpg | [File:Honoré Daumier (French, Marseilles 1808–1879 Valmondois) - The Third-Class Carriage - Google Art Project.jpg](https://commons.wikimedia.org/wiki/File:Honor%C3%A9_Daumier_(French,_Marseilles_1808%E2%80%931879_Valmondois)_-_The_Third-Class_Carriage_-_Google_Art_Project.jpg) | Public domain |
Le altre immagini (Crystal Palace, Étoile, Galleria, Opéra, Mole, Pedrocchi, rotonda, vedetta, toilette, schizzi) sono prese dal PDF del docente alla massima risoluzione e migliorate (ingrandimento, pulizia, nitidezza; file `*_hd.png`); nessuna foto di persona dal web. Sernesi, *Tetti al sole*: non trovato su Commons, usato il ritaglio dal PDF delle mappe del docente. Lega, *Lo stornello*: Commons lo data 1868, il docente 1867 (resta 1867).

## Anomalie nel materiale del docente (riportate come le dice, da portare a Sara)
- Il titolo dell'ultima slide, «Il Realismo italiano: Honoré Daumier e i Macchiaioli», mette insieme Daumier (francese) e il Realismo italiano; la slide cita *Il vagone di terza classe* (di Daumier) sotto «Il Realismo in Italia».
- Nella trascrizione il docente dice «Berlizon», «Osmond», «Dumier», «Misola»: nei testi e nei sottotitoli sono scritti Barbizon, Haussmann, Daumier, Zola.
- Il PDF dice «Teatro dell'Opera di Parigi»: nelle immagini è mostrato il Teatro dell'Opéra (Garnier), come nel dire del docente.
- Date: Eclettismo «tra il 1845 e il 1900», Haussmann «dal 1853»: riportate come le dice il docente, senza controlli.

## Refusi corretti nelle nostre slide
Nessun refuso trovato nelle card del PDF del docente; negli errori della trascrizione automatica (nomi propri) corretti solo i sottotitoli (`.vtt`). Nelle immagini HD aggiunte da noi non ci sono scritte.

## Cosa NON è stato verificato
- Controllo §11 con agente separato (leggero, solo su fogli, json e rapporto): nessun difetto bloccante; tolto il piè «MAPPA DEL PROFESSORE». Restano non dimostrabili da quei file: sigle, schede Q1–Q3, glossario, mappa finale, parole esatte dei compiti. Controllo rapido ufficiale rifatto dopo l'ultima codifica: ESITO OK per entrambe le Parti. I fogli hanno 20 fotogrammi (24 sono i minimi del §11 ma il foglio è quello prodotto dallo strumento).
- `verifica_finale.json` è il file della v1: l'ho confrontato con l'Excel del docente (10 domande identiche), quindi resta.
- Pronuncia dei nomi stranieri nelle voci Kore (sopra).
- I sottotitoli `.vtt` sono generati dalla trascrizione con correzioni dei nomi; non riletti per intero.
- Dispensa (A4 orizzontale, 50 e 51 pagine) e PDF delle mappe: generati dagli stessi fotogrammi del video con testo invisibile; non riaperti pagina per pagina. Copertina: solo materia e titolo.
- Quiz e verifica: domande dall'Excel del docente; nel video compaiono come schede, le domande interattive sono nel json della pagina della lezione.
- Sincronia labbra misurata sull'audio (inviluppo), non a vista su ogni pezzo.

## Correzioni 28/12
Solo la Parte 1 è toccata (video `StoriaArte_Lez3_Parte1_1080p_v4.mp4`, a pezzi da 90 MB con sha256). La Parte 2 resta quella della v3, invariata.

**BLOCCANTE [P1 39:52-41:44] «La Mole Antonelliana» con la foto di un altro edificio — verificato, vero e corretto.** Nel video l'immagine «Mole» era in realtà la foto del Caffè Pedrocchi / Pedrocchino di Padova (scambio dei due file `*_hd.png` tratti dal PDF). Nel PDF del docente (`LEZIONE.3.pdf`, release `storia-arte-V-lez03`) la foto giusta c'è: «Alessandro Antonelli, Mole Antonelliana, 1862-89, Torino» (588×647 px), accanto a «Giuseppe Jappelli, Pasticceria detta Il Pedrocchino e Caffè Pedrocchi, Padova». Usata la foto del docente, ritagliata dalla didascalia, senza ingrandimenti (nelle schede è mostrata a 1:1 o ridotta).
Scene corrette (minuti sulla v4):
- 38:15-39:05 slide «Il Caffè Pedrocchi e la Mole Antonelliana»: le due foto erano scambiate rispetto alle didascalie (a sinistra la Mole con la didascalia Jappelli/Pedrocchi, a destra il Pedrocchi con la didascalia Antonelli/Mole). Ora a sinistra Pedrocchi, a destra la Mole. (Stessa scena, stesso difetto: corretta anche se non elencata.)
- 39:05-42:07 slide «La Mole Antonelliana» (foto al centro, poi a sinistra con la card «Muratura e tiranti in ferro»): ora la Mole di Torino.
- 42:35-42:58 approfondimento «Nell'800 l'Italia cambia» (la stessa foto sbagliata): ora la Mole.
**Fonte:** foto del docente (PDF sopra). **Wikimedia Commons non usato:** l'API di Commons ha risposto 429/«too busy» per tutto il lavoro e il dominio delle miniature è bloccato dal proxy; poiché la foto del docente è quella giusta e il CLAUDE.md §3.8 chiede di partire dal materiale del docente, ho usato quella. Se serve una versione più grande, va presa da Commons dalla master (risoluzione della foto attuale: 588×647, adeguata ai 594 px con cui è mostrata).
**Come:** niente rifacimento del montaggio. Ricodificati solo 287 s (da 38:12,6 a 42:59,9, x264 veryfast CRF 21, GOP chiuso da 60) con la sostituzione delle sole zone delle foto (pannello, bordo, ombra), comprese le dissolvenze di entrata e uscita delle scene (la miscela tra scena prima e dopo è ricostruita fotogramma per fotogramma, webcam e testi non toccati). Il resto del video e l'audio sono copiati bit a bit dalla v3 (taglio su fotogrammi chiave, nessuna ricodifica). Fotogrammi 80127 = durata×30; durata 2670,9 s identica; peso 380 MB.
**Dispensa:** le 4 pagine del PDF con la foto sbagliata (pagine 51, 53, 55 e 58 del file: slide «Il Caffè Pedrocchi e la Mole», «La Mole Antonelliana» due volte, approfondimento) sono rifatte con la stessa sostituzione (`Dispensa_Storia_arte_V_Lez3_Parte1_v4.pdf`, testo invisibile intatto; le altre 57 pagine invariate). Controllate a vista le 4 pagine; non riguardate le altre.
**Parte 2:** il ripasso iniziale (spiegone) non usa questa foto (guardato un fotogramma ogni 4 s); non toccata.
**Non verificato:** pronuncia delle voci (come nella v3); ascolto dei bordi di taglio sulle giunzioni a 38:12 e 43:00 (verificata solo la continuità dei timestamp e il conteggio dei fotogrammi); le dissolvenze sono state controllate a vista su fotogrammi campione, non tutte.
**Controllo rapido sulla v4:** `controllo_rapido.py StoriaArte_Lez3_Parte1_1080p_v4.mp4 "Il Realismo"` → **ESITO OK** (LUFS −16,2, picco −2,3 dBTP, nessuna pausa muta, nessuna fascia, nessuna schermata uguale oltre 3 min, titolo in copertina). Foglio dei fotogrammi guardato: a 39:52 e 41:43 la Mole di Torino. Audio identico alla v3 (md5 dello stream uguale). Nota tecnica: il controllo si bloccava su `tesseract` con la macchina carica; funziona con `OMP_THREAD_LIMIT=1`.
