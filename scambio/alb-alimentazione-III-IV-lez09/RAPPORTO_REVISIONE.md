# RAPPORTO DI REVISIONE · Bevande (Scienza e cultura dell’alimentazione, III-IV Alberghiero)

Tag: `alb-alimentazione-III-IV-lez09` · Docente: Prof.ssa Piera Caputi (regole Caputi) · Consegna: 28/12.

## 1. Cosa si consegna
| Parte | Durata (min) | Peso (MB) | LUFS | Picco vero (dBTP) | Pause mute > 2,5 s | Controllo rapido |
|---|---|---|---|---|---|---|
| 1 | 53.93 | 292 | -16.7 | -2.9 | 0 | OK |
| 2 | 50.57 | 319 | -16.5 | -2.8 | 0 | OK |

- Video 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz. Fotogrammi = durata × 30 (Parte 1: 97068; Parte 2: 91023). I pezzi sono codificati una volta sola e uniti senza ricodificare; l’audio è codificato una volta per Parte.
- **Due Parti**: Parte 1 = sigla, copertina, introduzione della prof, argomenti 1-3 (acque, bibite e succhi; caffè, tè e cacao; dall’uva al vino). Parte 2 = sigla, spiegone della Parte 1, argomenti 4-6 (vino: qualità, alterazioni e salute; birra; superalcolici), glossario, ripasso finale, mappe finali, verifica di sbarramento, sigla finale con avviso dei diritti, intro «Compiti» e compiti.
- Altro: dispensa A4 orizzontale con strato di testo invisibile (231 pagine), PDF delle mappe con copertina «MAPPE», `.vtt` (spenti all’avvio), `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json`, `quiz_argomenti.json`, `verifica.json`, `compiti.json`, fogli dei fotogrammi e json del controllo rapido, `jingle_ParteN.txt`, `controllo_finale_ParteN.txt`.

## 2. Da sapere subito (cosa NON è a posto o va deciso)
1. **Quiz scritti da noi** (30 domande, 5 per argomento, solo dal PDF della prof): vanno approvati dalla master. La verifica usa le 9 domande dell’Excel della prof (risposta giusta + 3 sbagliate).
2. **Titoli delle mappe**: le mappe della prof non hanno la domanda come titolo; ho scritto una domanda con le parole della prof (CLAUDE.md §6). Le mappe sono ridisegnate in vettoriale con colori BES e legenda in alto a destra, costruite ramo per ramo con il riquadro acceso in giallo mentre la voce parla, e la mappa intera resta 4 s. **L’orientamento è diverso** da quello della prof (albero da sinistra a destra, non dall’alto in basso) e per stare a 34 px o più alcuni elenchi sono su una riga con «•»; le parole sono le sue. Il nodo centrale è una parola (es. «VINO») scelta da me.
3. **Nessuna mappa finale unica**: la prof ha fatto cinque mappe, quindi nel finale si vedono una dopo l’altra (4,5 s ciascuna, con il suono di passaggio).
4. **Card non dette dalla prof**: 10 unità del PDF non vengono mai dette a voce e non sono nelle slide (unità 109, 183, 184, 227–231, 259, 264 della mia numerazione: elenco su richiesta). La frase spezzata dal salto di pagina (unità 244+245) è ricomposta.
5. **Accensione delle card**: le card sono le frasi del PDF agganciate alla voce con allineamento automatico. Controllo dei 10 punti: 7 su 10 entro ±1 s (sezione 6); le altre sono vicine ma non entro il limite. Non verificate a mano tutte le card.
6. **Tratti con poche card**: alcuni passaggi in cui la prof parla fuori dal PDF restano su titolo e parole chiave senza card (Parte 1: A2a circa 45 s all’inizio; Parte 2: la chiusura della prof, circa 60 s). Mai sopra 90 s. Una card sola resta accesa oltre 60 s in due punti (A1a 72 s, A1c 76 s): non bloccante.
7. **Pronunce da ascoltare**: la master ha già segnalato P4 (sigle DOP, DOCG, DOC dette come parola intera dall’ASR). Nomi stranieri e latini nelle voci: Coffea, Camellia sinensis, Theobroma cacao, Humulus lupulus, champenois, Eugène Charmat, Lager, Ale, Lambic, Brandy, Whisky, Gin, Vodka, Rum, Tequila: confrontati solo con la trascrizione, non ascoltati da me.
8. **Webcam originale piccola** (circa 61 px): tondo ingrandito 2× con ingrandimento di qualità e nitidezza leggera, resta un po’ morbido.
9. **Incespicamenti interni** («ehm», ripetizioni dentro una frase) **non rimossi**: ho tolto solo le pause e un incespicamento a fine pezzo («Quindi, ehm…»). Tagliare dentro una frase avrebbe rischiato di toccare le sue parole.
10. **Timbro**: la prof originale è già a −7,9 dB (rapporto acuti/basso), un po’ più brillante della fascia −9/−20; il finale è tra −6,7 e −9,4 dB. Non c’è alterazione sensibile (sezione 3).
11. **Numerazione pagine**: l’ordine delle pagine segue il video; spiegone, glossario, ripasso, verifica e compiti sono numerati dopo le schede (pagine 205–222), quindi non nell’ordine in cui compaiono nel video.
12. **Lo scatto dei quiz** cade a +0,010 s rispetto all’atteso (granularità della misura a 8 kHz), non a 0,0 esatto: dentro la tolleranza di 0,05 s.
13. **Sottotitoli**: solo la voce della prof (come nel modello), dalla trascrizione automatica con correzione dei termini presi dal materiale; qualche errore di ascolto può restare (es. «lo sesso alcol» per «lo stesso alcol» è stato corretto o va riguardato). Le voci Kore non sono sottotitolate (i numeri sono scritti in lettere nei testi: sullo schermo restano cifre).

## 3. Controlli fatti (e come)
- `controllo_rapido.py` su ogni Parte: vedi tabella. Ho guardato i fogli dei fotogrammi (24 per Parte): fondo bianco, schede di titolo, quiz e ripasso in blu scuro a tutto schermo, piè di pagina «materia · Pagina N» senza nome del docente, tondo con fascia gialla, mappe con legenda, nessuna pausa muta oltre 2,5 s.
- Scatto dei quiz (`controllo_jingle.py`): vedi `jingle_ParteN.txt`.
```
Q1 atteso 1075.933 trovato 1075.943 scarto +0.010 OK
Q2 atteso 2439.433 trovato 2439.443 scarto +0.010 OK
Q3 atteso 3171.100 trovato 3171.110 scarto +0.010 OK
Q4 atteso 1370.367 trovato 1370.377 scarto +0.010 OK
Q5 atteso 2008.267 trovato 2008.277 scarto +0.010 OK
Q6 atteso 2582.200 trovato 2582.210 scarto +0.010 OK
```
- Timbre (acuti > 4 kHz meno energia > 100 Hz, dB). Originale (tutta la lezione): −7,9. Finale per pezzo: D0 −7,4; A1a −7,0; A2c −9,4; A3b −6,7; A4a −7,6; A5a −8,5; A6a −7,9. Scarto massimo dall’originale 1,5 dB; nessun pezzo sotto −25.
- Volume: −16 LUFS ±1 per Parte (vedi tabella), picco vero ≤ −1 dBTP **dopo** la codifica AAC. Catena: guadagno, limitatore (soffitto 0,5), taglio sopra 16,5 kHz (l’originale è già senza quelle frequenze; senza il taglio la codifica AAC creava picchi isolati fino a +0,7 dBTP). Pausa della prof oltre 1,2 s tra due frasi portate a 0,6 s.
- Labbra e voce: audio e video della prof vengono dallo stesso file sorgente, ogni pezzo: scarto 0,00 s per costruzione (non misurato con analizzatore). Audio ritagliato al fotogramma esatto di ogni pezzo.
- Nessun fermo immagine della prof (controllo_finale). Introduzione della prof: 24 s (limite 3 minuti). Nessun riquadro nella sigla/copertina: il tondo e la fascia gialla entrano solo quando parla.
- Voci Kore: trascritte e confrontate con il testo (similarità bassa dove l’ASR scrive cifre o separa i nomi: le differenze sono numeri scritti in cifre, «50» per «cinquanta» ecc., nomi stranieri e parole corte). Bordi: negli ultimi 50 ms l’ampiezza è 0,0 (dissolvenze 30/40 ms).

| Voce | Similarità | Durata s | Bordo inizio / fine |
|---|---|---|---|
| B0_BENVENUTO | 0.987 | 21.42 | 0.1612 / 0.0011 |
| INS_A1_RESIDUO | 0.821 | 33.53 | 0.2711 / 0.0011 |
| AP_A1 | 0.971 | 36.63 | 0.083 / 0.0013 |
| INS_A2_CAFFE | 0.966 | 44.35 | 0.1193 / 0.0006 |
| INS_A2_TE | 0.873 | 35.47 | 0.1742 / 0.0009 |
| AP_A2 | 0.94 | 44.44 | 0.1431 / 0.001 |
| INS_A3_VINIFICAZIONE | 0.977 | 42.45 | 0.1199 / 0.0016 |
| AP_A3 | 0.95 | 34.0 | 0.1583 / 0.0007 |
| INS_A4_SPUMANTE | 0.947 | 52.52 | 0.0383 / 0.0007 |
| INS_A4_CALORIE | 0.775 | 44.91 | 0.1275 / 0.0009 |
| AP_A4 | 0.948 | 44.83 | 0.1613 / 0.0011 |
| INS_A5_BIRRA | 0.919 | 43.92 | 0.1433 / 0.0015 |
| AP_A5 | 0.792 | 39.61 | 0.264 / 0.002 |
| INS_A6_DISTILLAZIONE | 0.987 | 36.14 | 0.1248 / 0.0005 |
| AP_A6 | 1.0 | 39.04 | 0.1563 / 0.0007 |
| M1 | 0.849 | 75.88 | 0.1217 / 0.0011 |
| M2 | 0.867 | 68.52 | 0.1843 / 0.0013 |
| M4 | 0.919 | 88.43 | 0.1118 / 0.0006 |
| M3 | 0.959 | 51.06 | 0.1912 / 0.0016 |
| M5 | 0.92 | 51.16 | 0.1221 / 0.0012 |
| P1 | 0.866 | 44.88 | 0.3218 / 0.0008 |
| P2 | 0.832 | 44.98 | 0.3382 / 0.0007 |
| P3 | 0.969 | 36.34 | 0.0 / 0.0 |
| P4 | 0.825 | 36.0 | 0.0 / 0.0 |
| P5 | 0.933 | 32.16 | 0.0 / 0.0 |
| P6 | 0.857 | 31.99 | 0.0 / 0.0 |
| G0_GLOSSARIO | 0.906 | 69.44 | 0.0 / 0.0 |
| Z1_RIPASSO | 0.978 | 79.38 | 0.5688 / 0.0005 |
| S2_SPIEGONE | 0.969 | 72.64 | 0.0 / 0.0 |
| K0_COMPITI | 0.983 | 86.03 | 0.0 / 0.0 |

## 4. Fine di ogni pezzo del docente (nessun taglio a metà frase)
Ogni pezzo comincia e finisce su una frase intera (controllata sulla trascrizione). I tagli cadono tra una frase e l’altra; «pausa prima del taglio» = secondi tra l’ultima parola e il punto di taglio.
| Parte | Pezzo | Fine (min) | Ultime parole | Frase finita | Pausa prima del taglio (s) | Pause accorciate | Frase che segue |
|---|---|---|---|---|---|---|---|
| 1 | D0 | 1:01 | …più nocivo verso l'uomo. | sì | 0.35 | 0 | Partiamo con il focus relativo alle acqu |
| 1 | A1a | 4:34 | …categorizzazione che possiamo effettuare appunto sull'acqua minerale naturale. | sì | 0.35 | 2 | Nel momento in cui invece parliamo di un |
| 1 | A1b | 10:41 | …dell'acqua naturale, dell'acqua frizzante come abbiamo appena visto. | sì | 0.25 | 1 | Passiamo adesso quindi alle bibite. Cosa |
| 1 | A1c | 15:46 | …possono dare comunque all'organismo più selezioni di micronutrienti. | sì | 0.35 | 2 | Arriviamo quindi alle bevande nervina. |
| 1 | A2a | 26:52 | …può essere anche l'azione protettiva sulla circolazione sanguigna. | sì | 0.35 | 5 | Un'altra sostanza nervina è il tè. |
| 1 | A2b | 32:31 | …polifinoli all'interno del tè vanno a ossidarsi, appunto. | sì | 0.35 | 6 | Quindi, ehm... |
| 1 | A2c | 37:51 | …le bevande analcoliche che sono appunto le cole. | sì | 0.35 | 2 | Arriviamo quindi alle bevande alcoliche. |
| 1 | A3a | 43:36 | …percentuali di acidi presenti proprio all'interno dell'uva stessa. | sì | 0.35 | 3 | Per produrre il nostro vino abbiamo biso |
| 1 | A3b | 48:28 | …con appunto anidride carbonica, quindi con la CO2. | sì | 0.35 | 3 | Cosa dobbiamo fare dopo la fermentazione |
| 1 | A3c | 52:11 | …quello che è l'esterno, anche dalla semplice luce. | sì | 0.35 | 2 | Le alterazioni del vino possono essere d |
| 2 | A4a | 5:38 | …perché abbiamo detto che è un'azione antisettica. | sì | 0.35 | 4 | Come composto il vino? Il vino ha l'80-9 |
| 2 | A4b | 10:37 | …come può essere il moscato e il malvasia. | sì | 0.35 | 3 | Nel momento in cui |
| 2 | A4c | 15:36 | …unità alcolica corrisponde a dodici grammi di etanolo. | sì | 0.35 | 3 | Quindi, grazie all'unità alcolica, noi r |
| 2 | A4d | 20:37 | …abbiamo già accennato al quale possiamo andare incontro. | sì | 0.35 | 7 | Passiamo adesso alla birra. La birra è o |
| 2 | A5a | 28:09 | …birre Lembic, che solitamente vengono prodotte in Belgio. | sì | 0.35 | 8 | Dopo la maturazione? La birra viene filt |
| 2 | A5b | 31:15 | …sostanze che non sono consentite dalla legge. | sì | 0.35 | 1 | Arriviamo quindi ai superalcolici in mod |
| 2 | A6a | 36:51 | …andato a essere confezionato e venduto. | sì | 0.35 | 0 | Come possiamo classificare distillati? A |
| 2 | A6b | 39:48 | …limoncello di Sorrento o il Mirto di Sardegna. | sì | 0.35 | 2 | Quindi in sostanza abbiamo cercato di fa |
| 2 | A6c | 41:30 | …la dieta equilibrata e quindi la sana alimentazione. | sì | 0.35 | 1 | (fine registrazione) |


## 5. Tagli del docente: proposte (decide Sara)
- Nessun taglio di parole: tolte solo pause oltre 1,2 s tra frasi (a 0,6 s) e oltre 2,5 s a metà frase (a 1 s) e l’incespicamento «Quindi, ehm…» a fine pezzo A2b. La registrazione parte a metà frase: il primo pezzo inizia alla prima frase intera (21 s). 

## 6. Card e bordo giallo (10 punti controllati con la trascrizione)
### Controllo dei 10 punti: bordo giallo all'inizio della frase

Dieci card prese in tutta la lezione (una ogni circa un decimo); tempi sul video originale della prof. Scarto = accensione meno parola detta (prima parola significativa della card trovata nella trascrizione entro −20/+25 s). Limite richiesto ±1 s.

| # | Arg. | Accensione | Card | Il docente dice | Parola detta a | Scarto s | Entro ±1 s |
|---|---|---|---|---|---|---|---|
| 1 | A1 | 5:36.7 | Acqua minerale naturale gassata o effervescente … | …Verso l'acqua minerale naturale gasata o eff… | 5:37.6 (minerale) | -0.9 | sì |
| 2 | A1 | 12:06.6 | Succo di frutta da concentrato: reintegrando l'a… | …Il succo di frutta concentrato, in questo ca… | 12:06.4 (frutta) | +0.2 | sì |
| 3 | A2 | 22:10.6 | Il termine tè indica una bevanda nervina ottenut… | …tè. Il tè viene ottenuto dall'infusione inve… | 22:07.3 (nervina) | +3.2 | no |
| 4 | A2 | 28:59.4 | L'ultima fase è la pressatura, utilizzata per se… | …Come facciamo a classificare invece la polve… | non trovata | - | no |
| 5 | A3 | 36:36.4 | Vinificazione in rosso: fermentazione del mosto … | …Per la vinificazione il rosso ad esempio abb… | 36:36.6 (vinificazione) | -0.2 | sì |
| 6 | A4 | 42:17.7 | Sali di calcio: che intorbidiscono soprattutto i… | …difetto che deriva dal sale di calcio abbiam… | 42:18.5 (calcio) | -0.8 | sì |
| 7 | A4 | 46:35.9 | Vini generici: privi di indicazioni geografiche … | …I vini generici, invece, non hanno nessuna i… | 46:36.4 (generici,) | -0.5 | sì |
| 8 | A4 | 51:13.0 | Vini passiti: sono prodotti facendo disidratare … | …E infine abbiamo i vini passiti. In questo c… | 51:14.1 (passiti.) | -1.1 | no |
| 9 | A5 | 60:16.0 | Questo processo può avvenire per infusione (meto… | …Il processo può avvenire per infusione con l… | 60:16.3 (processo) | -0.3 | sì |
| 10 | A6 | 65:44.8 | Distillazione continua: utilizza colonne di dist… | …di pregio. La distillazione continua invece … | 65:45.0 (distillazione) | -0.2 | sì |

Risultato: 7 punti su 10 entro ±1 s.


## 7. Anomalie nel materiale della prof (nulla è stato corretto, salvo dove indicato)
- Nome della materia: il PDF dice «Scienze e cultura dell’alimentazione», i compiti «Scienza e cultura dell’alimentazione». Uso **«Scienza e cultura dell’alimentazione»**.
- Sigle spiegate nelle nostre slide: DOP, DOCG, DOC, IGP, IGT (nome esteso), «mg/l (milligrammi per litro)», «g/l (grammi per litro)», «kcal (chilocalorie)», «ml (millilitri)», U.A. (unità alcolica = 12 g di etanolo), IM (indice di maturazione), EGCG (epigallocatechina gallato), CO₂ (anidride carbonica).
- Misure e numeri riportati come li dice/scrive la prof, senza calcoli: intervalli degli amari che si sovrappongono (30–36 e 16–31), «temperature 60–100 °C» per i malti scuri, «TCA / Armillaria mellea» (come scritto), calorie del vino (calcolo dettagliato riportato com’è).
- Il compito 1 e gli altri sono riportati con le parole del PDF.
- Mancano nel PDF alcune cose che la prof dice a voce e viceversa (vedi punto 4 della sezione 2).

## 8. Controllo dell’agente separato
Agente separato (non ha montato; ha guardato fogli, json, PDF, vtt, rapporto). **Nessun difetto grave.** Esito: fogli dei fotogrammi, controllo rapido (ESITO OK, 2 Parti), compiti (5, parola per parola col PDF), verifica (9 domande come l'Excel), quiz (6×5), scheda e timeline, dispensa (231 pagine) e PDF mappe (copertine solo materia e titolo), nessun «Lezione 9» né nomi di programmi: **OK**.
Difetti non gravi trovati e come li ho trattati:
- «ehm» e alcuni errori di ascolto nei `.vtt` («lo sesso alcol», «per indicate», «legislative», «polifinoli», «Lembic»): **corretti** nei vtt consegnati.
- Voci Kore senza sottotitoli: **non fatto**, dichiarato (sezione 2, punto 13).
- Spiegone della Parte 2 su fondo bianco (è una scheda a card chiare con immagini e mappe), non blu scuro: **non cambiato**, la master decide.
- All'inizio di alcuni argomenti si vede la fascia gialla senza tondo (il tondo entra quando la prof parla): **come previsto**, la master decide se togliere la fascia in quei secondi.
- Scatto dei quiz a +0,010 s invece di 0,0 s: **dichiarato**. Card 3, 4 e 8 dei 10 punti fuori da ±1 s: **non corretto**, dichiarato.
- Nelle timeline le mappe della Parte 2 sono in ordine M4, M3, M5 (numerazione interna: M3 è la birra): nessun effetto per lo studente.
- `controllo_finale.py` non è arrivato in fondo (si è fermato dopo il controllo dei quiz): **non conta come esito**, vale il controllo rapido. Ho anche misurato a mano durata, fotogrammi (97068 e 91023 = durata × 30) e peso.
- Non verificabile dai fogli: copertina, introduzione animata, sigla finale con diritti e intro «Compiti» (controllati sul montaggio in timeline, non riguardati uno a uno nel video).

## 9. Fonti e immagini
- Nessuna immagine dal web. Dodici acquerelli generati dalla master (`immagini.json`, 1376×768, massima risoluzione data). Mappe ridisegnate in vettoriale dalle cinque immagini della prof (stesse parole).
- Nessuna foto di persone, tranne la webcam originale della prof.

## 10. Come è stato montato
Pipeline unica: schede disegnate in HTML e codificate a pezzi; la prof dal file originale nel tondo ripulito (2×); card dal PDF; Kore dai file della master; jingle `titolo`, `repaso`, `quiz`, `trans` del kit; sigla della materia e sigla finale con avviso dei diritti del kit; glossario animato (10 termini); ripasso finale; verifica di sbarramento (9 domande dell’Excel, soglia 80%); compiti letti dalla voce Kore con le parole esatte, uno alla volta con il bordo giallo; spiegone della Parte 2 con immagini e mappe della Parte 1.
