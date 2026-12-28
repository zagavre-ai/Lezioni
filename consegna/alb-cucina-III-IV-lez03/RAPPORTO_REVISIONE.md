> **Aggiornato il 28/12:** le sezioni «Consegna», «Misure», «Struttura» e «Cose NON verificate» qui sotto sono quelle della consegna precedente (video senza mappe e senza compiti): **le cifre (durate, pesi, LUFS, picchi) e le frasi «mappe assenti» / «compiti assenti» sono superate** dalla sezione «Mappe inserite 27/12» in fondo, che riporta le misure dei video nuovi.

> **Aggiornato il 28/12:** le sezioni «Consegna», «Misure», «Struttura» e «Cose NON verificate» qui sotto sono quelle della consegna precedente (video senza mappe e senza compiti): **le cifre (durate, pesi, LUFS, picchi) e le frasi «mappe assenti» / «compiti assenti» sono superate** dalla sezione «Mappe inserite 27/12» in fondo, che riporta le misure dei video nuovi.

# RAPPORTO DI REVISIONE · alb-cucina-III-IV-lez03 · «Pasticceria»
Laboratori dei servizi enogastronomici · settore cucina. Due Parti: Parte 1 (argomenti 1–5), Parte 2 (argomenti 6–10, aperta dallo spiegone).

## Misure
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | 51 min 25 s | 42 min 30 s |
| Peso | 153 MB | 121 MB |
| LUFS | −16,2 | −16,6 |
| Picco | −1,0 dBTP | −1,3 dBTP |
| Pause mute > 2,5 s | nessuna | nessuna |
| controllo_rapido.py | ESITO OK | ESITO OK |
| Scatto jingle quiz (controllo_jingle.py) | 5/5, scarto ≤ 0,002 s | 5/5, scarto ≤ 0,002 s |

Video 1920×1080, 30 fps, x264, AAC 192k 48 kHz. Dispensa: A4 orizzontale, 145 pagine, testo invisibile, copertina solo materia e titolo, piè di pagina «materia · Pagina N».
Timbro (acuti > 4 kHz meno voce > 100 Hz) confrontato con l'originale su 4 passaggi: differenza da −0,5 a −1,0 dB (limite −9/−20 dB: la voce non è alterata).

## Cosa è stato fatto
Sigla, copertina con voce di benvenuto (intro della prof ≤ 3 min), per ogni argomento: titolo, prof nel tondo ripulito con fascia gialla, card intere (max 3) che si accendono alla frase, approfondimento animato Kore con acquerello, «ora torniamo dalla professoressa», pillola di ripasso, quiz da 5 domande (nei json della piattaforma). Fine: glossario, ripasso finale, verifica di sbarramento (12 domande, soglia 80% = 10), sigla finale con diritti. Tagli: pause della prof > 1,2 s portate a 0,6 s solo tra due frasi. Tabella con la fine di ogni pezzo: `tabella_tagli.md` (tutti «frase finita: sì»). Sottotitoli `.vtt` fatti sul video finale, con i termini corretti dal materiale (brisée, entremets, mousseline, Theobroma, ganache…).

## Anomalie nel materiale della prof (non corretti, come li dice lei)
- Il PDF dice «Laboratorio… Settore Cucina» (singolare); la materia è usata come da avvio: «Laboratori dei servizi enogastronomici · settore cucina».
- Azoto liquido: nel PDF −195,82 °C, sullo schermo −195,82; la voce RIP8 dice «meno centonovantacinque». Da ricontrollare (si può rigenerare la voce).
- Due righe «40 °Bé» (piccola bolla / grande bolla) nel PDF.
- Gianduia: nocciole 20–40 g; «W <130-170» scritto in modo strano.
- Refusi della trascrizione automatica corretti solo nei sottotitoli (es. «Mad Lane» → madeleine).

## Controllo separato (agente diverso da chi ha montato)
Trovati e corretti: (1) negli approfondimenti, spiegone e ripasso finale l'immagine copriva il testo a destra: ora immagine a sinistra e testo a destra, riverificato su fotogramma; (2) taglio dell'argomento 5 a metà frase («Lo zucchero viene…») e dell'argomento 8 (finiva con «è, diciamo» e iniziava con «Um»): spostati su fine frase; (3) la tabella dei tagli era calcolata male: rifatta dalla trascrizione del video finale (21 pezzi, tutte «frase finita: sì»). Residuo: il piè di pagina dice «Laboratori dei servizi enogastronomici · settore cucina · Pagina N» (materia come da avvio): la master confermi.

## Cosa NON è stato verificato / limiti
- Verifica di sbarramento: la voce `L3_VERIFICA` della master dice «quindici domande», ma il test ne ha **12**. Nel video la scheda dice «12 domande» sullo schermo; è stata usata la scheda senza la voce errata. **Serve `L3_VERIFICA_R2`** («dodici domande»): ho già scritto alla master. Appena arriva rifaccio solo il pezzo.
- Sorgente a 480p e tondo di circa 64 px: il tondo è ingrandito 2× e resta morbido. Non migliorabile.
- Il PDF non contiene mappe: nessuna mappa, ogni argomento si chiude con la pillola; nessun PDF MAPPE. Nessun compito assegnato dalla prof: nessun intro «Compiti», nessun compiti.json.
- Immagini del PDF troppo piccole: non usate. Nessuna immagine presa dal web: solo i 12 acquerelli della master.
- Labbra/voce (≤ 0,04 s): i pezzi sono tagliati dall'originale in sincrono sullo stesso flusso; non ho misurato di nuovo a parte.
- Controllo dei 10 punti card/voce e trascrizione delle voci Kore: confronto fatto dalla master (r ≥ 0,99); non ripetuto da me.
- Controllo separato: foglio fotogrammi, json e tabella controllati da un agente a parte (esito nel messaggio alla master).

## Proposte di taglio (decide Sara)
Elenco di 84 pause > 1,2 s e tempi degli argomenti in `piano_tagli_proposta.json` (ramo voci). Nessun taglio di intere parti della prof è stato fatto.

## Fonti
Nessuna immagine esterna. Illustrazioni: acquerelli generati dalla master (`immagini.json`). Testi: solo PDF e lezione della prof.

## Mappe inserite 27/12 (e compiti 28/12) · Pasticceria
Riconsegna con le mappe della docente (ridisegnate in vettoriale, colori BES, legenda, costruite riquadro per riquadro con la voce Kore) e con i **compiti** della docente (intro «Compiti» con jingle, un compito alla volta con il bordo giallo letto dalla voce Kore, riga di chiusura). Il resto del video è quello già consegnato, giuntato con dissolvenza di 0,4 s e `trans.wav` (due volte nei 4 s di mappa intera, per evitare pause mute oltre 2,5 s).

### Dove sono le mappe
- **Mappa 1** (pasticceria, dolci e impasti base): Parte 1, dopo l'approfondimento 4.
- **Mappa 2** (creme, meringhe e dessert): Parte 1, dopo l'approfondimento 5.
- **Mappa 3** (zucchero, cioccolato, gelato e farine): Parte 2, dopo l'approfondimento 9.
- **Mappa 4** (commercio equo e materie prime): Parte 2, dopo l'approfondimento 10.
Ogni scena: `trans.wav`, voce Kore da +1 s, un riquadro alla volta (giallo finché la voce lo dice), mappa intera ferma 4 s. Punti di taglio trovati sui fotogrammi (dissolvenza tra approfondimento e pillola); mai dentro la voce della docente.

### Dichiarazioni
- **Titoli scritti da noi** con le parole del riquadro centrale della docente (nessuna mappa aveva la domanda; testi nel ramo `mappe-%(T)s`).
- **Colori BES** per significato (l'abbinamento è nostro; le mappe originali avevano altri colori); il lilla è usato solo per «Obiettivo» nella mappa 4. Da ricontrollare.
- **Mappa 3:** circa 60 righe: sta a 34 px solo con 4 colonne e circa 10 px di margine in basso.
- **Sigla TpT** (marzapane): nella voce «TpT, cioè tant pour tant»; «tant pour tant» **non è nel materiale della docente** (aggiunto per la regola BES sulle sigle): da confermare o togliere. «Forza W»: la voce dice «forza doppia vu»; il valore «W <130-170» già segnalato in consegna resta com'è.
- **Livelli:** nella mappa 1 «Pasticceria fresca:» e i quattro elementi dopo sono allo stesso livello, come nell'originale (probabile refuso di livello, non toccato). Linee dell'originale senza punta e in parte oblique: ora frecce ortogonali con la punta.
- **Refusi:** nessuno trovato.
- **Compiti:** testo esatto da `mappe/compiti_cucina_tecnologie.json`; nella voce «Costituzione… articolo nove» e simili sono scritti in lettere, parentesi sciolte con virgole; `compiti.json` nel ramo.

### Misure
- Parte 1: 51.4 → 53.8 min, 96807 fotogrammi attesi, 152 MB; mappe inserite 2; compiti no. **controllo_rapido.py: ESITO OK**; LUFS -16.9, picco -1.4 dBTP; pause mute oltre 2,5 s: nessuna; nome docente nel piè di pagina: no; fasce sulle schede: no; schermate uguali oltre 3 min: nessuna. Foglio dei fotogrammi e json accanto al video.
- Parte 2: 42.5 → 46.3 min, 83346 fotogrammi attesi, 128 MB; mappe inserite 2; compiti sì. **controllo_rapido.py: ESITO OK**; LUFS -16.7, picco -3.3 dBTP; pause mute oltre 2,5 s: nessuna; nome docente nel piè di pagina: no; fasce sulle schede: no; schermate uguali oltre 3 min: nessuna. Foglio dei fotogrammi e json accanto al video.

### Cosa NON è stato fatto o verificato
- **Spiegone e mappa finale:** non inseriti. La docente non ha fatto una mappa unica (§6: non si inventa). Le proposte degli agenti di preparazione sono nel ramo `mappe-alb-cucina-III-IV-lez03` (`piano_inserimento.json`); decide la master.
- **Dispensa:** non rifatta con le pagine delle mappe e dei compiti (il LEGGIMI non la chiedeva); il PDF delle mappe è a parte.
- **Voci Kore:** generate e controllate dalla master. Io le ho trascritte con il riconoscimento automatico (modello multilingue), che sbaglia molte parole italiane: **non vale come confronto parola per parola**. L'ho usato solo per i tempi di ogni riquadro (inizio della frase, agganciato alle pause della voce). I tempi sono controllati sul foglio dei fotogrammi, non riquadro per riquadro.
- **Confronto mappe con gli originali:** fatto a vista (ingrandimenti 2×) dall'agente di preparazione, non con un programma.
- **Scheda dei compiti:** nella grafica compare il testo «centro studi TELESIO», non il logo.
- Sincronia labbra/voce e timbro del docente: non toccati (il video originale è intatto, solo giuntato nei punti sotto).

## Mappe inserite 27/12 (e compiti 28/12) · Pasticceria
Riconsegna con le mappe della docente (ridisegnate in vettoriale, colori BES, legenda, costruite riquadro per riquadro con la voce Kore) e con i **compiti** della docente (intro «Compiti» con jingle, un compito alla volta con il bordo giallo letto dalla voce Kore, riga di chiusura). Il resto del video è quello già consegnato, giuntato con dissolvenza di 0,4 s e `trans.wav` (due volte nei 4 s di mappa intera, per evitare pause mute oltre 2,5 s).

### Dove sono le mappe
- **Mappa 1** (pasticceria, dolci e impasti base): Parte 1, dopo l'approfondimento 4.
- **Mappa 2** (creme, meringhe e dessert): Parte 1, dopo l'approfondimento 5.
- **Mappa 3** (zucchero, cioccolato, gelato e farine): Parte 2, dopo l'approfondimento 9.
- **Mappa 4** (commercio equo e materie prime): Parte 2, dopo l'approfondimento 10.
Ogni scena: `trans.wav`, voce Kore da +1 s, un riquadro alla volta (giallo finché la voce lo dice), mappa intera ferma 4 s. Punti di taglio trovati sui fotogrammi (dissolvenza tra approfondimento e pillola); mai dentro la voce della docente.

### Dichiarazioni
- **Titoli scritti da noi** con le parole del riquadro centrale della docente (nessuna mappa aveva la domanda; testi nel ramo `mappe-alb-cucina-III-IV-lez03`).
- **Colori BES** per significato (l'abbinamento è nostro; le mappe originali avevano altri colori); il lilla è usato solo per «Obiettivo» nella mappa 4. Da ricontrollare.
- **Mappa 3:** circa 60 righe: sta a 34 px solo con 4 colonne e circa 10 px di margine in basso.
- **Sigla TpT** (marzapane): nella voce «TpT, cioè tant pour tant»; «tant pour tant» **non è nel materiale della docente** (aggiunto per la regola BES sulle sigle): da confermare o togliere. «Forza W»: la voce dice «forza doppia vu»; il valore «W <130-170» già segnalato in consegna resta com'è.
- **Livelli:** nella mappa 1 «Pasticceria fresca:» e i quattro elementi dopo sono allo stesso livello, come nell'originale (probabile refuso di livello, non toccato). Linee dell'originale senza punta e in parte oblique: ora frecce ortogonali con la punta.
- **Refusi:** nessuno trovato.
- **Compiti:** testo esatto da `mappe/compiti_cucina_tecnologie.json`; nella voce «Costituzione… articolo nove» e simili sono scritti in lettere, parentesi sciolte con virgole; `compiti.json` nel ramo.

### Misure
- Parte 1: 51.4 → 53.8 min, 96807 fotogrammi attesi, 152 MB; mappe inserite 2; compiti no. **controllo_rapido.py: ESITO OK**; LUFS -16.9, picco -1.4 dBTP; pause mute oltre 2,5 s: nessuna; nome docente nel piè di pagina: no; fasce sulle schede: no; schermate uguali oltre 3 min: nessuna. Foglio dei fotogrammi e json accanto al video.
- Parte 2: 42.5 → 46.3 min, 83346 fotogrammi attesi, 128 MB; mappe inserite 2; compiti sì. **controllo_rapido.py: ESITO OK**; LUFS -16.7, picco -3.3 dBTP; pause mute oltre 2,5 s: nessuna; nome docente nel piè di pagina: no; fasce sulle schede: no; schermate uguali oltre 3 min: nessuna. Foglio dei fotogrammi e json accanto al video.

### Cosa NON è stato fatto o verificato
- **Spiegone e mappa finale:** non inseriti. La docente non ha fatto una mappa unica (§6: non si inventa). Le proposte degli agenti di preparazione sono nel ramo `mappe-alb-cucina-III-IV-lez03` (`piano_inserimento.json`); decide la master.
- **Dispensa:** non rifatta con le pagine delle mappe e dei compiti (il LEGGIMI non la chiedeva); il PDF delle mappe è a parte.
- **Voci Kore:** generate e controllate dalla master. Io le ho trascritte con il riconoscimento automatico (modello multilingue), che sbaglia molte parole italiane: **non vale come confronto parola per parola**. L'ho usato solo per i tempi di ogni riquadro (inizio della frase, agganciato alle pause della voce). I tempi sono controllati sul foglio dei fotogrammi, non riquadro per riquadro.
- **Confronto mappe con gli originali:** fatto a vista (ingrandimenti 2×) dall'agente di preparazione, non con un programma.
- **Scheda dei compiti:** nella grafica compare il testo «centro studi TELESIO», non il logo.
- Sincronia labbra/voce e timbro del docente: non toccati (il video originale è intatto, solo giuntato nei punti sotto).

## Correzioni 28/12 (revisione v2) · Pasticceria
Video nuovi: `Cucina_Lez3_Parte1_1080p_v2` e `Cucina_Lez3_Parte2_1080p_v2` (a pezzi da 90 MB, sha256 accanto). Corretti solo i punti sotto; il resto è copiato fotogramma per fotogramma dal video precedente (solo le scene toccate sono ricodificate).

### Difetto 1 · Parte 2, pezzo D9b del docente finiva a metà frase — CORRETTO
- Vero: il video finiva su «Per chi soffre di celiachia possiamo utilizzare delle farine ovviamente…» (frase non finita), mentre la tabella dei tagli dichiarava la fine a 33:54.
- Ora il pezzo finisce nella pausa dopo «…è in grado di assorbire al meglio l'acqua.» (taglio a 2034,733 s del video vecchio: la frase chiude a 2034,51 s, la frase successiva comincia a 2034,95 s; nella pausa il livello è −31 dB). Tolti 5,167 s (da 2034,733 a 2039,9 s del video vecchio): la voce della docente tolta è solo la frase non finita; nessuna parola aggiunta o cambiata. Dissolvenza audio di 30 ms in uscita, 20 ms in ingresso.
- Tabella: D9b · Parte 2 · fine 33:54 (2034,7 s) · «…è in grado di assorbire al meglio l'acqua.» · frase finita: **sì**.
- Conseguenza da sapere: le card della pagina 42 («Farine di pseudocereali…», «Polveri di frutta secca…», «Polveri di legumi…») erano mostrate durante la frase tolta e ora non compaiono più; le parole che le accompagnavano erano appunto la frase non finita.
- Aggiornati: tempi di tutte le scene dopo il taglio (−5,167 s), `.vtt` (tolti i due cue della frase non finita, cue successivi spostati; corretto anche «Fizika» → «Fisica» in un cue), `timeline_Parte2_v2.json`, `scheda_pubblicazione_Parte2_v2.json`, `soste_alb-cucina-III-IV-lez03-p2.json` (ogni tempo verificato con un fotogramma sulla scheda blu).
- **Nuova durata Parte 2: 2773,00 s (46:13), 83190 fotogrammi.** La pagina (CFG.dur e soste Q9, Q10, VF) va aggiornata dalla master: Q6 561,968 · Q7 1203,124 · Q8 1666,457 · Q9 2258,650 · Q10 2547,653 · VF 2683,471.

### Difetto 2 · Parte 1, copertina con titolo e argomenti tagliati — CORRETTO
- Vero: l'acquerello copriva il testo (titolo «Pa», elenco «La pas…»).
- Rifatta la scena copertina (0:15,2–0:47,9; 984 fotogrammi): testo sulla sinistra con la stessa grafica della slide del titolo (stesso carattere, stessi colori, titolo esatto «Pasticceria», «Parte 1» e i 5 argomenti interi), acquerello a destra intero e con margine. Dissolvenze in ingresso e in uscita identiche a prima (stessa curva di luminosità); nessun riquadro del docente. La voce di benvenuto non è stata toccata.
- L'acquerello è quello già nel video (ritagliato dal fotogramma 1920×1080 e ridotto all'88%), non il file originale della master: non perde nitidezza ma non è più grande di prima.
- Controllato su fotogrammi a 15,8 · 16,5 · 30 · 46,5 · 47,4 s.

### Difetto 3 · Parte 2, scheda finale muta ~7 s — CORRETTO alla radice (non accorciando la scheda)
- Causa trovata: l'audio era più corto del video (Parte 2: 2772,3 contro 2778,2 s; Parte 1: 3224,4 contro 3226,9 s) perché le scene delle mappe avevano l'audio più corto di circa 1 s ciascuna. Quindi dopo ogni mappa tutte le voci arrivavano in anticipo: nella Parte 2 il quiz 10 di 1,9 s, la voce dei compiti di 5,9 s (la voce stava leggendo quando sullo schermo c'era ancora l'intro «Compiti», e la riga finale «Svolgi i compiti…» era già stata detta quando la card compariva).
- Misurato per correlazione tra le voci Kore del ramo `voci-` (e i jingle `quiz.wav` e `titolo.wav`) e l'audio del video: dopo la correzione tutte le voci cadono alla stessa distanza dall'inizio della loro scena in tutta la Parte (Parte 2: +1,2–1,4 s per gli approfondimenti, +2,2–2,3 s per le pillole; Parte 1: +1,2–1,45 e +2,3–2,4; compiti +3,50 s dopo l'inizio della scena, cioè dopo l'intro).
- Cosa ho fatto sull'audio (solo silenzio inserito nelle pause, nessuna parola toccata): Parte 1: +1,18 s dopo la mappa 1 e +1,17 s dopo la mappa 2 (metà in ciascuna delle due pause tra i `trans`); Parte 2: +1,00 s dopo la mappa 3 e +0,92 s dopo la mappa 4, e +3,95 s prima della voce dei compiti, dove nell'intro «Compiti» mancava il jingle: ho inserito `titolo.wav` (kit) a +0,1 s dall'inizio della scena, come nelle schede dei titoli.
- Risultato: audio e video hanno la **stessa durata** in tutte e due le Parti (P1 3226,933 s / 96808 fotogrammi; P2 2773,000 s / 83190 fotogrammi). Dopo l'ultima voce della Parte 2 restano ~1,0 s di silenzio (la voce finisce a ~2771,95 s, il video a 2773,0). La scheda finale non è stata accorciata perché la voce ora la riempie.
- La sigla finale (kit) parte ~0,4 s prima del cambio di scena (per non lasciare una pausa mute di 2,8 s tra il jingle della verifica e la sigla): non si nota ma lo dichiaro.
- **Lip sync del docente dopo la mappa 1** (Parte 1) e dopo la mappa 3 (Parte 2): il video precedente aveva l'audio in anticipo di 1,2–2,4 s in quei tratti; ora l'audio è riallineato per costruzione (l'audio e il video del docente erano stati tagliati insieme prima dell'inserimento delle mappe). **Non ho misurato la sincronia delle labbra** (la misura sul movimento della bocca nel tondo non è affidabile: correlazione 0,08): da controllare ascoltando.

### Misure dei video v2
- Parte 1: ESITO OK (`controllo_rapido.py`), −16,9 LUFS, picco −2,2 dBTP, nessuna pausa mute oltre 2,5 s, 152 MB, 1920×1080 30 fps, decodifica completa senza errori.
- Parte 2: ESITO OK (`controllo_rapido.py`), −16,7 LUFS, picco −2,7 dBTP, nessuna pausa mute oltre 2,5 s (la più lunga 2,41 s, tra il jingle della verifica e la sigla finale), 128 MB, 1920×1080 30 fps, decodifica completa senza errori. Foglio dei fotogrammi guardato: schede blu a tutto schermo, tondo, piè di pagina solo materia e pagina, intro «Compiti» con la card del compito.

### NON verificato / limiti
- Manca `tesseract` (non installabile qui): nel controllo rapido i due controlli OCR (nome del docente nel piè di pagina, titolo in copertina) non valgono; fatti a vista sui fogli e sulla copertina.
- Voci non riascoltate né trascritte (nessun riconoscimento vocale disponibile): l'allineamento è misurato sull'inviluppo del volume, non sulle parole.
- Non ricontrollati: dispensa, PDF delle mappe, sottotitoli di Parte 1 (invariati), la sosta/quiz della Parte 1 (tempi invariati, video invariato nei tempi).
- Non toccate le migliorie non bloccanti (approfondimento 3 di 0,6 s, card oltre 60 s, tondo vuoto a 33:00 della Parte 1, rapporto vecchio con «spiegone non inserito», ecc.).
