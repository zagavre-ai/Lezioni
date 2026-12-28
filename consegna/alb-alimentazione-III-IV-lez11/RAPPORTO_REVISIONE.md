# RAPPORTO DI REVISIONE · Scienza e cultura dell’alimentazione · «Micronutrienti» (modello Gonna)

Tag: `alb-alimentazione-III-IV-lez11` · una sola Parte · stato proposto: REVISIONATA. Nessun numero di lezione nel materiale per lo studente.

## 1. File consegnati
| Parte | Durata | Peso | Fotogrammi | Volume | Picco | Controllo rapido |
|---|---|---|---|---|---|---|
| 1 | 62 min 18 s (3737,9 s) | 305 MB (4 pezzi da 90 MB + sha256) | 112137 = 3737,908 × 30 | −16,4 LUFS | −1,2 dBTP | ESITO OK |

1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k a 48 kHz, una sola codifica. Per ricomporre: `cat *.mp4.part* > Scienza_alimentazione_Lez11_Parte1_1080p.mp4` (il primo rigo di `.sha256` è l’hash del file intero).
Con il video: `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json`, `compiti.json` (5 compiti), `quiz_argomenti.json` (5 quiz da 5 domande), `verifica_sbarramento.json` (6 domande del test Excel), `foglio_fotogrammi_*.jpg` e `controllo_rapido_*.json` (rigenerati sul video finale), `jingle.txt`, `tabella_tagli.md`, `Dispensa_Micronutrienti.pdf` (100 pagine, A4 orizzontale, strato di testo invisibile), `Mappe_Micronutrienti.pdf` (copertina con «MAPPE», 5 mappe, mappa finale). I sorgenti del montaggio sono sul ramo `claude/cool-gates-u3g6q8` (cartella `lez11/`).
Durata 62,3 min: una sola Parte (fino a circa 65).

## 2. Struttura montata
Sigla 15 s → copertina con voce di benvenuto → introduzione della prof (2 min, sotto i 3) → slide degli argomenti → per ogni argomento: titolo con jingle, prof con slide sincronizzate, approfondimenti animati Kore (9 in tutto, acquerello della master), mappa costruita ramo per ramo con la voce, pillola di ripasso (jingle `repaso`), quiz da 5 domande (`quiz.wav` a +0,5 s) → glossario → ripasso finale → mappa finale → verifica di sbarramento (6 domande, soglia 80%) → sigla finale con avviso dei diritti → intro «Compiti» → 5 compiti letti da Kore con la chiusura «Svolgi i compiti qui sotto e premi Consegna…». Dopo gli approfondimenti che interrompono la prof c’è la scheda «Ora torniamo dalla professoressa».
Argomenti: 1 I micronutrienti: definizione, categorie e stati patologici · 2 Le vitamine · 3 I sali minerali · 4 L’acqua · 5 Biomolecole, fitocomposti e fattori antinutrizionali.

## 3. Cosa è stato verificato (e come)
- **Controllo rapido** (`controllo_rapido.py`) sul video finale: ESITO OK (formato, peso, −16,4 LUFS, −1,2 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata uguale oltre 3 min, titolo in copertina). Ho aperto e guardato il foglio dei fotogrammi: fondo bianco, schede blu a tutto schermo, card a 40 px, tondo con fascia gialla, «Parole chiave» sotto la fascia, piè di pagina «materia · Pagina N», mappe con legenda BES, sigla finale e compiti.
- **Fotogrammi** = durata × 30 (112137). **Scatto del quiz** (`controllo_jingle.py`): scarti +0,031 / +0,011 / +0,041 / +0,012 / +0,043 s (tolleranza dello strumento 0,05 s; la regola chiede 0,0 s: non arrivo a 0,000, residuo di circa un fotogramma).
- **Timbro della prof** (energia sopra 4 kHz rispetto a sopra 100 Hz, finestre da 20 s su tutta la registrazione): originale −18,5 dB (min −23,1, max −14,1), dopo la pulizia −19,1 dB (min −23,4, max −14,7). Media dentro −9…−20; alcune finestre da 20 s scendono sotto −20 (anche nell’originale), mai sotto −25.
- **Tagli del docente**: `tabella_tagli.md` (inizio e fine di ogni pezzo: minuto, parole, frase finita). Tutti e 11 i pezzi finiscono a fine frase secondo la trascrizione automatica e il punto fermo; non ho riascoltato i punti di taglio. Tagli nel silenzio (rumore di fondo −41…−45 dBFS), dissolvenza di 0,35 s sul silenzio. Pause oltre 1,2 s tra due frasi portate a 0,6 s; altre pause oltre 2,5 s a 1 s.
- **Voci Kore**: dal `controllo_voci.json` della master e mia trascrizione automatica con confronto parola per parola (differenze solo numeri scritti in cifre e parole sbagliate dal riconoscimento). Bordi finali sotto 0,03 (0,0 per tutte). **Due voci erano difettose e le ho sistemate io**: `PILLOLA_P5` aveva in testa 17 s di istruzioni di stile lette ad alta voce; `A5_APPROF2` aveva in testa 4 s di frase in più («senza mai sbagliare»). Ho tolto il pezzo iniziale nel silenzio (0,03 s di dissolvenza), il resto è intatto e ritrascritto. Alla master: rigenerarle se preferisce la voce originale.
- **Pause mute**: dopo un primo montaggio trovato un difetto mio (schede titolo, mappe, quiz e verifica con silenzi fino a 6 s; voci di prova rimaste in cache): rifatto con un letto sonoro continuo molto basso e ticchettio del timer più udibile; ricontrollato clip per clip e sul video finale (nessuna pausa oltre 2,5 s). Picco: la prima versione sforava (+6 dBTP dopo la codifica AAC): aggiunto un limitatore a −4,4 dBFS, finale −1,2 dBTP.
- **Parole chiave**: difetto trovato guardando il foglio (le parole chiave scivolavano oltre il bordo inferiore); corretto e rigenerate tutte le clip della prof; rivisto il foglio finale.
- **Card**: ogni card è una frase intera, 3 al massimo per slide (calcolato dall’impaginazione); card singola accesa più a lungo: 79 s (A1_P1 e A4_P1), 70 s (introduzione), 63 s (A5_P4): oltre 60 s, **non bloccante**; sotto i 90 s di Caputi.
- **Controllo §11 con agente separato**: vedi sezione 4.

## 4. Cosa NON è stato verificato
- **Sincronia labbra/voce 0,04 s non misurata**: il tondo (webcam originale, 56×56 px ingrandito ×5) e la voce vengono dallo stesso file e dallo stesso taglio; nessuna misura separata. Il tondo è sfocato perché l’originale è di 62 px.
- Non ho ascoltato le voci Kore: pronuncia dei nomi stranieri e latini (Castle, rodopsina, allicina, carvacrolo, capsidiolo, apiolo, umulone, EGCG) non verificata a orecchio, solo dalla trascrizione automatica. Controllo parola per parola fatto sulle trascrizioni automatiche, che sbagliano parole (es. «casl» per Castle): da riascoltare: PILLOLA_P5, MAPPA_M2, A2_APPROF2, GLOSSARIO, COMPITI.
- **Quiz e verifica**: le 25 domande dei quiz sono scritte da me dal materiale della prof (3 risposte): **la master deve approvarle**; le domande della verifica sono quelle del test Excel (6 domande, 1 giusta e 5 sbagliate nel file, mostrate con 3 opzioni scelte con un seme fisso).
- Card accese al momento giusto: non misurate a 10 punti con la trascrizione; l’accensione è calcolata sui tempi delle parole della trascrizione.
- Tabella dell’acqua (bilancio idrico) rifatta in HTML: confronto a 4× con l’originale della prof fatto a vista dall’agente separato (vedi sotto), non con una misura al millesimo.
- Dispensa: testo invisibile presente (titoli, card, parole chiave); il tondo della prof nelle pagine è vuoto (anello senza foto), perché la dispensa è fatta dai fotogrammi delle slide. Quiz con domande, glossario e verifica sono presenti come pagine.
- Sottotitoli `.vtt`: dalla trascrizione automatica del video finale con correzione dei termini noti e riempitivi («um», «uh») tolti; **non riletti uno per uno**.
- Immagini degli approfondimenti: acquerelli della master 1376×768; IMG_AGLIO e IMG_LUPPOLO sono arrivate ma non usate (nessuna scena le richiede).

### Esito del controllo separato (agente che non ha montato la lezione, lavora su foglio, json e PDF)
Nessun difetto bloccante certo. Punti sollevati e mia risposta:
- **Copertina e sigla finale non erano sul foglio** (campiona ogni circa 2,5 min): ho guardato a mano i fotogrammi a 0:22 (copertina con titolo esatto), 60:35 (sigla finale del kit con avviso dei diritti), 60:39 (intro «Compiti») e 60:43 (compito 1): ci sono.
- **Scritte delle mappe**: dal CSS delle scene le scritte dei riquadri sono a 34 px (titoli dei rami 34 px grassetto), legenda 30/26 px, nota «Sigle:» 28 px (sotto i 30: non bloccante). Non misurato sui pixel del video.
- **Fondo grigio a 40:14**: è la dissolvenza (veli di 0,35 s tra un pezzo e l’altro), non una scheda.
- **Fine di A4_P1** («…già di disidratazione. messe in atto.»): l’ultimo frammento «messe in atto.» è un segmento di 1 s della trascrizione, separato da 2,8 s di pausa dalla frase seguente. Non l’ho riascoltato: se è un frammento di frase lasciato a metà, va tolto (taglio da 1 s a fine pezzo). **Da ascoltare: fine del pezzo, al minuto 30:01 del video.** Tutti gli altri pezzi finiscono su frase intera.
- Dispensa: in 30 pagine il piè di pagina è solo nell’immagine e non nello strato di testo; il numero «Pagina N» è quello della slide nel video (le pagine 97–100 dicono tutte 95, perché è una sola scheda animata). Non bloccante.
- Tabella del bilancio idrico: tutte le scritte e i numeri uguali all’originale; differenze grafiche: righe di griglia interne in più, «Acqua endogena o metabolica» su due righe, riga «ml = millilitri» aggiunta. Rette e curve non misurate al millesimo (§8 non fatto).

## 5. Anomalie del materiale della prof (restano come le dice lei; da portare a Sara)
- Nome della materia: il pptx dice «Scienze e cultura dell’alimentazione», il PDF dei compiti, la release e la master «Scienza e cultura dell’alimentazione» (usato).
- Refusi nel PDF: «ciraca», «perchè/poichè», «peperono», «flavonoico», «ergocalciferol», «La lisozima» (poi «Il lisozima»), «(Gram)», punto elenco «- UV» spezzato.
- «Rapporto ottimale Ca/P è 2:1» riportato com’è. Acqua 60–75% del peso (PDF) contro 60% (Excel).
- A voce la prof dice «vitamina P» per PP/B3 e «umulone/lupolo».
- Mappa 2: il riquadro «Categorie principali» ripete la mappa 1. Mappa 4: il riquadro «Bilancio idrico» è staccato e ha il testo piccolo. I titoli delle mappe non sono domande: ne ho scritti io, con le sue parole.
- La conclusione (A5_P4) non ha testo nel PDF: le card vengono dalle frasi dette.
- A voce non cita alcune voci del PDF (carvacrolo, apiolo, tomatina, esperidina, baicalina…): restano nelle mappe come nel PDF.
- Nel video della prof compare il logo della registrazione sotto la webcam: il tondo è ritagliato sopra il logo.

## 6. Refusi corretti nelle nostre slide (la master li ricontrolla)
«ciraca» → «circa» · «perchè/poichè» → «perché/poiché» · «peperono» → «peperone» · «flavonoico» → «flavonoide/flavonoidi» · «ergocalciferol» → «ergocalciferolo» · «La lisozima» → «Il lisozima» · «caria» → «carie». Le sigle (mg, ml, kcal, ADH, UV, ATP, EGCG, LARN) sono spiegate tra parentesi anche dove il PDF non le spiega.

## 7. Immagini
Dieci acquerelli della master (1376×768), nessuno tagliato. Nessuna immagine di persone reali. Unica immagine del materiale della prof: tabella del bilancio idrico (829×250), rifatta in HTML.

## 8. Proposte di taglio della prof (decide Sara)
Nessun taglio fatto oltre alle pause. Candidati da valutare: i riempitivi isolati («Um», «Uh») e le divagazioni attorno ai segmenti 127–135 della trascrizione (argomento 4).

---

## Correzioni 28/12 (dopo il controllo C2) · video v2

Consegna: `Scienza_alimentazione_Lez11_Parte1_1080p_v2.mp4` (3 pezzi da 90 MB + `.sha256`), `…_v2.vtt`, `timeline_Parte1_v2.json`, `scheda_pubblicazione_Parte1_v2.json`, `soste_alb-alimentazione-III-IV-lez11-p1.json`, `Dispensa_Micronutrienti.pdf` aggiornata, foglio fotogrammi e json del controllo rapido sul v2. Il video v1 (e il suo foglio/json) restano nella storia del ramo, non più nella cartella. Non rifatto il montaggio: toccate solo 7 scene.

### Bloccante 1 · risposte di quiz e verifica visibili nel video — CORRETTO
Verificato sul v1: in tutti e 5 i quiz e nella verifica la risposta giusta si accendeva in verde, le altre si spegnevano e compariva la riga con «✓». Il difetto era vero.
- **Quiz 1–5:** la scheda lunga 60 s è sostituita da una scheda breve di 7,0 s (210 fotogrammi), stessa grafica blu scuro animata: «QUIZ · 5 domande · per continuare serve almeno l'80% (4 risposte esatte su 5)», piè di pagina con lo stesso numero di pagina di prima. Niente domande, niente opzioni, niente risposte, niente spiegazioni nel video: le domande restano solo nella pagina della lezione (`quiz_argomenti.json`, invariato). Il jingle `quiz.wav` è quello del v1, a +0,5 s dall'inizio della scheda (misurato nel v2: scarto +0,031/+0,032/+0,032/+0,032/+0,032 s rispetto alla timeline, cioè 1 fotogramma, come nel v1; rispetto al primo fotogramma della scheda il jingle cade a +0,50 s).
- **Verifica di sbarramento:** la scheda di 110,9 s (voce Kore «Verifica finale. Rispondi alle sei domande…», jingle, poi 6 domande con rivelazione) è ridotta a 12,4 s: titolo «VERIFICA FINALE», «6 domande · per superarla serve almeno l'80% (5 risposte esatte su 6)», voce Kore e jingle **del v1 intatti** (non servono voci nuove), niente domande né risposte. La verifica resta dentro il video come scheda con sosta, e le sei domande del test Excel restano nella pagina (`verifica_sbarramento.json`, invariato).
- Dissolvenza di uscita di 0,5 s sul testo e di 0,3 s sull'audio a fine scheda. Piè di pagina: i numeri «Pagina N» saltano dopo ogni quiz (es. dal quiz di Pagina 9 si passa a Pagina 14) e dopo la verifica, perché le pagine di domande non ci sono più; non rinumerati per non toccare le altre scene.
- **Soste da aggiornare nella pagina** (`soste_alb-alimentazione-III-IV-lez11-p1.json`, inizio scheda + 1,8 s, verificato con un fotogramma per ciascuna: tutti sulla scheda «QUIZ» / «VERIFICA FINALE»): Q1 405,67 · Q2 957,05 · Q3 1281,10 · Q4 1901,12 · Q5 3047,55 · VF 3257,57. Durata nuova: **3372,78 s (56 min 13 s)**, v1 3737,91 s. Anche `inizio_s`/`quiz_s` degli argomenti in `scheda_pubblicazione_Parte1_v2.json` sono ricalcolati: **la pagina va aggiornata dalla master** (durata + soste).
- **Dispensa:** le pagine dei quiz (5 per quiz) e della verifica (6) mostravano le risposte: sostituite con una sola pagina per quiz e una per la verifica (scheda come nel video, con testo invisibile). Ora 75 pagine (erano 100), «Pagina N» come nel video.
- Come: ricodificati solo i gruppi di fotogrammi attorno alle sette scene (da un fotogramma chiave all'altro, x264 veryfast CRF 19, stesse impostazioni), il resto del video è copiato senza ricodificare; l'audio è ricodificato una volta (AAC 192k, 48 kHz) con un guadagno di −0,3 dB e un limitatore perché la ricodifica aveva portato il picco a −0,6 dBTP.

### Bloccante 2 · frammento «messe in atto.» a fine A4_P1 — CONFERMATO come frammento, tolto
- Non ho potuto trascrivere: il modello di riconoscimento vocale non è scaricabile (rete bloccata verso huggingface.co), quindi **nessuna conferma da trascrizione locale**. Ho analizzato l'audio (volume a finestre da 0,1 s) e il .vtt: frase finita «…già di disidratazione.» a 1799,3 s; pausa vera a 1799,7–1800,1 s (−37…−41 dB, rumore di fondo); poi **un brevissimo parlato di circa 1 s (1800,2–1801,25 s, −15…−20 dB)**, cioè il «messe in atto.» del .vtt, senza frase che lo regga prima; poi silenzio fino alla scheda successiva. È una coda senza inizio dopo una frase già conclusa: tagliata.
- Taglio nella pausa a 1800,133 s (v1): dissolvenza video 0,35 s verso il blu notte della scheda, audio con dissolvenza di 25 ms nel rumore di fondo. Tolto 1,7 s (51 fotogrammi); nient'altro toccato. Cue tolta dal .vtt (e tutti i tempi dei sottotitoli sono riallineati).
- **Da riascoltare a Sara/master:** non ho una prova di trascrizione che quel frammento fosse la coda di una frase tagliata (e non, per esempio, un commento a parte della prof): l'ho tolto perché era un parlato senza inizio. Se la master lo vuole indietro, basta rimettere la finestra 1800,2–1801,25 s del v1.

### Misure sul v2
- Durata 3372,78 s (56,2 min); fotogrammi video 101183 = 3372,767 × 30; 1920×1080, 30 fps, h264 + AAC 192k 48 kHz; peso 229 MB (3 pezzi + sha256 del file intero nel primo rigo).
- `controllo_rapido.py` sul v2: **ESITO OK** (nessun errore: −16,7 LUFS, picco −1,5 dBTP, nessuna pausa muta, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, titolo in copertina 1/1). Foglio dei fotogrammi guardato: schede blu a tutto schermo, piè di pagina «materia · Pagina N», tondo con fascia gialla, mappe con legenda BES.
- Controllo fatto con strumenti miei sul file finale: decodifica completa del video senza errori; silenzi sotto −45 dB di almeno 2 s: 18, tutti tra 2,13 e 2,45 s (nessuno oltre 2,5 s; uguali al v1, più quelli ai bordi delle schede nuove: nessuno); a fine pezzo A4_P1 dopo il taglio la pausa è 0,45 s + 0,7 s di leggerissimo suono della transizione + 1,3 s di silenzio.
- Sincronia audio/video: l'audio è stato rimontato campione per campione sulla linea dei fotogrammi del v1 (decodifica con riallineamento ai tempi del file), scambiando le stesse finestre di audio e video; il jingle dei quiz cade a +0,50 s dal primo fotogramma della scheda in tutti e cinque. Il parlato della prof e le sue labbra non sono stati toccati.
- **NON verificato:** trascrizione locale del frammento «messe in atto.» (modello non scaricabile, vedi sopra); la sincronia labbra/voce (0,04 s) non rimisurata (non toccata); non ho riguardato uno per uno tutti i fotogrammi di giunzione fuori da quelli sulle sette scene (visti: A4 e i soste dei quiz e della verifica); le altre migliorie e anomalie del controllo C2 (card oltre 60 s, silenzio digitale a fine pezzo, tondo sfocato, «Pagina 950», nota «Sigle:» a 28 px, sei opzioni nelle domande della verifica, refusi nel .vtt «caria»/«disadratazione» — questi due restano, perché il .vtt è quello del v1 spostato di tempo) non sono bloccanti e non sono stati toccati.
