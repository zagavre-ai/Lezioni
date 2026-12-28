# RAPPORTO DI REVISIONE · Il ristorante (Laboratorio dei servizi enogastronomici · Settore Cucina)
Tag `alb-cucina-III-IV-lez10`. Due Parti, taglio dopo l'argomento 3 (decisione della master). Voci Kore e acquerelli: quelli della master.

## Misure (da `controllo_rapido.py`, ESITO OK su entrambe)
| | Parte 1 | Parte 2 |
|---|---|---|
| durata | 92,38 min | 59,94 min |
| formato | 1920×1080 30 fps, x264 CRF 19, AAC 192k 48 kHz | idem |
| peso | 266 MB | 197 MB |
| volume | −16,3 LUFS | −16,5 LUFS |
| picco | −2,9 dBTP | −3,1 dBTP |
| pause mute > 2,5 s | nessuna | nessuna |
| scatto jingle quiz (`quiz.wav`, +0,5 s) | scarti da −0,002 a +0,008 s (Q1–Q3) | idem (Q4–Q5) |
| timbro voce (rapporto >4 kHz / >100 Hz) | −10,3 dB | −10,9 dB |
Originale: −9,1 dB. Il limite è tra −9 e −20 dB: OK.
Il picco e il volume sono stati ottenuti con compressore leggero + limitatore sull'intero audio.

## Struttura
- Parte 1: sigla, copertina (voce Kore di benvenuto, senza riquadro del docente), argomenti 1–3 (titolo + jingle, docente nel tondo, approfondimenti animati, mappa BES, pillola, quiz da 5 domande).
- Parte 2: sigla, spiegone (ripasso della Parte 1 con le mappe), argomenti 4–5, glossario, ripasso finale, mappa finale, verifica di sbarramento (20 domande, soglia 80%), sigla finale con avviso dei diritti.
- **Compiti (28/12):** dopo la sigla finale, intro «Compiti» di 3,5 s con jingle, poi i 5 compiti della prof (testo esatto da `mappe/compiti_cucina_tecnologie.json`), uno alla volta con il bordo giallo, letti dalla voce Kore `COMPITI` (voce generata dalla master, trascritta e confrontata), riga finale «Svolgi i compiti qui sotto e premi Consegna…». `compiti.json` è nella consegna. Sullo schermo restano le cifre e «D.Lgs. n. 81/2008», nella voce i numeri in lettere.

## Da portare a Sara / master (non risolto da me)
1. **Parte 1 dura 92,4 min** (oltre i 65): il solo materiale della prof sugli argomenti 1–3 è circa 74 min. Divisione solo a fine argomento: l'argomento 2 da solo (circa 45 min) non permette un taglio migliore. Decide la master.
2. **Ordine del parlato:** la prof tratta gli argomenti 3 e 4 intrecciati (scorte e punto di riordino dentro il blocco del food cost, esempio del latte). Ho seguito l'ordine del PDF/parlato; il punto di riordino è nella mappa 3 ma il parlato cade in 4.
3. **Il materiale ha solo 20 domande nel test Excel** (non 22): usate tutte e 20.
4. **Anomalie del materiale (restano come le dice la prof):** «ghiaccio secco» nella cassetta di primo soccorso; percentuali di bilancio diverse (35/50/15 poi 28-30/35-40/12-15); esempio 2,40 × 100 / 35 = 6,85 (arrotondamenti come dice lei); refuso «ela gestione» (corretto in «e la gestione» nelle slide); «menageriale» nella trascrizione (corretto «manageriale» nei sottotitoli).
5. **Titoli delle mappe** (la prof non li ha come domanda): scritti da me, la master li ha approvati («va bene come proponi»). Colori BES assegnati da me per contenuto. Sigle aggiunte nelle mappe e spiegate: GDO, DPI, CCNL, DDT, SWOT.
6. **Sorgente video 852×480:** il tondo della prof è 62 px → 132 px (circa 2,1×), al limite della regola «al massimo circa 2 volte».

## Cose che ho aggiunto io (da approvare)
- `pad.wav` (fruscio morbido, −34 dB) sotto le schede dei quiz e le mappe per non avere pause mute > 2,5 s.
- Voci extra rispetto al minimo richiesto (già comunicate): approfondimenti degli argomenti, domande dei quiz e della verifica, risposte.
- Schede di titolo in blu scuro con il pad sotto.

## Controlli fatti
- `controllo_rapido.py` su entrambe le Parti: ESITO OK; guardato il foglio dei fotogrammi (24 fotogrammi): fondo bianco, schede di titolo/quiz/ripasso/verifica in blu scuro a tutto schermo, piè di pagina solo materia e «Pagina N», fascia gialla con nome e materia, tondo.
- Voci Kore: tutte e 96 trascritte e confrontate con il testo; ultime e prime 50 ms sotto 0,03 in tutte; troncature: nessuna. Differenze di trascrizione in 29 voci (somiglianza < 0,93): controllate quelle con numeri (QZ4_4, T4_INS_COEFF, QZ5_3, P2): la trascrizione automatica scrive «%» e «/» al posto di «per» e «diviso»; **la master deve riascoltare a orecchio** queste 4 voci.
- Quiz jingle: misurato a 0,00 s (correlazione sul pezzo, `gen/cj3`). Il tool `controllo_jingle.py` non l'ho potuto usare tal quale (il file di riferimento `/home/claude/...` non esiste in questa macchina): ho usato lo stesso controllo con `kit/suoni/quiz.wav`.
- Tagli del docente: tabella in `tabella_tagli.md` (24 tagli). **La fine frase è dedotta dalla trascrizione automatica e non riascoltata:** il revisore separato ne segnala circa 9 dubbi (P1_4, P2_4, P2_5, P3_3, P5_1, P5_2, P5_5, P5_6, P1_1/P4_3), marcati «DA RIASCOLTARE». **Possibile difetto bloccante: la master li riascolti.**
- Sottotitoli `.vtt`: **fatti dalla trascrizione automatica** della prof (non con `sub_finale.py`, che richiede un modulo che qui non c'è), solo parlato della prof, 1060 + 452 blocchi; i termini sono presi dalla trascrizione, non tutti ricontrollati sul PDF. Le voci Kore non hanno sottotitoli.
- Dispensa A4 orizzontale (una pagina per slide, immagine identica al video, strato di testo invisibile) e PDF delle mappe con copertina «MAPPE».

## Correzioni del 28/12
- **Tagli della prof rifatti:** gli 8 tagli dubbi (forse a metà frase) sono stati sostituiti. Ora ogni taglio cade nel silenzio dopo una frase intera: la frase deve finire con punto, non con puntini, avere almeno 5 parole, non finire con una parola sospesa (articolo, preposizione, congiunzione, «riferimento»…) e la frase dopo non deve continuarla. Cadono 0,25 s dopo la fine della frase e il pezzo dopo riparte 0,15 s prima della frase successiva. Tabella nel file `tabella_tagli.md` (24 tagli, tutti «sì»; l'ultimo è la fine della lezione). Il controllo è **sulla trascrizione automatica**, non riascoltato.
- Le slide di ogni pezzo sono assegnate **per tempo** (non più per posizione), così non restano schermate vuote (prima: 4 minuti senza card).
- Schede dei quiz e della verifica in blu scuro a tutto schermo.

## Difetti noti, NON corretti
- Parte 1, «In breve»: l'ultima card/riga può essere tagliata in basso (visto a 5:50 della versione precedente).
- Parte 2, «In breve – Le cinque fasi»: l'ultima riga può essere tagliata in basso.
- Refuso «ocoo double boiler» (la «o» dell'elenco del PDF finisce nella parola).
- Card che iniziano con la minuscola: i punti elenco del PDF sono spezzati in card.
- Opzioni dei quiz con tempi proporzionali, non sulla voce.
- Il pezzo finale dell'argomento 1 può restare su una stessa slide oltre 90 s (barra di avanzamento sotto la card).

## NON verificato
- **Sincronia labbra/voce** (0,04 s): non misurata a strumento; il tondo e la voce vengono dagli stessi tagli e sono montati insieme.
- Controllo di un **agente separato**: fatto sulla versione del 27/12 (difetti sopra); sulla versione del 28/12 solo controllo rapido e foglio dei fotogrammi guardati da me.
- `controllo_finale.py` non lanciato (dipende da percorsi del kit non presenti qui).
- Tempi di apparizione delle card: ancorati alle frasi del PDF con allineamento al parlato; per circa un terzo delle frasi i tempi sono interpolati (±1 s non garantito).
- Tempi delle opzioni di risposta dei quiz: proporzionali alle parole, non ai tempi reali della voce.
- La mappa finale della lezione ha scritte più piccole di 34 px (riassume 5 mappe).
- Schermata uguale: le card lunghe hanno una barra di avanzamento; la card più lunga è circa 94 s (Caputi: 90 s) nell'argomento 1.
- Immagini degli approfondimenti: 12 acquerelli 1376×768 della master (non sgranati a 1080p ma non molto grandi).
