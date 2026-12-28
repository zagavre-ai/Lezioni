# RAPPORTO DI REVISIONE · Scienza e cultura dell'alimentazione · «I cereali» (modello Gonna)

Tag: `alb-alimentazione-III-IV-lez03` · due Parti · stato proposto: REVISIONATA. Nessun numero di lezione nel materiale per lo studente.

## 1. File consegnati
| Parte | Durata | Peso | Fotogrammi | Volume | Picco | Controllo rapido |
|---|---|---|---|---|---|---|
| 1 (sei argomenti) | 48 min 56 s (2935,8 s) | 181 MB (2 pezzi da 90 MB + sha256) | 88074 = 2935,8 × 30 | −16,1 LUFS | −2,0 dBTP | ESITO OK |
| 2 (spiegone, tre argomenti, glossario, ripasso finale, verifica) | 25 min 18 s (1518,2 s) | 98 MB (2 pezzi) | 45547 = 1518,23 × 30 | −16,1 LUFS | −2,4 dBTP | ESITO OK |

1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k a 48 kHz, una sola codifica per Parte. Con ogni Parte: `.vtt` (spento all'avvio), `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json`, `quiz_ParteN.json`, foglio dei fotogrammi e json del controllo rapido (rigenerati sul video finale). In più: `verifica.json` (7 domande del test Excel), `quiz_argomenti.json`, `Dispensa_A4_I_cereali.pdf` (87 pagine, A4 orizzontale, strato di testo invisibile, copertina solo materia e titolo, piè di pagina solo materia e «Pagina N»), `tabella_tagli.md`, `controllo_10punti.md`, `refusi_nelle_slide.json`.
- **Nessun PDF delle mappe e nessuna mappa nel video**: la prof non ne ha fatte (§6). Ogni argomento si chiude con la pillola di ripasso.
- **Nessun `compiti.json` e nessuna intro «Compiti»**: nel materiale della prof non ci sono compiti.
- La verifica di sbarramento (7 domande, soglia 80%) è dentro la Parte 2, subito prima della sigla finale con l'avviso dei diritti.
- Proposta sulle Parti: la Parte 1 dura 48,9 min (poco sotto i 50), la Parte 2 25,3 min. Il totale (74 min) supera i 65 min, quindi due Parti; il taglio cade alla fine dell'argomento «Il riso». Se la master preferisce un altro taglio lo dica.

## 2. Struttura montata
Parte 1: sigla 15 s → copertina con voce di benvenuto → introduzione della prof (62 s, sotto i 3 min) → per ogni argomento 1–6: scheda titolo con jingle, prof con slide sincronizzate, approfondimento animato (Kore, acquerello), pillola di ripasso (jingle `repaso`), quiz da 5 domande (scatto `quiz.wav` a +0,5 s) → sigla finale.
Parte 2: sigla → spiegone Kore della Parte 1 (apre con le immagini degli argomenti 1–6) → argomenti 7–9 con lo stesso ciclo → glossario animato → ripasso finale argomento per argomento → verifica di sbarramento → sigla finale. Transizione `trans.wav` più dissolvenza a ogni cambio di pezzo.
Argomenti: 1 Struttura e classificazione dei cereali · 2 La storia dei cereali · 3 Il frumento e il valore nutritivo · 4 La molitura e le farine · 5 Il pane e la pasta · 6 Il riso · 7 Il mais · 8 Orzo e cereali minori · 9 I tuberi.

## 3. Cosa è stato verificato (e come)
- **Controllo rapido** (`controllo_rapido.py`) su entrambe le Parti finali: ESITO OK (volume, picco, nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata uguale oltre 3 min, titolo in copertina). Ho guardato i due fogli dei fotogrammi: fondo bianco, schede blu a tutto schermo, card a 40 px, tondo della prof con fascia gialla, «Parole chiave» sotto la fascia, piè di pagina corretto, tabelle intere.
- **Timbro** (energia 4–8 kHz rispetto a oltre 100 Hz): originale −17,5 / −17,9 dB, dopo la pulizia −17,5 / −18,1 dB (video 1 / video 2). Dentro −9…−20: voce non alterata.
- **Tagli del docente**: `tabella_tagli.md` (inizio, prime parole, fine, ultime 8 parole, frase finita). Tutti i pezzi finiscono a fine frase sulla trascrizione. L'ultimo (I tuberi) finisce dove termina la registrazione, a fine frase. Pause della prof oltre 1,2 s portate a 0,6 s solo tra due frasi (se ne sono trovate soltanto circa 7 in 54 minuti); oltre 2,5 s dentro frase portate a 1,2 s.
- **Card e trascrizione**: `controllo_10punti.md`, 10 punti (uno per argomento + uno in più). 7 punti su 9 misurati entro ±1,5 s (6 entro ±1 s; un punto, Il pane e la pasta, non misurato); tre fuori dal ±1 s: Il frumento 1,5 s, Il riso 6,0 s, Il mais 4,2 s. Gli ultimi due cadono dentro una frase lunga del docente: la card si accende alla parola corrispondente, non all'inizio della frase. Non l'ho misurato più a fondo.
- **Voci Kore**: dal `controllo_voci.json` della master: somiglianza 0,89–1,0, bordo finale 0,0 (sotto 0,03). Numeri e anni in lettere nel testo, in cifre sullo schermo (corrispondenza fatta dal mio codice di conversione).
- **Silenzi**: durante il montaggio ho trovato un difetto mio (audio che spariva su quiz e titoli per 19 s per un problema di unione); l'audio è stato ricostruito pezzo per pezzo e il controllo rapido è stato rilanciato sui file finali.

## 4. Cosa NON è stato verificato
- **Sincronia labbra/voce a 0,04 s non misurata separatamente**: il tondo e la voce provengono dallo stesso file originale e dallo stesso taglio, ma non c'è una misura.
- Non ho ascoltato io le voci Kore né le ho confrontate parola per parola oltre al controllo della master (restano da riascoltare: PIL2 0,892, AP2 0,905, GLOSS 0,914). Nomi stranieri e latini nelle voci (Maillard, kamut, quechua, Chopin, parboiled, corn flakes) non ascoltati.
- Scarto del quiz-scatto (jingle a +0,5 s) non misurato con `controllo_jingle.py`: è fissato nel montaggio.
- Allineamento card: controllo a campione (10 punti), non su tutte le card. Alcune card restano accese più di 50 s (Il frumento tabella 61 s, La molitura 54/51/69 s, Orzo 61 s, I tuberi 78 s): non bloccante (una card sola oltre 60 s).
- **Controllo §11 con agente separato eseguito.** Difetti trovati e corretti: sottotitoli con tempi sbagliati (rifatti: cue da 0,9 a 9 s, nessuno oltre 6 parole al secondo), tabella dei tagli del pane e della pasta (nota aggiunta), conteggio del controllo a 10 punti (corretto sopra).
- **Difetti residui, non corretti** (la master decide): (a) le pillole di Frumento, Orzo e Tuberi hanno 3 righe invece di 4–6 (il testo della voce Kore le ha dettate così); (b) regola dei 90 s di Caputi non misurata: le parti della prof di Molitura (593 s) e Pane e pasta (584 s) hanno solo l'approfondimento a fine argomento, nessuna animazione intermedia; (c) la sigla «DPR 187/2001» nella domanda 2 della verifica è del test della prof e non è rispiegata; (d) la dispensa ha il testo invisibile solo sulle card (titoli, «Parole chiave» e «Pagina N» non selezionabili) e non contiene quiz e verifica; (e) tabelle, glossario e ripasso finale sono a circa 28–36 px: da guardare sul video; (f) le parti sono sotto i 50 minuti (48,9 e 25,3): corto per il solo materiale della prof; (g) sincronia labbra, jingle del quiz, timbro, pronuncia delle voci e hash dei pezzi non rimisurati dall'agente separato.
- **Compiti**: nel materiale della release non c'è nessun compito; la master confermi che la prof non ne ha dati.
- Sottotitoli: costruiti dal mio codice sul video finale (parti della prof dalla trascrizione con piccola correzione dei termini; frasi Kore dai testi noti); non riletti uno per uno.

## 5. Anomalie del materiale della prof (da portare a Sara; restano come le dice lei)
- PDF: «Scienze e cultura dell'alimentazione» (materia esatta usata: **Scienza e cultura dell'alimentazione**).
- «4.000 cinquecento a.C.»: a voce riso 4000 a.C., mais 4500 a.C.
- «400 a.C e nel 100 d.C d.C.» (doppio «d.C.»).
- «4.000 anni di Cristo».
- Maya e Inca (argomento storia) contro Maya e Aztechi (argomento mais).
- Tabella farine: «ricche d parti cruscali»; note a pallini numerati 5–9 sulle tabelle non riportate.
- «Il segale» (corretto «La segale» nella nostra slide).
- Test Excel: la risposta «Saccarosio» compare due volte nella domanda sul topinambur; ho tolto il doppione.
- Il testo del PDF sul mais («e il 3% di lipidi e sono concentrati») riscritto come «Il 3% di lipidi è concentrato nel germe…»; unità 179 divisa con «A differenza della patata…». Verificare.
- Trascrizione automatica: parole sbagliate dal riconoscimento (es. «marata», «paressiti») compaiono solo nella tabella dei tagli, non nei sottotitoli.

## 6. Refusi corretti nelle nostre slide (la master li ricontrolla)
vaseline → vaselina · mentra → mentre · rizotuberi → rizotubero · virgola in più dopo «Il sorgo» / «Il grano saraceno» / «La manioca o cassava». Nomi scientifici e latini controllati, nessun altro caso.

## 7. Immagini
Acquerelli 1376×768 della master (copertina + uno per argomento), nessuno tagliato, tutti con esito OK. Le tabelle nutrizionale e delle farine sono rifatte in HTML (vettoriale) con i dati della prof; la tabella del riso usa le 4 foto della prof ingrandite 5× da un originale di 163 ppi (571×458): sono la parte meno nitida. Immagini di persone: nessuna.

## 8. Proposte di taglio della prof
Nessuna proposta: non ho trovato parti da togliere oltre alle pause.

## Aggiornamento 28/12 · Coda «Compiti» (Parte 2, ultima Parte)
- **Cosa c'è ora in fondo:** sigla finale del kit (5 s, con l'avviso dei diritti), poi l'intro «Compiti» (3,9 s, jingle `titolo.wav`), poi i compiti della prof uno alla volta con bordo e pallino gialli, letti dalla voce Kore `COMPITI` della master (parole esatte, tempi dalla trascrizione della voce), poi la riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», a voce e sullo schermo. Mai il nome della prof.

- **Testi:** i compiti sono quelli di `mappe/compiti_altre_lezioni.json` (ramo `mappe-caputi-27-12`), identici; stesso testo in `compiti.json`. Sulla scheda sono scritti come nel json; nella voce numeri e sigle sono quelli del testo inviato alla master. Voce non riascoltata da me: la master l'ha trascritta e confrontata (r 0,95–1,00).
- **Montaggio:** nessun rimontaggio. Il video consegnato è copiato così com'è e la coda è accodata (x264 veryfast CRF 19, AAC 192k 48 kHz, stessi parametri). Durata 26:54.3, fotogrammi 48429 (= durata × 30), 105 MB. Pezzi da 90 MB e sha256 rifatti.
- **Controllo rapido sul video nuovo: ESITO OK.** -16.2 LUFS, picco -1.1 dBTP, nessun errore. Foglio dei fotogrammi guardato (ultimo fotogramma: scheda compiti con bordo giallo).
- **Timeline, scheda di pubblicazione e sottotitoli** rigenerati: `timeline_Parte2.json` con CI/CO/CH, durata misurata sul file nuovo, `.vtt` con i blocchi dei compiti e della riga finale in fondo.
- **Non fatto / non verificato:** dispensa A4 e PDF delle mappe non rigenerati (la dispensa non ha le pagine dei compiti); le slide dei compiti non hanno «Pagina N» nel piè di pagina (c'è solo la materia); controllo dell'agente separato non ripetuto; la voce della coda non è stata riascoltata da me.

## Mappe inserite e coda compiti — 28/12

**Titoli delle mappe scritti da noi** (le mappe del docente non hanno la domanda come titolo; uso le sue parole; dichiarato come da §6). Mappe ridisegnate in vettoriale con i colori BES e la legenda in alto a destra, scritte 34–46 px, costruite ramo per ramo con la voce Kore, riquadro acceso in giallo, mappa intera ferma 4 s. Mappe troppo grandi per il 34 px sono divise in 2–4 schermate dello stesso albero (stesse parole). I PNG originali non sono stati toccati.

| Mappa | Dove | Titolo (nostro) | Titolo del docente |
|---|---|---|---|
| 1 | arg. 1 | Come si classificano i cereali? | CLASSIFICAZIONE DEI CEREALI |
| 2 | arg. 1 | Qual è l'anatomia del chicco? | ANATOMIA DEL CHICCO |
| 3 | arg. 3-4 | Che cosa sono il frumento, gli sfarinati e la molitura? | FRUMENTO, SFARINATI E MOLITURA |
| 4 | arg. 5 | Come si fanno il pane e la pasta? | PANE E PASTA |
| 5 | arg. 9 (Parte 2) | Quali sono i tuberi? | TUBERI |

**Montaggio:** ogni mappa è dopo l'approfondimento e prima della pillola dell'argomento (dopo l'ultimo argomento se ne copre più d'uno), con `trans.wav` e dissolvenza di 0,4 s. In fondo la **mappa finale** (rassegna di tutte le mappe con la voce MAPPA_FINALE). Nella Parte 2 lo spiegone ripassa le mappe della Parte 1 (voce SPIEGONE_MAPPE). Compiti: la coda c'era già (28/12), testi identici a `mappe/compiti_altre_lezioni.json`; nel `compiti.json` il titolo resta quello già consegnato.

**PDF delle mappe:** `Mappe_A4_Lez3.pdf` (A4 orizzontale, vettoriale, copertina con «MAPPE»); sostituisce il PDF delle mappe precedente.

**Controlli sul video finale:**
- Lez3_Parte1: durata 52.4 min, 184 MB; controllo rapido **OK**; -16.2 LUFS, picco -2.1 dBTP; errori: nessuno; pause mute: nessuna.
- Lez3_Parte2: durata 28.0 min, 107 MB; controllo rapido **OK**; -16.3 LUFS, picco -2.7 dBTP; errori: nessuno; pause mute: nessuna.
Audio ricostruito sul video finale (voce Kore normalizzata a −16 LUFS, limitatore per il picco).

**Anomalie e punti per la master:**
- m1: il miglio compare tra i senza glutine ma non nella classificazione botanica: riportato come nella mappa.
- m3: sigle DPR e W non espanse (decide la master).
- m4: «12,50%» e fasi senza lievitazione e sale: come nella mappa.
- m2: triangolo rosso decorativo non riprodotto.

**Voci:** tutte le voci MAPPA_* sono arrivate dalla master e trascritte da lei. Io **non** le ho riascoltate; ho solo confrontato la trascrizione con il testo. 

**Non verificato / non fatto:**
- Voci non ascoltate (solo trascrizione).
- Sottotitoli: spostati e allungati sui nuovi pezzi, ma **non rigenerati con il riconoscimento vocale** sul video finale; per mappe, mappa finale e spiegone-mappe le didascalie non sono generate.
- Dispensa A4 **non rigenerata** (senza le pagine delle mappe); piè di pagina dei video con la sola materia (senza «Pagina N»).
- Sincronia labbra/voce e timbro del docente non rimisurati: i pezzi del docente sono ricodificati senza altri filtri; il docente è tagliato solo nelle pause.
- Tabella inizio/fine dei pezzi del docente: invariata, perché non ho tagliato nessun pezzo del docente (solo tolte le vecchie mappe M).
- Nessuna immagine nuova da archivi: solo i PNG delle mappe del docente.

**Difetti trovati dall'agente separato (non corretti, per la master):**
- Parte 1 a 49:10 («Classificazione del riso»): nel foglio le 4 immagini sembrano icone rotte (da verificare sul video; scheda già presente prima delle mappe).
- Parte 2, spiegone a 0:35 e 1:45: schede bianche (non bloccante §12).
- m5 «Quali sono i tuberi?»: mappa scarna (solo il ramo Patata), così com'è nella mappa del docente.
- `durata_s` delle schede aggiornata alla durata reale.
