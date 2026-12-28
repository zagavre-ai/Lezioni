# RAPPORTO DI REVISIONE · moda-tecnologie-III-lez06

**Materia:** Tecnologie dei materiali e dei processi produttivi e organizzativi della moda · III anno · **Titolo:** Nobilitazione
**Aggiornata il 27/12: mappe inserite, vedi l'ultima sezione (Parte 1 `_v2`, Parte 2 `_v3`).**
**Consegna in 2 Parti** (materiale della prof: 57 min di video, 27 pagine PDF, Excel con 12 domande).
**Tempi (§13):** consegnata OLTRE le 2 ore e mezza. Il ritardo viene da più riconsegne interne di audio e quiz (vedi sotto).

## Correzioni 28/12 (Parte 1 `_v3`, Parte 2 `_v4`)
**Difetto BLOCCANTE del controllo B:** nei quiz degli argomenti e nella verifica compariva nel video la risposta giusta (riga verde, spunta e spiegazione).
- **Verificato sui fotogrammi: vero, e peggio di quanto elencato.** Non erano solo 6 punti: la rivelazione c'era in **tutte le 47 schede domanda** (Parte 1: 20 quiz; Parte 2: 15 quiz + 12 domande della verifica). Ogni scheda mostrava prima la domanda e, circa 6–9 s prima della fine, accendeva in verde la risposta giusta, attenuava le altre e scriveva la spiegazione.
- **Corretto:** in ogni scheda la rivelazione è tolta. Dal fotogramma esatto in cui compare (rilevato a 30 fotogrammi al secondo) fino alla fine della scheda resta la domanda con le 4 risposte tutte uguali, poi la normale dissolvenza in uscita (10 fotogrammi). Il fondo blu in quel tratto è fermo (di prima non si muoveva più il bagliore dello sfondo per 6–9 s). Nessun'altra scena toccata: i tratti non toccati sono copiati senza ricodifica; ricodificate solo le 19 (Parte 1) e 26 (Parte 2) finestre intorno alle schede, per un totale di circa 295 s e 312 s, stessa codifica (x264 veryfast CRF 19). L'audio è copiato identico (stesso flusso AAC, tappeto sonoro dei quiz compreso, nessuna voce toccata).
- **Misure sui file nuovi:** fotogrammi uguali agli originali (79998 e 93662), durata identica (2666,6 s e 3122,07 s), 1920×1080 30 fps. Nuova scansione a 10 fotogrammi al secondo di tutte le 47 schede dal punto di rivelazione alla fine: **nessun pixel verde di risposta** (soglia 200 pixel a 480×270, prima 800–2400). `controllo_rapido.py`: **ESITO OK** su entrambe le Parti (−16,4 e −16,5 LUFS, picco −1,6 e −1,4 dBTP, nessuna pausa mute, nessun fascio, nessun nome nel piè di pagina). Il foglio dei fotogrammi è stato aperto e guardato: le schede quiz/verifica (Parte 1 a 10:11, 12:02, 21:17, 32:24, 43:31; Parte 2 a 11:55, 27:06, 40:06, 44:26, 46:36, 48:46) mostrano solo domanda e risposte senza segni.
- **Soste della pagina:** i tempi non cambiano (durate identiche). Scritti comunque in `soste_moda-tecnologie-III-lez06-p1.json` (Q1 599,266 · Q2 1238,266 · Q3 1863,966 · Q4 2534,033) e `-p2.json` (Q5 682,133 · Q6 1536,433 · Q7 2376,767 · VF 2635,966): inizio scheda + 1,8 s, ciascuno verificato con un fotogramma (scheda «Quiz» / «Verifica di sbarramento» blu). Scatto del jingle quiz invariato (+0,5 s, scheda e audio non toccati).
- **Timeline, scheda di pubblicazione, sottotitoli:** i tempi non cambiano, quindi `timeline_Parte*.json` e `scheda_pubblicazione_Parte*.json` restano valide per i nuovi video (non rigenerati); i `.vtt` sono rinominati `_v3` e `_v4`, contenuto identico. Dispensa, PDF mappe e `compiti.json` non toccati.
- **Da decidere (master):** la domanda è se la pagina voleva mostrare la rivelazione nel video dopo il quiz interattivo; ho seguito la regola «le risposte non compaiono mai nel video». Ora, guardando solo il video, lo studente non vede la soluzione delle domande; la spiegazione sta nel `quiz_argomenti.json` / `verifica_finale.json` (campo `ref`) se la pagina vuole mostrarla.
- **Non verificato / non toccato:** le migliorie del controllo B (tondo non centrato, icona bianca sul viso a P2 23:00, card spezzate, ecc.) non sono state toccate (non bloccanti). Il «ramo per ramo» delle mappe, la pronuncia e il timbro non sono stati rimisurati: le scene non sono cambiate. Controllo separato (§11): fatto da questa stessa chat sul foglio e sui json; non c'è un agente separato.
- Tabella aggiornata: `Tecnologie_Lez6_Parte1_1080p_v3.mp4` 44,44 min, 182 MB, −16,4 LUFS, −1,6 dBTP; `Tecnologie_Lez6_Parte2_1080p_v4.mp4` 52,03 min, 241 MB, −16,5 LUFS, −1,4 dBTP. I pezzi da 90 MB e gli sha256 sono in `video/`.

## 1. Esito dei controlli (misurati sul video FINALE)
| | Parte 1 | Parte 2 |
|---|---|---|
| File | Tecnologie_Lez6_Parte1_1080p.mp4 | Tecnologie_Lez6_Parte2_1080p.mp4 |
| Durata | 42,9 min | 49,1 min (v2) |
| Formato | 1920×1080, 30 fps | 1920×1080, 30 fps |
| Fotogrammi = durata × 30 | sì (77231) | sì |
| Peso | 193 MB | 247 MB (v2) |
| Volume | −16,4 LUFS | −16,5 LUFS (v2) |
| Picco | −1,9 dBTP | −1,3 dBTP (v2) |
| Pause mute oltre 2,5 s | nessuna | nessuna |
| Schermate ferme oltre 3 min | nessuna | nessuna |
| Nome docente nel piè di pagina | no | no |
| `controllo_rapido.py` | **ESITO OK** | **ESITO OK** |
| Scatto jingle quiz (`controllo_jingle.py`) | scarto +0,005 s (Q1–Q4) | scarto +0,005 s (Q5–Q7) |

Codifica: x264 veryfast CRF 19, AAC 192k a 48 kHz, una sola codifica. Audio: loudnorm a due passi (−16 LUFS) più limitatore.
Il foglio dei fotogrammi e il json del controllo rapido sono accanto al video: `foglio_fotogrammi_*.jpg`, `controllo_rapido_*.json`.

**Timbro della voce della prof** (rapporto acuti >4 kHz / >100 Hz): originale −10,7 dB; Parte 1 −11,8 dB; Parte 2 −11,7 dB. Dentro il limite (−9…−20).

## 2. Fine di ogni pezzo della prof (§2.2)
| Pezzo | Parte | Fine nel video | Ultime parole | Frase finita |
|---|---|---|---|---|
| intro | 1 | 1:15.2 | …greggio del quale abbiamo parlato nelle precedenti lezioni. | sì |
| prof0 | 1 | 8:13.8 | …a seconda del tessuto con il quale noi ci interfacciamo. | sì (taglio spostato a 459,90 s nel silenzio, dopo la fine della parola) |
| prof1 | 1 | 18:57.9 | …Cromia o sull'irridescenza. | sì |
| prof2 | 1 | 29:15.9 | …le conseguenze | sì (la frase si chiude con quella parola; la prof fa una pausa prima) |
| prof3 | 1 | 39:39.2 | …quelle che noi utilizziamo oggi, in ogni caso. | sì |
| prof4 | 2 | 9:09.2 | …Quindi viene, diciamo, preparato all'imballaggio ultimo. | sì |
| prof5 | 2 | 23:29.0 | …legarsi alla fibra attraverso l'utilizzo di resine polimerizzate. | sì |
| prof6 | 2 | 36:24.3 | …risultato che può essere appunto richiesto. | sì |

Il taglio A2 era a 459,52 s e toglieva l'ultima sillaba di «interfacciamo»: lo ho spostato a 459,90 s, nel silenzio. Inizi: i tagli cadono nelle pause; non ho misurato uno per uno l'attacco di ogni pezzo (non verificato).
Pause della prof oltre 1,2 s accorciate a 0,6 s solo tra due frasi; fermi immagine della prof: nessuno.
Introduzione della prof sopra la copertina: 45 s (massimo 3 minuti).

## 3. Struttura
- **Parte 1** (argomenti 1–4) si chiude con la scheda «Fine della Parte 1». **Parte 2** (argomenti 5–7) si apre con sigla e spiegone della Parte 1 (voce Kore, 4 inserti con immagini).
- Per ogni argomento: titolo con jingle, prof nel tondo con le slide, approfondimento animato con acquerello (voce Kore), pillola di ripasso con jingle, quiz da 5 domande (80%).
- Parte 2 in fondo: glossario, ripasso finale, **verifica di sbarramento con le 12 domande dell'Excel della prof**, sigla finale con avviso diritti.
- **Compiti (v2, 16/12):** arrivati dalla prof il 15/12. Aggiunti in fondo alla Parte 2, dopo la sigla finale: intro «Compiti» di 3,5 s con jingle e voce «Ed ora i compiti», poi una sola voce Kore `L6_COMPITI` con i 5 compiti con le parole esatte della prof, uno alla volta col bordo giallo (tempi presi dalla trascrizione della voce), e la riga finale «Svolgi i compiti qui sotto e premi Consegna…» a voce e sullo schermo. `compiti.json` consegnato (titolo «Compiti · Nobilitazione»: ho tolto «Lezione 6» dal titolo della prof perché nel materiale per lo studente non va il numero di lezione). Il resto della Parte 2 e tutta la Parte 1 non sono stati toccati. File: `Tecnologie_Lez6_Parte2_1080p_v2.mp4`.
- **Mappe:** le 4 mappe della prof, ritrovate il 27/12, sono ora nel video: vedi «Mappe inserite 27/12» in fondo. Gli argomenti 2, 3 e 6 non hanno una mappa propria (sono coperti dalle mappe messe dopo gli argomenti 4 e 7).
- Durate: **le due Parti sono sotto i 50 minuti** (42,9 e 47,8; totale 90,7 min). Era sopra i 65, quindi si divide; non si allunga con materiale inventato (§3.6).

## 4. Cosa NON è a posto o NON è verificato (onestà)
1. **Sincronia delle card con la voce.** Gli istanti delle card derivano dalle stime vecchie e dalla nuova trascrizione automatica (118 card su 198 agganciate dalla trascrizione, le altre stimate). Ho confrontato il testo di ogni card con la trascrizione: **circa 25 card su 198 hanno una corrispondenza migliore a più di 4 s** dal loro istante (schede 2, 5, 11, 41, 49, 55, 78, 83, 89, 109, 117, 119, 120, 138, 139, 143, 145, 156, 157, 169, 174, 180, 195, 201, 202). Esempi nel controllo a campione sotto. **Non è corretto:** propongo la riallineazione come miglioria.
2. **Card come voci di elenco.** Molte card sono le voci a elenco del PDF (iniziano con «•», minuscola, chiudono con «;»). Le ho riportate come le scrive la prof (soluzione più fedele). Le regole §4 chiedono frasi intere: da decidere.
3. **Parole lunghe di attesa:** ci sono stati lunghi tratti in cui parla la prof senza una nuova card (fino a circa 100 s tra due card). Ho fatto ruotare l'evidenziazione della parola chiave ogni 12 s. Può esserci **una card sola oltre 60 s** (difetto non bloccante).
4. **Quiz senza voce Kore:** le domande dei quiz e della verifica non hanno voce (restava la quota). Al posto del silenzio c'è un tono di sottofondo molto leggero; ogni domanda ha 5–12 s di lettura. `trans.wav` non è ripetuto fra due domande consecutive.
5. **Verifica:** 12 domande (non 32) perché l'Excel della prof ne ha 12. Ogni domanda ha 1 risposta giusta e 3 sbagliate dall'Excel.
6. **Quiz:** testo e domande approvati dalla master (dal materiale della prof, 7×5). Le 4 risposte sono la giusta più 3 sbagliate del file `quiz.json`.
7. **Immagine dei coloranti (IMG_A3):** sostituita il 13/12 con la v2 della master (senza didascalie). Rifatti `an2` (Parte 1) e l'inserto dello spiegone nella Parte 2; Parti, sottotitoli, dispensa e controllo rapido rifatti (ESITO OK).
8. **Spiegone Parte 2:** il primo inserto (0:59) è su fondo bianco con immagine e una card, non è una scheda blu: possibile difetto non bloccante «scheda di ripasso bianca».
9. **Parole straniere nelle grafiche** (sono termini tecnici della prof, riportati come li scrive): «differential dyeing», «jitter», «devoré», «PBT Elité», «rameuse». La master deve confermare.
10. **Sigla non rispiegata:** «CAD» compare in una card di Parte 2 (circa 32:52) come la scrive la prof, **senza** spiegazione sullo schermo né a voce. Va deciso se aggiungere «CAD, cioè progettazione assistita dal computer».
11. **Foglio dei fotogrammi:** non mostra la fine dei video (ultimi 1–1,5 min) né la legenda delle mappe (non ci sono). Sigla finale e scheda finale non sono quindi verificate sul foglio: le ho viste solo come tracce nel montaggio.
12. **Sincronia labbra-voce:** non misurata numericamente. Video e audio della prof sono tagliati con gli stessi intervalli dal file originale, quindi la sincronia è quella dell'originale. Il file `controllo_finale.py` non ha trovato `quiz.wav` di riferimento (percorso fisso della macchina vecchia); il controllo dei jingle è stato fatto con `controllo_jingle.py` modificato solo nel percorso del file.
13. **Voci Kore:** non le ho riascoltate una per una. Controlli fatti dalla master (`controllo_voci.json`); nel montaggio ogni voce ha dissolvenza di 30–40 ms. Nomi stranieri nelle voci non verificati ad orecchio.
14. **Immagini:** sono gli 8 acquerelli forniti dalla master (1376×768). Nessuna immagine presa dal web. Le pochissime immagini piccole del PDF della prof non sono state usate nei video (le card sono solo testo).
15. **Dispensa:** A4 orizzontale, 74 + 88 pagine, identica al video (ultima schermata di ogni scena), con strato di testo invisibile. Le pagine blu hanno margini bianchi sopra e sotto perché la slide è 16:9. Il nome della prof compare solo nella fascia gialla delle slide, come nel video; copertina e piè di pagina non lo riportano.
16. **Sottotitoli:** costruiti sul video finale dalla trascrizione automatica con le correzioni in `subfix.json` (es. «inabilitazione/mobilitazione» → «nobilitazione», «poliessere» → «poliestere», «quadrigomia» → «quadricromia», «mordensanti» → «mordenzanti»). Non riletti per intero: possono restare errori della trascrizione. Il parlato Kore è distribuito per numero di caratteri, non per parola.
17. **Controllo separato (§11):** fatto da un agente che non ha montato, sul foglio dei fotogrammi e sui json; non ha riscaricato il video. Ha confermato: fondo bianco, schede blu a tutto schermo, piè di pagina senza nome, tondo con fascia gialla, nessuna sovrapposizione, Figtree Bold, titolo esatto. Difetti che ha segnalato: i punti 2, 8, 9, 10 qui sopra.

## 5. Refusi e anomalie nel materiale della prof
- **Corretti nelle nostre grafiche:** frammenti di grassetto spezzati nel PDF («l|avaggi» → «lavaggi»); maiuscole e accenti.
- **Nel parlato (sottotitoli):** vedi punto 16. In particolare la prof dice «mobilitazione» al posto di «nobilitazione» in una frase («La tintura invece è la mobilitazione utile all'applicazione del colore»): nel sottotitolo ho scritto «nobilitazione»; **è una parola diversa dal parlato**, la master deve decidere.
- **Numeri e misure:** riportati come li dice la prof, senza calcoli. Non ho trovato numeri che non tornano, ma non ho rifatto un controllo incrociato completo PDF/voce.
- **Sigle:** ogni sigla delle card è riportata come la scrive la prof; solo «CAD» è senza spiegazione (punto 10).

## 6. Tagli oltre le pause: PROPOSTE (non applicate)
Nessun taglio oltre le pause. Possibili tagli da proporre a Sara (parti del docente con frasi ripetute o digressioni): non ho individuato tagli netti, quindi propongo di **non tagliare**. La lezione dura 90,7 minuti in due Parti, già sotto il minimo di 50 minuti per Parte.

## 7. Controllo a campione card / voce (10 istanti)
2:35.0 card 6: «Queste lavorazioni preliminari richiedono l'impiego massiccio di <b>au…» | voce: «Queste lavorazioni preliminari, ovviamente richiederanno sempre l'utilizzo di un ausiliari»
6:49.2 card 25: «• un bagno acquoso con imbibenti, emulsionanti, detergenti e soda caus…» | voce: «oppure attraverso dei trattamenti che vengono effettuati successivamente. In ogo gli eleme»
14:26.8 card 47: «Una tecnica creativa di grande interesse è la <b>tintura incrociata o …» | voce: «differente delle fibre per riuscire ad ottenere questi effetti bicolore o tricolore.»
22:25.8 card 66: «Il <b>potere migratorio</b> consiste nella capacità del colorante di s…» | voce: «Tonalità cromatica richiesta. Il potere migratorio, invece, va a rivolgersi alla capacità »
26:58.2 card 85: «Gli strumenti impiegati per analizzare e formulare i colori si classif…» | voce: «Per riuscire ad ottenere l'esatta tonalità richiesta del cliente abbiamo bisogno di un'ana»
29:30.1 card 104: «• serpentina per il riscaldamento del bagno;…» | voce: «I sistemi di livello, le pompe, il termometro, la centrifuga, il motore, il quadro elettri»
35:44.5 card 123: «• <b>lavaggio a umido</b>;…» | voce: «Il lavaggio in umido invece ci aiuta ad eliminare residui di colorante.»
39:58.2 card 142: «Per ogni classe di colorante si preparano paste madri altamente concen…» | voce: «Una volta che abbiamo quindi capito quali sono gli ausiliari possibili da utilizzare, andi»
45:17.9 card 161: «• <b>stampa a transfert</b>;…» | voce: «delle tecniche particolari.»
50:15.8 card 180: «Ciascun quadro è rivestito da un fine tessuto a tela denominato burazz…» | voce: «Storicamente in realtà questo burazzo veniva realizzato in seta, in ogni caso oggi comunqu»

Le card 25 e 142 sono in anticipo sulla voce (circa 15 s): sono tra le card segnalate al punto 1.

## 8. File di questa consegna
Video a pezzi da 90 MB con sha256 (`video/`), `.vtt`, `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json` (rifatti sul video finale), `quiz_argomenti.json`, `verifica_finale.json`, dispensa A4 (2 PDF), foglio dei fotogrammi e json del controllo rapido. Niente release: nessun video è stato pubblicato.

## Mappe inserite 27/12

Le mappe sono le 4 della prof (`mappe/tecnologie/Lezione 06 - Mappa 1…4.png`), ridisegnate in vettoriale. Per i minuti nel video valgono questa sezione e le timeline nuove: i minuti delle sezioni 1–7 sono quelli delle versioni precedenti (Parte 1 e Parte 2 `_v2`).

| Mappa | Argomenti coperti | Dove | Titolo (scritto da noi) |
|---|---|---|---|
| 1 · Nobilitazione e pretrattamenti | 1 | Parte 1, 8:40.5 (39.7 s) | Che cosa sono la nobilitazione e i pretrattamenti? |
| 2 · Tintura e coloranti | 2, 3 e 4: va dopo il 4 | Parte 1, 40:44.7 (52.5 s) | Come avviene la tintura e quali sono i coloranti? |
| 3 · Impianti di tintura e finissaggio | 5 (e la formulazione del colore, spiegata nel 4) | Parte 2, 10:05.0 (37.3 s) | Quali sono gli impianti di tintura e finissaggio? |
| 4 · Stampa tessile e tecnologie di stampa | 6 e 7: va dopo il 7 | Parte 2, 37:55.4 (64.4 s) | Quali sono le tecnologie di stampa tessile? |

- **Spiegone della Parte 2** (Parte 2, 1:05.4 (28.1 s)): dopo il ripasso già presente, le mappe 1 e 2 intere, con i rami che si accendono.
- **Mappa finale** (Parte 2, 43:08.6 (45.6 s)), fra ripasso finale e verifica: la prof non ha fatto una mappa unica della lezione, quindi si rivedono in fila le sue 4 mappe intere, con i rami accesi uno alla volta. Nessuna mappa nuova inventata.
- **Titoli:** le mappe della prof non hanno una domanda: le 4 domande sono nostre, con le sue parole. Il suo titolo resta nel riquadro centrale.
- **Refusi:** nessun refuso trovato nelle 4 mappe. Titoli dei riquadri passati da tutto maiuscolo a maiuscolo e minuscolo.
- **Disposizione:** stessi riquadri, stessi collegamenti e stesse parole; i riquadri sono spostati per stare a 34 px o più. Le linee della prof sono diventate frecce dal centro verso l'esterno. Nelle mappe 2 e 4 la prof collega il centro al riquadro del dettaglio dei «Coloranti sintetici» e delle «Tecnologie di stampa» (il titolo sta sopra): qui la freccia va prima al titolo e poi al dettaglio, come negli altri rami.
- **Colori BES per ruolo**, con legenda: i colori della prof non seguivano il disciplinare.
- **Niente piè di pagina sulle scene delle mappe:** la numerazione delle pagine del video e della dispensa resta com'era.

**Anomalie da decidere (master):**
1. La mappa 3 scrive «Jigger»; slide, quiz 5 e ripasso già consegnati scrivono «jitter» (così nel materiale della lezione). Il nome della macchina è jigger. Lasciati entrambi com'erano.
2. La mappa 2 dice dei coloranti naturali «Maggiore impatto ambientale in alcuni processi» e dei sintetici «Possibili criticità ambientali e sanitarie»: riportati come li scrive la prof.

**Compiti: controllati = master.** I 5 testi di `compiti.json` coincidono con quelli della master (`mappe/compiti_cucina_tecnologie.json`). Titolo nel file corretto in «Nobilitazione parte I»; la scheda nel video riporta solo «Compiti», senza questo titolo, e non è stata rifatta.

**Misure sul video finale**

| File | Durata | Peso | Volume | Picco | Pause mute oltre 2,5 s | Controllo rapido |
|---|---|---|---|---|---|---|
| Tecnologie_Lez6_Parte1_1080p_v2.mp4 | 44.44 min | 199 MB | -16.4 LUFS | -1.6 dBTP | 0 | OK |
| Tecnologie_Lez6_Parte2_1080p_v3.mp4 | 52.03 min | 258 MB | -16.5 LUFS | -1.4 dBTP | 0 | OK |

**Voci** (trascritte e confrontate con il testo; uguaglianza 1 = identica)

| Voce | Durata | Uguaglianza | Ultimi 50 ms | Tempi dei riquadri | Differenze della trascrizione |
|---|---|---|---|---|---|
| MAPPA_1 | 34.82 s | 0.956 | 0.0 | trascrizione | «pretrattamenti»→«pritrattamenti»; «ottiene»→«tiene» |
| MAPPA_2 | 47.6 s | 0.958 | 0.0 | trascrizione | «al tino»→«altino»; «di mordenzanti»→«dimordenzanti» |
| MAPPA_SPIEG | 23.17 s | 0.929 | 0.0 | trascrizione | «pretrattamenti»→«pre trattamenti»; «tintura»→«» |
| MAPPA_3 | 32.42 s | 0.92 | 0.0 | trascrizione | «jet»→«»; «uno»→«1»; «due»→«2»; «tre»→«»; «quattro»→«» |
| MAPPA_4 | 59.47 s | 0.897 | 0.0 | trascrizione | «a»→«»; «protegge»→«proteggi»; «artigianali»→«tigianali»; «batik»→«batic»; «a»→«»; «serigrafica»→«seri grafica»; «devore transfert chine floccata»→«divore kine cata» |
| MAPPA_FIN | 40.68 s | 0.952 | 0.0 | trascrizione | «mappa»→«tappa»; «tintura»→«cintura»; «tessile»→«pessile» |

Le differenze sono errori della trascrizione automatica su pezzetti isolati, non della voce: ritrascritti con il contesto, tutti i passaggi con parole mancanti o diverse (candeggio «ottiene», jet e jigger, le quattro fasi numerate, devoré, transfert, chiné, floccata, «Mappa finale», «Tintura») risultano interi e giusti. Resta solo la parola «Pretrattamenti» detta da sola, che la trascrizione legge «pri/pre trattamenti»: da riascoltare. Nessuna pausa oltre 1,2 s dentro le voci.

**Fogli:** i 24 fotogrammi regolari del controllo rapido cadono di rado sulle mappe; per vederle ci sono in più `foglio_mappe_Parte1.jpg` e `foglio_mappe_Parte2.jpg`.

**Come sono state inserite:** taglio sul fotogramma dello stacco, dove l'audio è muto; il resto del video è identico, ma le due Parti sono state ricodificate per intero (x264 veryfast CRF 19), quindi il vecchio contenuto ha una seconda codifica. Sotto la mappa ferma (4 s) c'è un tappeto sonoro leggerissimo, per non avere una scheda muta. Sottotitoli: quelli consegnati, spostati della durata delle mappe, più il testo delle voci nuove. Tutto si rifà con gli script in `montaggio_mappe/`.

**Sincronia e jingle:** in 6 punti della prof (3 per Parte) audio e fotogrammi coincidono con quelli della versione precedente: scarto audio 0,0 ms, stesso fotogramma (in un punto l'immagine era ferma in entrambe le versioni e il fotogramma non si distingue). Jingle dei 7 quiz: scarto +0,006 s o meno.

**Non verificato:** nessun ascolto a orecchio delle voci (pronuncia di devoré, chiné, inkjet, jigger, batik controllata solo con la trascrizione); il controllo dell'agente separato (§11): questi controlli li ha fatti la stessa chat che ha montato. La dispensa non è cambiata: le mappe hanno il loro PDF (`Tecnologie_Lez6_mappe.pdf`).

## Controllo dell'agente separato (§11), 27/12 (Parte 1 v2, Parte 2 v3)
Esito: **nessun difetto bloccante**. OK: controllo rapido ESITO OK su entrambe le Parti; −16,4 / −16,5 LUFS, picchi −1,6 / −1,4 dBTP; pause mute max 2,12 s (all'inizio degli approfondimenti; la mappa ferma non è muta); fotogrammi = durata × 30 (79998 e 93662); 1920×1080 30 fps; 208,9 e 270,5 MB; sha256 dei 6 pezzi e dei due interi ricalcolati; piè di pagina solo materia e «Pagina N»; schede blu; tondo con fascia gialla; mappe a 34–38 px (legenda 26 px); costruzione ramo per ramo; timeline (MAP prima delle pillole, mappa finale a 43:08,6 prima della verifica, spiegone della Parte 2 con le mappe 1 e 2 a 1:05); sigla finale con avviso diritti, intro Compiti, 5 compiti col bordo giallo; compiti.json = master; 7 quiz da 5 domande, verifica 12 domande soglia 80%; sottotitoli (mappe, spiegone, mappa finale); le 4 mappe confrontate con gli originali: stesse parole, riquadri e rami, nessun refuso.
Correzioni al rapporto emerse dal controllo: la dispensa della Parte 2 ha 90 pagine (non 88); la tabella del §1 riporta ancora durate e pesi delle versioni vecchie (valgono quelli di questa sezione); il punto 11 del §4 («legenda non c'è», «sigla finale non verificata») è superato; l'esito del controllo separato è questo.
Difetti non bloccanti: (1) PDF mappe: ogni pagina è un'immagine 3840×2160 con testo selezionabile sopra, non vettoriale puro (§6): da esportare da HTML/SVG se la master lo chiede; (2) «Lezione 6» nel campo `titolo` delle due `scheda_pubblicazione`: da togliere se visibile allo studente (decide la master); (3) seconda codifica delle due Parti intere (§10 ne chiede una); (4) difetti della versione precedente già dichiarati: circa 25 card su 198 fuori tempo di oltre 4 s, «CAD» non spiegato, primo inserto dello spiegone su fondo bianco; (5) «Jigger» (mappa 3, voce, sottotitolo 532) contro «jitter» (card Parte 2 a 7:35, quiz 5, sottotitoli 506 e 576): la verifica finale dice «Il jitter (o jigger)»; il nome corretto della macchina è «jigger»: decide la master se uniformare; (6) mappa 2: coloranti naturali con «Maggiore impatto ambientale in alcuni processi», riportato come nell'originale.
Non verificato: pronuncia (devoré, chiné, inkjet, jigger, batik, «Pretrattamenti» detto da solo), fine frasi del docente, timbro, sincronia labbra/voce (non misurata sull'originale), scatto jingle e bordi voci (solo valori del montaggio), card contro voce su 10 punti (campione del rapporto con 2 card in anticipo di circa 15 s), dispensa identica al video.
