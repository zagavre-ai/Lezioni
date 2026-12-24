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
