> **Aggiornato il 28/12:** le sezioni «Consegna», «Misure», «Struttura» e «Cose NON verificate» qui sotto sono quelle della consegna precedente (video senza mappe e senza compiti): **le cifre (durate, pesi, LUFS, picchi) e le frasi «mappe assenti» / «compiti assenti» sono superate** dalla sezione «Mappe inserite 27/12» in fondo, che riporta le misure dei video nuovi.

# Rapporto di revisione · Prodotti ittici (alb-cucina-III-IV-lez02)
Materia (come nel PDF): «Laboratorio dei servizi enogastronomici · Settore Cucina». L'avvio della master dice «Laboratori»: **da confermare**.

## Consegna
- Parte 1: 36,15 min, 65069 fotogrammi (=durata×30), 182 MB. Parte 2: 42,19 min, 223 MB. Entrambe 1920×1080, 30 fps, x264, AAC 192k 48 kHz.
- Video a pezzi da 90 MB (`.parte_00…`): si ricompongono con `cat`. sha256 in `SHA256SUMS.txt` (anche del file intero).
- `.vtt`, timeline e schede di pubblicazione (rigenerate sul video finale), quiz, `verifica.json`, dispense PDF con testo invisibile, fogli dei fotogrammi e json del controllo rapido.

## Misure
- `controllo_rapido.py`: **ESITO OK** su entrambe le Parti. LUFS −16,5; picco −2,4 (P1) e −1,7 (P2); nessuna pausa muta; nessun nome del docente nel piè di pagina; nessuna fascia sulle schede; nessuna schermata uguale oltre 3 min.
- Fogli dei fotogrammi guardati: piè di pagina solo materia e «Pagina N», schede blu a tutto schermo, tondo con fascia gialla, card intere (max 3).
- Scatto `quiz.wav` rispetto a +0,5 s: P1 Q1–Q4 −0,019/+0,015/+0,002/−0,001 s; P2 Q5–Q9 −0,001/+0,002/+0,002/−0,005/+0,005 s (scarto entro 0,02 s; la regola chiede 0,0 s).
- Timbro (>4 kHz rispetto a >100 Hz): T1 originale −9,3 / pulito −9,4 dB; T5 originale −10,0 / pulito −10,2 dB. Misurato solo su questi due pezzi.
- Pause della docente oltre 1,2 s accorciate solo tra due frasi: 15 tagli, circa 16 s in tutto.
- Introduzione della docente: 1:27 (max 3 min).
- Revisione separata (agente leggero, sul foglio e sui json): nessun difetto bloccante; ha segnalato l'assenza dei compiti (la lezione non ne ha) e lo spiegone con una sola schermata campionata.

## Fine dei pezzi della docente (tutti su frase finita)
| Parte | Pezzo | Minuto fine | Ultime parole | Frase finita |
|---|---|---|---|---|
| 1 | Introduzione | 1:27 | Quindi iniziamo con la descrizione inerente al pesce. | sì |
| 1 | T1 | 7:05 | un corpo più lungo e schiacciato sul dorso. | sì |
| 1 | T2 | 19:13 | Può comunque essere recuperato, diciamo, dagli allevamenti. | sì |
| 1 | T3 | 26:42 | Favignana, quella di Cabras e quella di Orbetello. | sì |
| 1 | T4 | 34:54 | acqua salata, ai crostacei ma anche ai molluschi. | sì |
| 2 | T5 | 9:26 | specie stagionali al quale appunto possiamo fare riferimento. | sì |
| 2 | T6 | 15:02 | invece fare riferimento al prodotto surgelato e basta. | sì |
| 2 | T7 | 25:17 | una molta molta attenzione per la loro pulizia. | sì |
| 2 | T8 | 33:18 | preparazione che possiamo attuare sui diversi prodotti ittici. | sì |
| 2 | T9 | 39:42 | che possiamo realizzare durante diciamo i nostri lavori. | sì |
(Orari esatti dei pezzi in `timeline_ParteN.json`.)

## Struttura
Parte 1: sigla, copertina, introduzione della docente, argomenti, poi per ogni argomento 1–4: titolo, docente, approfondimento animato, ripasso, quiz da 5 domande.
Parte 2: sigla, spiegone della Parte 1, argomenti, argomenti 5–9 come sopra, glossario, ripasso finale, verifica di sbarramento (10 domande, 80%), sigla finale con diritti.
**Compiti: assenti**, perché la lezione non ne ha (come da avvio). **Mappe: assenti**, il PDF non ne ha; nessuna inventata.

## Da decidere (master/Sara)
1. **Parti sotto i 50 min** (36 e 42): il totale è circa 79 min, quindi la divisione è obbligatoria, ma nessuna Parte arriva a 50. Nulla è stato allungato.
2. Nome esatto della materia («Laboratorio» o «Laboratori»).
3. Sigla FAO: nella grafica ho scritto l'estensione «Organizzazione delle Nazioni Unite per l'alimentazione», che **non è nel PDF**. Da approvare o togliere.
4. Tagli proposti nei pezzi della docente: nessuno effettuato né proposto.
5. Spiegone: scelta di immagini approssimativa.

## Anomalie nel materiale della docente (non corrette)
- «gransoporo» (probabilmente «granciporo»): lasciato come nel PDF.
- Paragrafi sulla stagionalità ripetuti a p. 14 e p. 16–17; «Per la preparazione delle code degli scampi» doppio a p. 33/34.
- La docente dice «4-8 filetti», la risposta del quiz vecchio dice «Quattro filetti».
- Il PDF scrive «Laboratorio» al singolare.

## Cose NON verificate o limiti
- Sincronia labbra/voce a 0,04 s **non misurata**: garantita solo dal montaggio con tagli esatti a fotogramma e campione (il tentativo di misura era troppo rumoroso, ±3 fotogrammi).
- Timbro misurato solo su T1 e T5, non su ogni Parte.
- Card oltre 60 s (non bloccante): 4 (P1 29:39 circa 62 s; P2 T5 76 s e 63 s, T6 75 s).
- Tondo piccolo (circa 118 px) perché la sorgente è a bassa risoluzione (59 px).
- Nella dispensa il numero di pagina del PDF non coincide con «Pagina N» del video (il video conta solo le slide bianche).
- Nessun inserto Kore oltre a un approfondimento per argomento. Nessuna immagine da Wikimedia usata; acquerelli della master.
- Il revisore separato non ha verificato audio, mappe, verifica e sigla finale.
- Sottotitoli: errori del riconoscimento corretti con il vocabolario del PDF; numeri come nel testo della voce.

## Mappe inserite 27/12 (e compiti 28/12) · Prodotti ittici
Riconsegna con le mappe della docente (ridisegnate in vettoriale, colori BES, legenda, costruite riquadro per riquadro con la voce Kore) e con i **compiti** della docente (intro «Compiti» con jingle, un compito alla volta con il bordo giallo letto dalla voce Kore, riga di chiusura). Il resto del video è quello già consegnato, giuntato con dissolvenza di 0,4 s e `trans.wav` (due volte nei 4 s di mappa intera, per evitare pause mute oltre 2,5 s).

### Dove sono le mappe
- **Mappa 1** (classificazione): Parte 1, tra l'approfondimento 1 e la pillola 1.
- **Mappa 2** (qualità, acquacoltura, sostenibilità; argomenti 4–5): Parte 2, dopo l'approfondimento 5.
- **Mappa 3** (sicurezza e preparazione; argomenti 6–8): Parte 2, dopo l'approfondimento 8.
- **Mappa 4** (cotture): Parte 2, dopo l'approfondimento 9.
Ogni scena: `trans.wav`, voce Kore da +1 s, un riquadro alla volta (giallo finché la voce lo dice), mappa intera ferma 4 s. Punti di taglio trovati sui fotogrammi (dissolvenza tra approfondimento e pillola); mai dentro la voce della docente.

### Dichiarazioni
- **Titoli (domanda) scritti da noi, perché nessuna mappa l'aveva:** 1 «Come si classificano i prodotti ittici e quali sono le loro caratteristiche?»; 2 «Come si valutano qualità, acquacoltura e sostenibilità?»; 3 «Come si garantiscono la sicurezza alimentare e la preparazione?»; 4 «Quali sono le tecniche di cottura dei prodotti ittici?».
- **Colori BES** (scelti per significato): pesca = riquadro centrale; paglierino = titoli dei rami; menta = elenchi di esempi; celeste = segni di freschezza e lavorazioni; lilla = Anisakis e vantaggi della CBT.
- **Refusi:** nessuno di ortografia. Solo tipografia: maiuscole, segno meno vero in «−20 °C», «−18 °C», apostrofo in «Sott’olio».
- **Struttura:** stesse parole e stessi rami; le frecce (senza punta nell'originale) hanno la punta e vanno tutte dal centro al titolo del ramo e alla card.
- **Anomalie, non toccate:** «4 filetti» nella mappa 3 (la docente a lezione dice «4-8 filetti»); sigle GDO e FAO sullo schermo come nell'originale (la voce le spiega).
- **Compiti:** testo esatto da `mappe/compiti_cucina_tecnologie.json`; nella voce «Costituzione… articolo nove» e simili sono scritti in lettere, parentesi sciolte con virgole; `compiti.json` nel ramo.

### Misure
- Parte 1: 36.1 → 37.6 min, 67641 fotogrammi attesi, 107 MB; mappe inserite 1; compiti no. **controllo_rapido.py: ESITO OK**; LUFS -16.6, picco -2.7 dBTP; pause mute oltre 2,5 s: nessuna; nome docente nel piè di pagina: no; fasce sulle schede: no; schermate uguali oltre 3 min: nessuna. Foglio dei fotogrammi e json accanto al video.
- Parte 2: 42.2 → 46.6 min, 83883 fotogrammi attesi, 137 MB; mappe inserite 3; compiti sì. **controllo_rapido.py: ESITO OK**; LUFS -16.6, picco -1.2 dBTP; pause mute oltre 2,5 s: nessuna; nome docente nel piè di pagina: no; fasce sulle schede: no; schermate uguali oltre 3 min: nessuna. Foglio dei fotogrammi e json accanto al video.

### Cosa NON è stato fatto o verificato
- **Spiegone e mappa finale:** non inseriti. La docente non ha fatto una mappa unica (§6: non si inventa). Le proposte degli agenti di preparazione sono nel ramo `mappe-alb-cucina-III-IV-lez02` (`piano_inserimento.json`); decide la master.
- **Dispensa:** non rifatta con le pagine delle mappe e dei compiti (il LEGGIMI non la chiedeva); il PDF delle mappe è a parte.
- **Voci Kore:** generate e controllate dalla master. Io le ho trascritte con il riconoscimento automatico (modello multilingue), che sbaglia molte parole italiane: **non vale come confronto parola per parola**. L'ho usato solo per i tempi di ogni riquadro (inizio della frase, agganciato alle pause della voce). I tempi sono controllati sul foglio dei fotogrammi, non riquadro per riquadro.
- **Confronto mappe con gli originali:** fatto a vista (ingrandimenti 2×) dall'agente di preparazione, non con un programma.
- **Scheda dei compiti:** nella grafica compare il testo «centro studi TELESIO», non il logo.
- Sincronia labbra/voce e timbro del docente: non toccati (il video originale è intatto, solo giuntato nei punti sotto).

## Mappe inserite 27/12 (e compiti 28/12) · Prodotti ittici
Riconsegna con le mappe della docente (ridisegnate in vettoriale, colori BES, legenda, costruite riquadro per riquadro con la voce Kore) e con i **compiti** della docente (intro «Compiti» con jingle, un compito alla volta con il bordo giallo letto dalla voce Kore, riga di chiusura). Il resto del video è quello già consegnato, giuntato con dissolvenza di 0,4 s e `trans.wav` (due volte nei 4 s di mappa intera, per evitare pause mute oltre 2,5 s).

### Dove sono le mappe
- **Mappa 1** (classificazione): Parte 1, tra l'approfondimento 1 e la pillola 1.
- **Mappa 2** (qualità, acquacoltura, sostenibilità; argomenti 4–5): Parte 2, dopo l'approfondimento 5.
- **Mappa 3** (sicurezza e preparazione; argomenti 6–8): Parte 2, dopo l'approfondimento 8.
- **Mappa 4** (cotture): Parte 2, dopo l'approfondimento 9.
Ogni scena: `trans.wav`, voce Kore da +1 s, un riquadro alla volta (giallo finché la voce lo dice), mappa intera ferma 4 s. Punti di taglio trovati sui fotogrammi (dissolvenza tra approfondimento e pillola); mai dentro la voce della docente.

### Dichiarazioni
- **Titoli (domanda) scritti da noi, perché nessuna mappa l'aveva:** 1 «Come si classificano i prodotti ittici e quali sono le loro caratteristiche?»; 2 «Come si valutano qualità, acquacoltura e sostenibilità?»; 3 «Come si garantiscono la sicurezza alimentare e la preparazione?»; 4 «Quali sono le tecniche di cottura dei prodotti ittici?».
- **Colori BES** (scelti per significato): pesca = riquadro centrale; paglierino = titoli dei rami; menta = elenchi di esempi; celeste = segni di freschezza e lavorazioni; lilla = Anisakis e vantaggi della CBT.
- **Refusi:** nessuno di ortografia. Solo tipografia: maiuscole, segno meno vero in «−20 °C», «−18 °C», apostrofo in «Sott’olio».
- **Struttura:** stesse parole e stessi rami; le frecce (senza punta nell'originale) hanno la punta e vanno tutte dal centro al titolo del ramo e alla card.
- **Anomalie, non toccate:** «4 filetti» nella mappa 3 (la docente a lezione dice «4-8 filetti»); sigle GDO e FAO sullo schermo come nell'originale (la voce le spiega).
- **Compiti:** testo esatto da `mappe/compiti_cucina_tecnologie.json`; nella voce «Costituzione… articolo nove» e simili sono scritti in lettere, parentesi sciolte con virgole; `compiti.json` nel ramo.

### Misure
- Parte 1: 36.1 → 37.6 min, 67641 fotogrammi attesi, 107 MB; mappe inserite 1; compiti no. **controllo_rapido.py: ESITO OK**; LUFS -16.6, picco -2.7 dBTP; pause mute oltre 2,5 s: nessuna; nome docente nel piè di pagina: no; fasce sulle schede: no; schermate uguali oltre 3 min: nessuna. Foglio dei fotogrammi e json accanto al video.
- Parte 2: 42.2 → 46.6 min, 83883 fotogrammi attesi, 137 MB; mappe inserite 3; compiti sì. **controllo_rapido.py: ESITO OK**; LUFS -16.6, picco -1.2 dBTP; pause mute oltre 2,5 s: nessuna; nome docente nel piè di pagina: no; fasce sulle schede: no; schermate uguali oltre 3 min: nessuna. Foglio dei fotogrammi e json accanto al video.

### Cosa NON è stato fatto o verificato
- **Spiegone e mappa finale:** non inseriti. La docente non ha fatto una mappa unica (§6: non si inventa). Le proposte degli agenti di preparazione sono nel ramo `mappe-alb-cucina-III-IV-lez02` (`piano_inserimento.json`); decide la master.
- **Dispensa:** non rifatta con le pagine delle mappe e dei compiti (il LEGGIMI non la chiedeva); il PDF delle mappe è a parte.
- **Voci Kore:** generate e controllate dalla master. Io le ho trascritte con il riconoscimento automatico (modello multilingue), che sbaglia molte parole italiane: **non vale come confronto parola per parola**. L'ho usato solo per i tempi di ogni riquadro (inizio della frase, agganciato alle pause della voce). I tempi sono controllati sul foglio dei fotogrammi, non riquadro per riquadro.
- **Confronto mappe con gli originali:** fatto a vista (ingrandimenti 2×) dall'agente di preparazione, non con un programma.
- **Scheda dei compiti:** nella grafica compare il testo «centro studi TELESIO», non il logo.
- Sincronia labbra/voce e timbro del docente: non toccati (il video originale è intatto, solo giuntato nei punti sotto).

## Correzioni 28/12 (controllo C, tre difetti bloccanti «immagine non corrispondente alla voce»)
Verificati tutti e tre sul video con fotogramma e .vtt: **veri**.

| Difetto | Esito | Cosa ho fatto |
|---|---|---|
| P1 AP2, 20:39–21:04 (acciuga, colatura di alici, tonno) sopra pesci bianchi | **Corretto** | Nel pannello immagine ho messo `IMG_azzurri` (acciuga, sardina, sgombro, tonno; l'acquerello originale della master, 1376×768, stesso del sig. AP1) da 1239,25 s a 1263,8 s; dissolvenza di 0,25 s e ritorno ai pesci bianchi quando la voce passa a «Tra i pesci bianchi, il branzino…» (la card cambia a 1263,8 s), dove l'immagine originale era già giusta. Voce, card, tempi e durata invariati. |
| P1 AP4, 36:20–36:37 (vendita diretta, grande distribuzione, mercati ittici) sopra gabbie di acquacoltura | **Non corretto: manca l'immagine** | Serve un acquerello del mercato ittico. Wikimedia Commons: da questa rete le API rispondono 429 e il download è rifiutato («robot policy») da ore; nessun file scaricato. Ho scritto `IMG_mercato_ittico` in `immagini.json` sul ramo `voci-alb-cucina-III-IV-lez02`. Finestra da sostituire: 2179,7–2196,9 s (Parte 1). |
| P2 AP6, 16:18–16:28 («Cos'è l'Anisakis? Un parassita…») sopra cassetta di sardine | **Non corretto: manca l'immagine** | Serve un'immagine dell'Anisakis. Stesso blocco di rete. Ho scritto `IMG_anisakis` in `immagini.json` (voci-). Finestra: 977,6–987,8 s (Parte 2); dopo («Come ci si protegge?», cottura/abbattimento) l'immagine della conservazione va bene. |

Per i due casi aperti: candidati su Commons (non scaricati, solo da elenco categoria, licenze da ricontrollare): «Anisakis in O.keta.jpg» (CC0, 2896×2560), «Anisakis (YPM IZ 095327).jpeg» (CC0), «003 Anisakis nematode parasites in mackerel fish caught in Norway.jpg» (CC BY 3.0). Fotografie, non acquerelli: meglio gli acquerelli della master.

**File:** `Cucina_Lez2_Parte1_1080p_v2.mp4.parte_00/01` (+ sha256 in `SHA256SUMS_v2.txt`, anche del file intero), `timeline_Parte1_v2.json`, `scheda_pubblicazione_Parte1_v2.json` (rigenerata con `scheda_da_timeline.py` sul video v2: identica alla v1), foglio fotogrammi e json di `controllo_rapido.py` (**ESITO OK**: 37,58 min, −16,6 LUFS, picco −2,7 dBTP, nessuna pausa muta, nessun nome nel piè, nessuna fascia, titolo 2/2 parole). Il `.vtt` e le soste (Q1–Q4) **restano quelli di prima**: tempi e durata identici (2254,7 s, 67641 fotogrammi); la pagina non va aggiornata. Parte 2: **non toccata** (video v1 valido; resta solo AP6).
**Come:** solo la finestra 1235,83–1269,17 s ricodificata (x264 veryfast CRF 19, stesso formato della v1, yuv444p); il resto è copia dei pacchetti originali (fotogrammi fuori finestra identici, verificato su 5 punti); l'audio è copiato byte per byte (md5 identico alla v1).
**Non verificato:** sincronia labbra/voce e timbro (non toccati, audio copiato); non ho riascoltato la finestra. Il foglio dei fotogrammi campiona 1 fotogramma ogni ~94 s: la finestra corretta l'ho controllata con fotogrammi mirati (1239,3 / 1241 / 1255 / 1263,9 / 1264,0 / 1270 s).
