# Esiti controllo finale C · Caputi alberghiero (solo Cucina 1–10) · 28/12

**Verificato (per ogni lezione):** durata video = CFG.dur della pagina; soste quiz/verifica su fotogrammi a stop.t e +2 s; fogli di miniature (1 fotogramma ogni ~40 s); compiti in CT; audio (LUFS, picco, pause mute); sovrapposizioni e schede a vista.

**NON verificato in nessuna lezione:** voci Kore trascritte e confrontate (manca un programma di trascrizione) e pronuncia dei nomi stranieri; labbra/voce ≤0,04 s e timbro; giunzioni del docente solo confrontate con la tabella dei tagli e il .vtt, non ascoltate; dispensa A4 e PDF mappe; scritte delle mappe misurate solo a vista; quiz da 5 domande e scatto a +0,5 s non misurato. Sottotitoli non contati.
**Nota:** `controllo_rapido.py` richiede `tesseract`, non presente nel contenitore all'inizio: installato più tardi; dove scritto «non eseguito» le misure audio sono state fatte con ffmpeg direttamente.
**Non ancora controllata (riconsegna in corso, dopo le 20):** Cucina 10. Alimentazione: la controlla la chat C2 (esiti/C2.md). Cucina 4: la pagina è stata riallineata dalla master (−10,3 s), da ricontrollare alla fine.

### Laboratorio dei servizi enogastronomici · Settore Cucina · Lez. 1 · Le carni · Parti: 2 · ESITO: BLOCCANTE
- Video controllati: Cucina_Lez1_Parte1_1080p.mp4 (2699,78 s = 44:59,8; vimeo 1258307824; delta vs CFG.dur 0,00 s); Cucina_Lez1_Parte2_1080p.mp4 (2905,77 s = 48:25,8; vimeo 1258307884; delta 0,00 s). Soste: P1 Q1–Q4 su «Mettiti alla prova», P2 Q5–Q8 su «Mettiti alla prova» e VF sulla scheda «Verifica di sbarramento» (2824,2 s, dentro la scheda 2822,4–2833,8): tutte corrette, 8 quiz = 8 argomenti. Compiti: CT.ap con 5 compiti nella Parte 2 (ultima); CT vuoto nella P1.
- Controllo rapido: P1 ESITO OK (−15,8 LUFS, picco −2,4 dBTP, nessuna pausa mute >2,5 s, nessuna schermata uguale >3 min, nessuna fascia); P2 ESITO OK (−16,0 LUFS, picco −1,6 dBTP, stesso esito). ATTENZIONE: tesseract non c'è su questa macchina, ho lanciato lo script con un OCR finto: le due prove con OCR (nome docente nel piè di pagina, titolo in copertina «0/1 parole») NON sono valide; le ho rifatte a occhio sui fogli (vedi sotto).
- BLOCCANTI:
  - Parte 2, 46:00–47:02 (ripasso finale «Argomento per argomento», da 2756 a 2822 s) — la lista ha 8 voci ma ne entrano 7: «8. Le cotture delle carni» resta fuori dal bordo basso dello schermo, anche quando viene evidenziata (visibile solo il filo giallo a 2819–2822 s). Testo non leggibile e argomento 8 mai mostrato nel ripasso.
  - Parte 1, 04:28 (268,8 s, fine del pezzo D01) — il pezzo della docente finisce su «…tempistiche più lunghe. Infine.» (cue .vtt 267,6–268,2): «Infine» è un connettivo, la frase non è compiuta. Il rapporto lo dà «frase finita: sì». Da riascoltare per confermare il taglio a metà frase.
- MIGLIORIE:
  - Parte 2, circa 22:35 (≥90 s fermi, misurato) e circa 26:05 (≥75 s; il rapporto dice 106 s, e 75 s al minuto 29) — schermo fermo oltre 90 s (regola Ritmo Caputi): una sola card per la descrizione di foto del PDF. È il difetto residuo n. 2 del rapporto, non corretto.
  - Sigla, 00:12 (Parte 1 e 2) — la sigla dice «LABORATORI DEI SERVIZI ENOGASTRONOMICI · SETTORE CUCINA» (plurale), le slide e i piè di pagina «LABORATORIO…» (singolare, come il PDF). Nome materia incoerente.
  - Approfondimenti, es. Parte 2, 05:36–06:24, 07:31–08:23, 11:22–12:13 — sempre il vasetto di marinatura, anche mentre si elencano piccione, tordo, anatre e oche (selvaggina da piuma): immagine non corrispondente; poi la stessa immagine per 3 approfondimenti di «lavorazione» (28:06, 28:20, 30:40 circa). Immagini piccolissime (miniatura ~220 px) in tutti gli approfondimenti e nello spiegone (già nel rapporto, punto 4).
  - Parte 2, circa 36:40 — card «cottura brasata … volatili; Le cotture fritte prevedono…»: due frasi nella stessa card (maiuscola dopo il «;»).
  - Parte 2, coda compiti (47:18–48:25) — le schede dei compiti non hanno «Pagina N» nel piè di pagina (lo dice anche il rapporto); dispensa e PDF mappe non rigenerati con i compiti.
  - Parte 2, 00:15 e 01:26 circa — breve schermata con solo il tondo e nessuna card prima che si accenda la prima (transitorio, pochi secondi).
- NON VERIFICATO:
  - Voci Kore: voci non verificate con trascrizione, né pronuncia; nel .vtt (P1+P2) il nome «Caputi/Piera/professoressa/Prof.ssa» non compare nei cue Kore (grep a zero risultati).
  - Voce V_VERIFICA: il rapporto dice «quindici domande» (il test ne ha 14) e che va rigenerata; non posso sapere se è stata rigenerata. Se è ancora quella, la verifica è sbagliata: BLOCCANTE.
  - Compiti: il rapporto si contraddice (§1: «la docente non ha dato compiti, compiti.json non c'è»; aggiornamento 28/12: 5 compiti «della prof» da mappe/compiti_cucina_tecnologie.json). Le 5 domande sono lunghe e di forma da testo generato: se non sono parole esatte della docente (§3.4) sono sbagliate. Non verificabile da qui. Voce COMPITI non ascoltata. Testo sullo schermo ~36 px, un compito per volta con bordo giallo: OK.
  - Giunzioni docente: confrontate con il .vtt 36 giunzioni (P1 15, P2 21): tutte su frase intera tranne P1 04:28 sopra; P2 24:40–24:43 «attrezzature più | comuni» ha un buco di 2,9 s nel .vtt ma nessun silenzio >0,3 s nell'audio (a 24:36–24:44): corretto. Non ho potuto ascoltare né guardare le labbra: sincronia 0,04 s, timbro (−9/−20 dB) non rimisurati (valori solo del rapporto).
  - Risposte nel video: ai fotogrammi di sosta (t e t+2 per Q1–Q8 e VF) e ai campioni attorno non ci sono spunte né «Risposta A». Non ho campionato ogni 5–10 s per 30 s dopo ogni scheda.
  - Titolo esatto: «Le carni» (copertina, scheda_pubblicazione, .vtt) coerente; l'elenco ufficiale dei titoli di Sara non l'ho. Piè di pagina: a occhio, sui fogli, sempre «LABORATORIO… · SETTORE CUCINA · Pagina N», mai nome docente (la coda compiti senza «Pagina N»).
  - Mappe (solo argomento 3, 4 mappe, 31:00–33:40 circa): legenda BES in alto a destra, testo ≈36 px, riquadri costruiti uno alla volta con bordo giallo: OK a occhio. Non ho confrontato con il PDF della docente (non scaricato); nella mappa del carré il riquadro «Ulteriori tagli ottenuti disossando la lombata» non ha freccia dal riquadro centrale (vista a 1900 s, forse non ancora costruita).
  - I minuti dei fogli a 40 s possono scostarsi di 5–20 s dai minuti reali (per i difetti ho usato timeline_ParteN.json e frame mirati). Dispensa e PDF mappe non scaricati; sottotitoli non contati.

### Laboratorio dei servizi enogastronomici · Settore Cucina · Lez. 2 · Prodotti ittici · Parti: 2 · ESITO: BLOCCANTE
- Video controllati: Cucina_Lez2_Parte1_1080p.mp4 (ultimo, 37,58 min = 2254,7 s, Vimeo 1258307933, delta vs CFG.dur 0,00 s); Cucina_Lez2_Parte2_1080p.mp4 (46,60 min = 2796,1 s, Vimeo 1258307964, delta 0,00 s). Pagine: 4 quiz in P1 (Q1–Q4), 5 quiz + VF in P2 (Q5–Q9, VF); tutti da 5 domande, verifica da 10. Argomenti/soste corrispondono (4+5).
- Controllo rapido: P1 ESITO OK (LUFS −16,6; picco −2,7 dBTP; nessuna pausa muta >2,5 s; niente nome docente nel piè; nessuna fascia; nessuna schermata ferma >3 min); P2 ESITO OK (LUFS −16,6; picco −1,2 dBTP; stesse misure a zero). (Eseguito con tesseract installato da me, assente nell'ambiente.)
- BLOCCANTI (immagine non corrispondente a ciò che dice la voce, §12 «immagine di altro argomento»; da confermare dalla master, il difetto è parziale nel tempo):
  - Parte 1, 20:40–21:17 (approfondimento 2, AP2 1240–1278 s) — la voce Kore parla di acciuga, colatura di alici e tonno (pesci azzurri) mentre l'immagine è tutta di pesci bianchi (branzino, orata, rombo, sogliola); l'immagine azzurri compare solo nell'AP1.
  - Parte 1, 36:20–36:55 (approfondimento 4, AP4 2181–2197 s) — «Come si procura il pesce… vendita diretta, grande distribuzione, mercati ittici» sopra l'immagine di gabbie di acquacoltura; l'immagine corrisponde solo alla seconda metà.
  - Parte 2, 16:18–16:40 (approfondimento 6, AP6 ~978–988 s) — «Cos'è l'Anisakis? Un parassita…» con l'immagine di cassetta di sardine e sacchetto sottovuoto (conservazione), non del parassita.
- MIGLIORIE:
  - Parte 1, 0:15–0:16 (sigla) — la sigla mostra «LABORATORI DEI SERVIZI ENOGASTRONOMICI SETTORE CUCINA» (plurale) e «[ALBERGHIERO · GASTRONOMIA]» con parentesi quadre in carattere a spaziatura fissa; tutto il resto della lezione dice «Laboratorio». Materia da uniformare (già «da confermare» nel rapporto).
  - Parte 1, 36:15–36:19 (ultima slide dell'arg. 4, ~2178 s) — la card «- molluschi (cozze o mitili, ostriche e vongole).» comincia con trattino e minuscola: card non intera (§4); compare da sola.
  - Parte 1, 1:40–2:20 e altre slide del docente — card sola per lunghi tratti (slide «Pagina 2»: una sola card visibile dal minuto 1:40 per oltre 40 s; verifica oltre 60 s non misurata da me; il rapporto precedente ne dichiarava 4 oltre 60 s, non rimisurate dopo il montaggio delle mappe).
  - Parte 1 e 2 — tondo della docente di bassa risoluzione (sorgente 59 px, nel rapporto): viso al centro e non tagliato, ma sfocato.
  - Parte 2, 43:00–43:30 (mappa 4 «Quali sono le tecniche di cottura…?», ~2580–2625 s) — scritte dei rami stimate a ~32–33 px (maps 1–3 ≈34 px); al limite della soglia 34 px, quarto inferiore della mappa vuoto. Mappa 1, 2, 3: legenda in alto a destra, scritte ≈34 px, costruite ramo per ramo (visto a campione).
  - Parte 1, timeline_Parte1.json — «D0» dura 17,0 s (35,45→52,47) ma l'introduzione della docente va fino a ~87,4 s: vuoto 52,5–87,4 s nel json (video corretto).
  - Parte 2, 46:30–46:36 — l'ultima voce dei compiti finisce a 2795,9 s e il video a 2796,1 s (coda 0,2 s): possibile chiusura brusca (non misurata la dissolvenza).
  - Spiegone Parte 2 (14,5–62 s, 47,6 s) breve per 37 min di Parte 1; sono stati campionati solo 2 fotogrammi/immagini (pesci d'acqua dolce, acquacoltura).
  - Rapporto della consegna: il testo «Mappe: assenti / compiti assenti» della prima parte è superato; le sezioni sono duplicate nel file. Il rapporto non riporta una mappa finale né mappe per gli argomenti 2, 3 (P1) e 6, 7 (non fatte dalla docente: coerente con §6).
- NON VERIFICATO:
  - Voci non verificate con trascrizione (nessun whisper): letti solo i .vtt; nei .vtt nessun «Caputi/Piera/prof./lezione n.» nelle voci Kore (grep a zero).
  - Sincronia labbra/voce (0,04 s), timbro della voce (−9/−20 dB), bordi delle voci (<0,03) e dissolvenze: non misurati.
  - Giunzioni docente: confrontate 11 giunzioni (P1 425,4/1239,7/1687,9/2180,2 s; P2 566,3/978,0/1593,2/2073,7/2538,8 s) con il .vtt: tutte cadono dopo frase finita («…schiacciato sul dorso.», «…dagli allevamenti.», «…Orbetello.», «…molluschi.», «…riferimento.», «…surgelato e basta.», «…molta attenzione per la loro pulizia.», «…diversi prodotti ittici.», «…nostri lavori.»); non ascoltate.
  - Fotogrammi a campione 1 ogni 40 s su entrambe le Parti + foglio soste: nessuna scheda bianca, nessuna sovrapposizione del titolo con il tondo/fascia, piè di pagina solo materia e «Pagina N» (a campione, non ogni secondo). Soste: tutti i quiz cadono sulla scheda blu «Mettiti alla prova» (t e t+2 s); VF (2715,7 s) sulla scheda «Metti alla prova tutta la lezione»; nessuna risposta/spunta visibile nei fotogrammi attorno alle soste.
  - Compiti: CT.ap vuoto in P1, 5 compiti in P2 (uguali a compiti.json); video P2: sigla finale con «Grazie per l'attenzione» + diritti (5 s, voce/jingle non verificati), intro «Compiti», 5 compiti con bordo giallo letti nei tempi del .vtt, riga finale.
  - Nessun nome della docente nelle schede animate viste (solo fascia gialla). Numeri di lezione: nessuno visto. Immagini degli approfondimenti non controllate una per una (solo AP1–AP9 a campione).
  - Dispensa, PDF delle mappe e sottotitoli: non controllati.

### Laboratori dei servizi enogastronomici · Cucina · Lez. 3 · Pasticceria · Parti: 2 · ESITO: BLOCCANTE
- Video controllati: Cucina_Lez3_Parte1_1080p.mp4 (3226,93 s = 53:47, vimeo 1258308008, delta vs CFG.dur 0,00 s, 96808 fotogrammi, sha256 uguale a quello della consegna); Cucina_Lez3_Parte2_1080p.mp4 (2778,17 s = 46:18, vimeo 1258308044, delta 0,00 s). Soste: P1 Q1–Q5 e P2 Q6–Q10 cadono tutte sulla scheda blu «Quiz» (5 quiz per 5 argomenti per Parte, 5 domande ciascuno); la sosta VF (2688,64) cade sulla scheda «Verifica finale» (12 domande, soglia 80%), non a fine video. CT.ap con 5 compiti nella Parte 2 (ultima); la Parte 1 non ne ha, giusto. Nessuna risposta (spunte, «Risposta A») nei fotogrammi dopo quiz e verifica.
- Controllo rapido: P1 ESITO OK (−16,9 LUFS, picco −1,4 dBTP, nessuna pausa mute oltre 2,5 s, 152 MB); P2 ESITO OK (−16,7 LUFS, picco −3,3 dBTP, nessuna pausa mute, 128 MB). Lanciato da me: manca tesseract in questo ambiente, ho usato un finto tesseract, quindi i due controlli OCR (nome docente nel piè di pagina, titolo in copertina) dello script non valgono: li ho fatti a vista sui fogli (piè di pagina = solo «materia · Pagina N», titolo «Pasticceria» visibile).
- BLOCCANTI:
  - Parte 2, 33:55–34:00 (2035–2039,8 s) — docente tagliata a metà frase: il pezzo D9b finisce su «Per chi soffre di celiachia possiamo utilizzare delle farine ovviamente…» (frase non finita, il .vtt chiude con «…»; subito dopo entra la voce Kore «Mettiamo a confronto i tipi di lievitazione»). La tabella_tagli.md dichiara invece la fine a 33:54 («…assorbire al meglio l'acqua.»): non corrisponde al video finale.
  - Parte 1, 0:15–0:48 circa — copertina con titolo e argomenti tagliati: il titolo si legge «Pa», la lista «La pas…», «Impas…», «Paste», «Merin…» (la figura dell'acquerello copre/ritaglia il testo) per circa 30 s con la voce di benvenuto; il titolo intero compare solo dopo, quando entra il tondo (0:48). Titolo esatto non leggibile in copertina.
  - Parte 2, 46:11–46:18 (2771–2778 s) — l'audio finisce a 2772,3 s e l'ultima voce a ≈2771,1 s: la scheda finale «Svolgi i compiti qui sotto e premi Consegna…» resta muta circa 7 s (oltre i 5 s del §12). Non rilevato dal controllo rapido perché lo stream audio è più corto del video (5,9 s). Nella Parte 1 la differenza è 2,5 s (3224,4 → 3226,9): ok.
- MIGLIORIE:
  - Parte 1, 25:25 (1525,0–1525,6 s) — argomento 3 «Paste sfogliate e pasta choux»: l'approfondimento animato dura 0,6 s (A3 nella timeline), cioè non c'è; manca l'approfondimento richiesto (§3.3). Gli altri argomenti ne hanno almeno uno da 38–55 s.
  - Parte 1, 0:00–0:15 — la sigla porta la scritta «[ALBERGHIERO · GASTRONOMIA]» tra parentesi quadre in carattere a spaziatura fissa (§11: niente parentesi quadre/macchina da scrivere); è la sigla del kit, da confermare.
  - Parte 1, 4:30 (64 s), 6:42 (76 s), 15:45 (75 s) circa — una card sola accesa oltre 60 s (misura a 1 fotogramma/s sulla parte sinistra; nessuna schermata uguale oltre 90 s).
  - Parte 1 e 2, card lunghe (5–6 righe) a circa 29–30 px (interlinea 49 px contro 58 px delle card normali a 40 px): testo rimpicciolito, es. P1 12:25 («Per quanto riguarda le torte classiche italiane…»), P1 40:20 («La densità di uno sciroppo…»), P1 33:30, P2 «Il cacao deriva dal frutto…» (≈9:40). Se la misura reale è sotto 30 px diventa bloccante (testo sotto 30 px): da misurare con strumento.
  - Parte 1, 33:00 (1980 s) — al ritorno dalla professoressa il tondo è vuoto (cerchio bianco senza viso) per circa 1 s. Non ho finito la scansione sistematica degli altri ritorni (P1 e P2).
  - Parte 2, 44:00–45:00 circa — il «Ripasso finale» elenca «2. gli impasti…», «5. le meringhe…», «10. il commercio…» con numero e iniziale minuscola (cosmetico).
  - RAPPORTO_REVISIONE.md incoerente col video: dice «Spiegone… non inserito», ma lo spiegone c'è (Parte 2, 0:15–1:18, cinque argomenti della Parte 1 con le immagini, voce Kore). Da aggiornare il rapporto; nessun difetto nel video.
- NON VERIFICATO:
  - Voci non verificate con trascrizione (nessun whisper): numeri, nomi stranieri e pronuncia (brisée, sablé, Baumé, TpT «tant pour tant» aggiunto dalla chat, «forza doppia vu»), bordi delle voci (<0,03) e dissolvenze.
  - Giunzioni del docente: confrontate solo le 21 giunzioni (11 in P1, 10 in P2) tra timeline e .vtt: tutte chiudono la frase tranne quella segnalata; non posso ascoltare né vedere il taglio sull'audio.
  - Sincronia labbra/voce (0,04 s), timbro del docente (−9/−20 dB) e docente mai fermo: non misurati. Centratura del tondo controllata a campione sui fogli (viso centrato, ok), non su tutto.
  - Colori BES e scritte ≥34 px delle 4 mappe: guardate a 1920×1080 su 2 mappe (P1 map1, P2 map3: legenda presente, scritte ≈34 px, costruzione ramo per ramo vista solo su pochi fotogrammi); le mappe 2 e 4 viste solo nei fogli. «Mappa intera ferma 4 s» non misurata.
  - Non aperti: dispensa A4 e PDF delle mappe; sottotitoli esclusi come da istruzioni; scansione sistematica del tondo vuoto non completata (macchina molto carica).
  - Nome docente nelle voci Kore: nel .vtt non compaiono «Caputi», «Piera» né «lezione N»; sullo schermo il nome sta solo nella fascia gialla.

### Laboratorio dei servizi enogastronomici – Settore cucina · Lez. 4 · Gastronomia internazionale 1 · Parti: 1 · ESITO: BLOCCANTE
- Video controllati: Cucina_Lez4_Parte1_1080p.mp4 (ricomposto dai pezzi), 3612,1 s (60,2 min), 1920×1080 30 fps, 108363 fotogrammi (= durata×30 ✓), AAC 48 kHz, 221 MB (<400 ✓); Vimeo 1258308100; delta durata vs CFG.dur = 0,0 s.
- Controllo rapido: P1 NON ESEGUITO da me: `controllo_rapido.py` si ferma con «FileNotFoundError: tesseract» (OCR non installato, non installabile qui). Misurati io a parte: −16,3 LUFS, picco −1,1 dBTP (OK); nessuna pausa muta ≥2,5 s (silencedetect −45 dB, max 2,35 s, solo attorno ai titoli); schede dark/bianche viste sui fogli. Il json del controllo rapido consegnato dalla chat dice ESITO OK (non rifatto).
- BLOCCANTI:
  - Parte 1, soste Q4–Q8 e VF sbagliate (la pagina usa tempi di prima dell'inserimento delle mappe/ritocchi: il video reale è ~10,3 s più corto dal Q4 in poi, durata totale uguale). Verificato su fotogrammi: Q4 sosta 1622,47 cade sulla slide della prof «Le tre aree del Mediterraneo» (scheda Quiz reale ≈1610,4–1615,2, titolo Argomento 5 fino a 1620,5); Q5 sosta 2076,34 cade sulla slide «Cina: la tradizione di yin e yang» (titolo finisce a 2074,5); Q6 sosta 2618,38 sulla slide «Le origini della cucina nordamericana» (finisce 2616,5); Q7 sosta 2927,55 sulla slide «America Latina: i territori» (finisce 2925,5). Q8 sosta 3292,8 cade sul glossario (scheda Quiz reale ≈3280,5–3285,3). Q1–Q3 sono giuste (493,9 / 733,2 / 1154,4 su scheda «Quiz»). Gli alunni vedono il quiz comparire sopra la prof o il glossario.
  - Parte 1, 3520,73 — sosta VF: la scheda «Verifica finale» reale è ≈3508,4–3521,5; la sosta cade negli ultimi 0,8 s della scheda (a 3522,7 c'è già «Buono studio!»). Stesso scarto di −10,4 s: va riportata a ≈3510,3.
  - Stesso problema nei json: `timeline_Parte1.json` e `scheda_pubblicazione_Parte1.json` (quiz_s 1620,67; 2074,54; 2616,58; 2925,75; 3291,0; VER 3518,9; COMPITI 3535,2) non corrispondono al video finale (rigenerarli sul finale, §10).
- MIGLIORIE:
  - Parte 1, 3237–3539 (~5 min di schede blu consecutive: ripasso Am. Latina, Q8, glossario, ripasso finale, verifica, fine): schede lunghe di solo testo; glossario ~107 s e ripasso finale ~116 s con voce, accettabile ma testo ~30 px (limite).
  - Parte 1, 3360 — glossario: il testo delle voci è ~30 px, colonna destra mezza vuota; il ripasso finale a 3440–3480 ha testo più piccolo (~27–30 px stimati a vista) → da controllare con righello.
  - Parte 1, mappe 1050–1110, 1530–1575, 1960–2020, 2460–2550, 3170–3237: scritte stimate ~30–34 px (mappa Americhe ~32 px): al limite dei 34 px; non misurate con strumento.
  - Parte 1, 3170–3237 (mappa Americhe) e rapporto: «BBQ ribs» sullo schermo senza spiegazione della sigla (già dichiarato dalla chat).
  - Parte 1, tabella tagli: P0 finisce con «…Quindi.» (1:30,0) e P4 con «…proprio la brace» senza punto: da verificare che la frase sia finita (il rapporto la dà «sì»).
  - Parte 1, 0:00–0:15: nessuna anomalia; titoli e card come da modello, ma la compilazione dei compiti mostra «centro studi TELESIO» in testo (già dichiarato).
- NON VERIFICATO: controllo_rapido.py (manca tesseract); voci Kore non verificate con trascrizione (nessun whisper) e pronuncia dei nomi stranieri; nel .vtt il nome del docente non compare (0 occorrenze di «Caputi/Piera»), ma sulle card/fascia compare «Prof.ssa Piera Caputi» solo nella fascia gialla (corretto); giunzioni del docente (≥5) non verificabili ascoltando, solo confronto con tabella_tagli.md (tutte «frase finita sì»); sincronia labbra/timbro non misurati; schermate uguali >90 s e card sola >60 s non misurate sistematicamente (campione 1 fotogramma/40 s, nessun caso visto); mappe: ordine ramo per ramo e riquadro giallo visti solo in 2–3 fotogrammi per mappa; dispensa A4 e PDF mappe non aperti; sovrapposizioni viste a campione su 9 fogli da 12 fotogrammi (nessuna sovrapposizione, nessun titolo sotto il tondo, nessuna scheda bianca, fondo bianco, nessun numero di lezione oltre al «1» del titolo esatto). Quiz da 5 domande/scatto a +0,5 s non misurato; sul foglio delle soste Q1–Q3 la scheda mostra già «cinque domande» a +2 s. Compiti (5, ap) presenti in CT e nel video (3536–3612, uno alla volta con bordo giallo), intro «Compiti» e sigla finale con avviso diritti visibili (3531–3536); verifica con 10 domande dichiarata dalla chat, non aperta.

### Laboratorio dei servizi enogastronomici · Settore Cucina · Lez. 5 · Made in Italy · Parti: 1 · ESITO: MIGLIORIE
- Video controllati: Laboratorio_enogastronomico_cucina_Lez5_Parte1_1080p.mp4 (ricomposto dai 2 pezzi), 47:57 (2877,03 s), Vimeo 1258308165, delta durata vs CFG.dur = 0,00 s. VTT allineato al video nuovo (ultima cue 47:56).
- Controllo rapido: P1 ESITO OK (1920x1080 30 fps, 178 MB, −16,3 LUFS, picco −1,4 dBTP, pause mute oltre 2,5 s: nessuna, nome docente nel piè: no, fasce: no, schermate uguali oltre 3 min: nessuna, titolo copertina 2/2). Rilanciato da me, stesso esito del json consegnato.
- BLOCCANTI: nessuno. Soste pagina tutte sulle schede giuste: Q1 643,4 / Q2 1099,5 / Q3 1481,0 / Q4 1750,6 / Q5 2122,9 / Q6 2551,7 sulla scheda blu «Mettiti alla prova» (1,8 s dopo l'inizio) e VF 2769,2 sulla scheda «Verifica finale» (10 domande), prima di sigla e compiti, non a fine video. 6 argomenti = 6 quiz + VF. Compiti (CT.ap) 5, tutti nel video con intro «Compiti», un compito alla volta col bordo giallo e riga finale «Svolgi i compiti…». Nei fotogrammi attorno e dopo quiz e verifica (campionati) nessuna spunta o «Risposta A».
- MIGLIORIE:
  - Parte 1, 33:10–34:40 e 1:20 circa dopo: la mappa 4 «prodotti e piatti del Centro Italia» (Toscana, Umbria, Lazio, Abruzzo-Molise) compare a 33:10 dentro l'argomento 5 (dopo l'approfondimento 5), non dopo l'argomento 4: l'argomento 4 (Centro Italia) non ha la sua mappa prima del Q4 (28:58). Anche la mappa 5 (Sud e isole, 39:53) contiene Campania e Puglia, che sono dell'argomento 5. Mappe a cavallo di due argomenti: ordine e «già visto» da valutare.
  - Parte 1, 0:29–1:20 (introduzione D0): timbro del docente −22,7 dB nel rapporto (fuori dalla fascia −9/−20, sopra il limite −25); da riascoltare.
  - Parte 1, mappe 1–5: titoli (domande) scritti dalla chat perché il docente non li aveva (dichiarato nel rapporto); Trentino-Alto Adige nella mappa «Nord Italia occidentale» (geograficamente Nord-Est; dichiarato, non toccato).
  - Parte 1, 46:34 in poi (compiti): nelle schede compare la scritta «centro studi TELESIO» in testo, non il logo (dichiarato).
  - Parte 1, ripasso finale: titolo scheda argomento 6 «Basilicata, Calabria e isole» invece del titolo esatto «Basilicata, Calabria, Sicilia e Sardegna» (46:00 circa).
- NON VERIFICATO: voci non verificate con trascrizione (nessun whisper); numeri e date delle voci Kore, pronuncia dei nomi stranieri (Spätzle, Goulash, Jambon de Bosses, Cjarsons, 'Nduja, Culurgiones); mappe riquadro per riquadro con la voce e legenda/34 px (visti solo dai fotogrammi: legenda presente, scritte leggibili, costruzione progressiva ok sui campioni; confronto con le mappe originali del docente non fatto); tagli a metà frase nelle giunzioni D0–D6 (controllati solo i minuti nel rapporto/vtt, non ascoltati); sincronia labbra-voce e fermo immagine del docente; −16 LUFS e timbro solo come da controllo rapido/rapporto; nessun nome del docente nel .vtt (grep «caputi/piera»: nessuno; «professoressa» compare solo in «Ora torniamo dalla professoressa»); schermate uguali oltre 90 s (Caputi): campionato 1 fotogramma ogni 40 s e vari fitti, nessuna schermata ferma, ma non misurato a tappeto; dispensa e PDF delle mappe non aperti; ripasso finale dell'argomento 1 e schede 1/4 del glossario non visti completi.

### Laboratorio dei servizi enogastronomici · Settore Cucina · Lez. 06 · Qualità · Parti: 2 · ESITO: MIGLIORIE
- Video controllati: Laboratorio_cucina_Qualita_Parte1_1080p.mp4 (3149,62 s = 52,49 min, vimeo 1258308200, delta vs CFG.dur 0,00 s, sha256 uguale a SHA256_video_interi); Laboratorio_cucina_Qualita_Parte2_1080p.mp4 (2101,04 s = 35,02 min, vimeo 1258308249, delta 0,00 s, sha256 uguale; è la versione con la coda «Compiti» del 28/12).
- Controllo rapido: P1 ESITO OK (1920×1080 30 fps, 205 MB, −16,3 LUFS, picco −2,5 dBTP, nessuna pausa muta oltre 2,5 s, nessuna schermata uguale oltre 3 min, nessun nome nel piè di pagina, nessuna scheda con fasce); P2 ESITO OK (153 MB, −16,5 LUFS, picco −2,5 dBTP, stesse misure pulite). Il controllo ha letto il titolo in copertina «0/1 parole» (OCR non legge «Qualità»): guardato a occhio, il titolo «Qualità» c'è. Fogli e json riletti. Schermata ferma più lunga misurata io: 84 s (P1 10:00), nessuna oltre 90 s.
- Tempi pagina: soste P1 Q1 1012,73 / Q2 1667,17 / Q3 2472,60 / Q4 3138,78; P2 Q5 965,60 / Q6 1826,92 / VF 2001,62. Tutte cadono sulla scheda blu del quiz (scheda dall'inizio −1,8 s) e la VF sulla scheda «Verifica finale» (13 domande), non sul docente. 4 + 3 soste = 6 argomenti + verifica. Quiz da 5 domande ciascuno (Q1–Q6), VF da 13 domande. Compiti (CT.ap) in P2: 5, uguali a compiti.json; P1 senza compiti (giusto). Nessuna spunta o «Risposta» nei fotogrammi dopo quiz e verifica (campionati a −1, 0,5, 2, 8, 16, 28 s).
- BLOCCANTI: nessuno
- MIGLIORIE:
  - Parte 1, 0:40–0:54 — copertina: la voce 5 «Marchi di qualità, sostenibilità e certificazioni» va su 2 righe e la seconda si sovrappone alla voce 6 «HACCP e sicurezza alimentare» (scritte accavallate); in alto l'etichetta «LABORATORIO DEI SERVIZI ENOGASTRONOMICI · SE…» è tagliata dall'immagine.
  - Parte 1, 0:14 e Parte 2, 0:08 — sigla (kit): «LABORATORI DEI SERVIZI ENOGASTRONOMICI» al plurale, la materia esatta è «Laboratorio dei servizi enogastronomici»; sotto, tra parentesi quadre «[ALBERGHIERO · GASTRONOMIA]» (parentesi quadre vietate dal §11).
  - Parte 1, 40:40 (pillola Arg. 3) — sullo schermo numeri e sigle in lettere: «dal duemilaventidue», «regolamento U E millecentosessantanove del duemilaundici» (sullo schermo vanno cifre: 2022, UE n. 1169/2011).
  - Parte 2, 0:00–1:25 (spiegone) — numeri scritti in lettere sullo schermo («regolamento CE centosettantotto del duemiladue»); testi delle schede che iniziano in minuscolo («l'alimento…», «la qualità…», «le agromafie e l'etichetta…», «allergie, intolleranze…»).
  - Parte 2, 13:51 (Lo sapevi), 15:20 (pillola Arg. 5), 29:54 (pillola Arg. 6), 31:20 (glossario: «millenovecentonovantasette»), 32:30–32:50 (ripasso finale) — sigle a lettere staccate sullo schermo («La I G P», «D O P, I G P e S T G», «norme I S O», «H A C C P», «O S A»); già dichiarato dalla chat solo per H A C C P a 30:06. Il glossario scrive «millenovecentonovantasette» invece di 1997.
  - Parte 1, 51:20 (Lo sapevi, Arg. 4) — «meno di venti milligrammi per chilogrammo» in lettere sullo schermo (la prof dice 20 mg/kg; sullo schermo cifre).
  - Parte 1, 14:50–16:12 (mappa Arg. 1) — nel riquadro CLASSIFICAZIONI la parola «Accessori» tocca/esce dal bordo destro e «Per funzione» va a capo (colonne strette). Tutta la mappa resta ferma solo ~2–3 s prima del ripasso (richiesti 4 s).
  - Parte 1, 1:20–12:40 e Parte 2, 5:40–11:40 (campioni) — nel tondo il viso sta nella metà bassa e in alto si vede la lampada; in altri minuti (P1 18:20–25:00, 38:20–51:40) è centrato. Non tagliato, ma non sempre centrato sul viso.
  - Parte 1, 4:00 e 32:40; Parte 2, 4:40 e 10:40 — card con frase non intera («Delle materie prime.», «Queste realtà», «In Italia si è diffuso il progetto», «Gli Stati membri tramite i ministeri della salute;») lasciate sole sulla slide: provengono dal testo del docente spezzato; la regola vuole frasi intere (e card con tempi interpolati: 27 su 199, scarto fino a 4 s, dichiarato dalla chat).
  - Parte 2, 2011–2017 s (33:31–33:37) — sigla finale: l'avviso dei diritti compare solo nei primi ~3 s (poi resta «GRAZIE PER L'ATTENZIONE» con logo, non muta, jingle non verificabile); dimensione dell'avviso (richiesti 24 px) non misurata.
  - Parte 2, durata 35,0 min (<50): la chat lo dichiara (la lezione non si allunga); Parte 1 52,5 min.
  - Piè di pagina delle schede dei compiti: solo materia, senza «Pagina N» (dichiarato dalla chat). Dispensa e mappe PDF non rigenerate con i compiti (dichiarato).
- NON VERIFICATO:
  - Voci non verificate con trascrizione (nessun whisper): pronuncia dei nomi stranieri (Codex Alimentarius, terroir, ready to eat, novel food, Dolphin Safe, Friend of the Sea, Fairtrade, Km zero), numeri e date nelle voci Kore, bordi/volume delle voci, voce COMPITI.
  - Nel .vtt (800 + 531 cue) nessuna occorrenza di Caputi, Piera, professor*, «lezione N»: il nome non compare nei testi delle voci; ma il vtt non dice chi parla.
  - Giunzioni del docente (6 punti D1–D4, D5–D6: P1 846,7 / 1534,6 / 2320,5 / 3062,3 s; P2 813,1 / 1682,4 s): confrontate con il .vtt, l'ultima cue prima di ogni giunzione termina con punto e frase intera, e coincide con la tabella dei tagli (T1…T6); ascolto non possibile. Tagli interni (pause accorciate) e sincronismo labbra/voce non verificati; timbro (−17,1 dB) preso dal rapporto, non rimisurato.
  - Sovrapposizioni e card verificate a campione (1 fotogramma ogni 40 s su tutte e due le Parti + soste + coda), non su ogni secondo. Dimensione reale dei testi delle mappe (circa 32–36 px dal fotogramma a 1080p di P1 16:08, non misurata con strumenti).
  - Immagini ad acquerello: viste a campione, nessuna di altro argomento; non esaminata la risoluzione una per una. Dispensa A4 e PDF mappe non aperti.
  - Il controllo rapido è stato rilanciato una volta con OMP_THREAD_LIMIT=1 (la prima esecuzione si era bloccata in tesseract per il carico della macchina); nel fermare i processi bloccati ho terminato anche un processo tesseract che potrebbe non essere mio.

### Laboratorio dei servizi enogastronomici · Settore cucina · Lez. 7 · Offerta gastronomica · Parti: 1 · ESITO: MIGLIORIE
- Video controllati: Cucina_Lez7_Parte1_1080p (P1), 4056,15 s (67:36), vimeo 1258308313, delta durata vs CFG.dur = 0,0 s (234 MB, 1920×1080, 30 fps).
- Controllo rapido: P1 ESITO OK (−16,3 LUFS, picco −2,1 dBTP, nessuna pausa muta, nessuna schermata ferma oltre 3 min, nessun nome docente nel piè di pagina). Titolo di copertina non letto dall'OCR ma visto a occhio sui fotogrammi (16–30 s): «Offerta gastronomica» esatto. Titolo passato al controllo: «Offerta gastronomica».
- Tempi pagina: 6 soste (Q1 932,8; Q2 1861,8; Q3 2422,9; Q4 3502,8; Q5 3824,9; VF 3962,2) cadono tutte sulla scheda blu «Quiz» / «Verifica finale»; 5 tappe = 5 quiz + VF; la VF si ferma sulla sua scheda (7 domande, 80%), non a fine video. Compiti `CT.ap` presenti nella pagina (5), uguali a compiti.json.
- Risposte: nelle schede quiz/verifica (936, 938, 3828, 3831, 3962–3968 s) nessuna spunta né «Risposta A»; solo puntini e istruzioni.
- Struttura vista sul video: sigla 15 s, copertina, introduzione docente (nessun tondo nell'intro animata), per ogni argomento titolo + docente + «Lo sapevi?» + mappa (arg. 1–4) + ripasso + quiz; arg. 5 senza mappa (pillola), glossario, ripasso finale (5 punti), mappa finale, verifica, sigla finale con diritti, intro «Compiti», 5 compiti con bordo giallo, riga finale. Mappe: legenda BES in alto a destra, domanda come titolo, testo ≈34 px, costruite ramo per ramo (M2 e M4 viste).
- BLOCCANTI: nessuno
- MIGLIORIE:
  - Parte 1, 1453–1544 s (24:13–25:44) — schermata uguale per 90,0 s (slide «Pianificare / Leggere l'etichetta / Mantenersi aggiornati»): al limite dei 90 s Caputi.
  - Parte 1, 2:18–3:40 (137,99–219,72 s) — una sola card («L'uomo ha sempre dovuto procurarsi il cibo…») ferma 81,7 s (oltre 60 s). Altre card/schermate ferme 48–62 s: 656–705, 1091–1139, 1699–1750, 2440–2494 (stessa card «Le cucine scientifiche…»), 2515–2573, 2804–2866 («Il meccanismo prevede…» 62,2 s: oltre 60 s), 3345–3397.
  - Parte 1, 1:08–1:40 circa — dopo il titolo dell'argomento 1 la slide col docente resta senza card per ~30 s (solo titolo e tondo).
  - Parte 1, 1970 s (32:50) — card che comincia con il pronome «Essa rappresenta…» (continua la card precedente); 2250 s card «In questo ambito si distinguono:» non è una frase intera; 2650 s card che finisce con «;»; 2530/2570 s «…Hervé This. questa disciplina…» (iniziale minuscola dopo il punto).
  - Parte 1, 2690/2810 s — «N2O» sulla slide e nella parola chiave (il rapporto dice corretto in N₂O; nel video si legge «N2O»).
  - Parte 1, 1810 s — mappa 2: «Linee guida OMS» sigla non rispiegata sullo schermo (BES); la mappa è molto vicina al bordo sinistro/destro (margine ≈20 px).
  - Parte 1, 3945–3960 s (mappa finale) — i colori dei 4 riquadri (celeste, paglierino, menta, lilla) non corrispondono al significato della legenda BES.
  - Parte 1, 4010–4050 s (compiti) — le slide dei compiti non hanno «Pagina N» nel piè di pagina (dichiarato nel rapporto).
  - RAPPORTO_REVISIONE.md: l'intestazione è vecchia (66:15, 229 MB, «non c'è compiti.json, né intro Compiti»); è corretta solo dall'«Aggiornamento 28/12» (67:36, 246 MB nel rapporto contro 234 MB misurati). Nome materia al singolare «Laboratorio dei servizi enogastronomici» ancora da confermare (la master aveva scritto «Laboratori»).
  - Quiz da 25 domande scritte dalla chat, non approvate (dal rapporto); titoli mappe scritti dalla chat.
- NON VERIFICATO: voci non verificate con trascrizione (nessun whisper); nessun nome del docente nei sottotitoli .vtt delle voci (grep «Piera/Caputi/professoressa»: nessuna occorrenza), ma l'audio Kore non è stato ascoltato; timbro del docente −9/−20 dB (solo dal rapporto: P1A −8,4 dB, appena fuori fascia, uguale all'originale); sincronia labbra-voce e mai fermo il docente (il tondo si vede in movimento nei fotogrammi, non misurato); giunzioni del docente confrontate solo col .vtt (9 su 9 finiscono a fine frase: 8,44 / 13:40 / 20:39 / 29:10 / 34:24 / 38:24 / 45:46 / 56:37 / 62:32 del rapporto; cue-end vs taglio: D1b 0,01 s, D4b il cue «…alimentazione stessa.» termina 0,26 s DOPO il taglio a 3397,07 s → possibile coda della parola tagliata, da ascoltare); jingle quiz a +0,5 s e transizioni (solo audio, non ascoltate); dispensa e PDF delle mappe non scaricati; centratura del viso nel tondo vista solo sulle miniature (viso centrato, tondo morbido, limite sorgente dichiarato).

### Laboratorio dei servizi enogastronomici · Settore Cucina · Lez. 8 · Menù · Parti: 2 · ESITO: BLOCCANTE
- Video controllati: P1 = Laboratorio_servizi_enogastronomici_cucina_Lez8_Parte1_1080p (ultimo _vN sul ramo), 2481,8 s (41:21), vimeo 1258308365, delta vs CFG.dur 0,0 s. P2 = …Lez8_Parte2_1080p, 2467,15 s (41:07), vimeo 1258308426, delta 0,0 s. Soste: P1 Q1 1517 s e Q2 2386 s sulla scheda blu «Quiz · Domanda 1 di 5»; P2 Q3 1124 s, Q4 2026 s, VF 2252,5 s (scheda «Verifica finale», non a fine video): tutte giuste. Compiti `ap`: P1 vuoto, P2 con 5 compiti (OK, nell'ultima Parte). Tappe 2 + 2 (+VF) = quiz/argomenti.
- Controllo rapido (rifatto da me sui video scaricati): P1 ESITO OK (−16,7 LUFS, picco −2,5 dBTP, nessuna pausa muta, nessuna schermata ferma >3 min, 1920×1080 30 fps, 205 MB); P2 ESITO OK (−16,7 LUFS, picco −1,4 dBTP, nessuna pausa muta, 220 MB). Il json segna «titolo in copertina 0/1 parole»: è l'OCR; a vista la copertina dice «Menù» (corretto).
- BLOCCANTI:
  - Parte 1, 41:00–41:21 (2460–2481 s) — nel quiz dell'argomento 2 il video mostra la risposta: opzione verde con spunta ✓ e riga «✓ Nomi, contatti e preferenze.» / «✓ Monitorano il grado di soddisfazione dei clienti.» (domande 4 e 5). Stesso schema negli altri quiz (da verificare per Q1 di P1, non campionato in fondo alla domanda).
  - Parte 2, 34:00 circa (2040 s) — quiz argomento 4: «Quanto tempo consulta di solito la carta un cliente?» con A verde ✓ e «✓ Circa cinque minuti.» (risposta mostrata nel video).
  - Parte 2, 39:10 (2350 s) e 39:40 (2380 s) — verifica finale, domanda 6 e domanda 8: opzione corretta in verde con spunta e scritta «La risposta giusta è la D» / «La risposta giusta è la C». Regola AVVIO §2: nel video mai spunte né risposte.
- MIGLIORIE:
  - Parte 2, 39:10 e 39:40 — la scritta «✓ La risposta giusta è la C/D» cade sul piè di pagina (testo accavallato con «LABORATORIO DEI SERVIZI…»), da eliminare insieme alla rivelazione.
  - Parte 2, 35:50 (≈2150 s) — glossario: la lista scorre e l'ultima card («Action plan», poi «Target-group», «IGP») tocca/copre il piè di pagina e sbuca dal bordo inferiore.
  - Parte 2, 0:15–1:06 — «spiegone» della Parte 1 solo a card di testo (6 righe): senza immagini né mappe della Parte 1 (§3.6 le richiede). Non bloccante; è breve (48,9 s).
  - Parte 1, 0:14 e Parte 2, 0:10 — sigla del kit con «LABORATORI DEI SERVIZI ENOGASTRONOMICI» (plurale) e «[ALBERGHIERO · GASTRONOMIA]» tra parentesi quadre, mentre piè di pagina e copertina dicono «LABORATORIO DEI SERVIZI ENOGASTRONOMICI · SETTORE CUCINA» (nome come nel materiale della prof). Nome materia incoerente tra sigla e resto.
  - Parte 1, 19:20 (1160 s) — il pezzo p1c finisce su «…diciamo la sua bolla di ehm di comfort»: «ehm» lasciato (già segnalato dal rapporto, decide Sara).
  - Parte 2, 39:50–40:55 (compiti) — slide dei compiti senza «Pagina N» nel piè di pagina (già dichiarato nel rapporto). Compiti con «menu» senza accento (testo identico a quello del json/prof).
  - RAPPORTO_REVISIONE.md ha ancora la tabella controlli vecchia (P2 «39,9 min / 72177 fotogrammi») mentre il video attuale è 41:07 (aggiornamento 28/12 in fondo lo dice): documentazione non allineata.
- NON VERIFICATO:
  - Voci non verificate con trascrizione (nessun whisper): non ascoltate né trascritte; ho solo controllato il .vtt: nessuna occorrenza di «Caputi», «Piera», «professoressa» nelle voci Kore; il nome compare solo nella fascia gialla («Prof.ssa Piera Caputi») e nel foglio a ogni frame del docente. Pronuncia di «à la carte»/«table d'hôte» (voci M3, I7_TIPI, già sospette per il rapporto) non verificata.
  - Giunzioni del docente: controllate 14 contro il .vtt (P1: 0:56, 9:04, 11:51, 19:20, 23:08, 28:49, 37:17; P2: 3:38, 7:34, 11:04, 17:12, 24:01, 27:43, 31:05). Tutte cadono a fine cue/frase e il cue dopo comincia con una frase nuova. Non ho potuto ascoltare il taglio né misurare lo scarto labbra/voce (0,04 s) né se il tondo è «mai fermo» su sequenze continue (nei fotogrammi campionati il viso cambia sempre, ed è centrato e non tagliato).
  - Fotogrammi campionati ogni 40 s su tutte e due le Parti (62 per Parte) più i fogli del controllo rapido; non visti uno per uno i momenti tra un campione e l'altro. Il quiz 1 di P1 e il quiz 3 di P2 non sono stati guardati dopo le domande (rivelazione risposta); schermate card >60 s non misurate (nessuna card fissa evidente nei campioni).
  - Mappe viste a piena risoluzione: P1 (24:30 e 38:50–39:05) e P2 (32:30 mappa «Come si progetta un menù?»): colori BES con legenda in alto a destra, scritte ≈34–42 px, costruite a rami (visto in costruzione 38:50/39:05 e 31:50/32:30). La mappa finale (37:10) e la mappa «Che cos'è il menù?» (17:50) viste solo in miniatura (testi circa 30–34 px, non misurati).
  - Compiti: letti a voce (voce COMPITI) non verificati con la trascrizione; sullo schermo i 5 compiti compaiono uno alla volta col bordo giallo e c'è la riga finale «Svolgi i compiti qui sotto…», dopo sigla finale con diritti (2382–2386 s) e intro «Compiti» (≈3,9 s).
  - Timbro/volume docente, nomi e misure della prof (Caputi: controllo doppio) e dispensa/mappe PDF non controllati (non scaricati). Sottotitoli non contati.

### Laboratorio dei servizi enogastronomici · Settore Cucina · Lez. 9 · La ristorazione · Parti: 2 · ESITO: MIGLIORIE
- Video controllati: LabCucina_Lez9_Parte1_1080p.mp4 (2409,20 s = 40:09, vimeo 1258308494, delta vs CFG.dur 0,00 s, 129,6 MB); LabCucina_Lez9_Parte2_1080p.mp4 (2580,89 s = 43:00, vimeo 1258308605, delta 0,00 s, 165,2 MB). Entrambi 1920×1080 30 fps; P2 77426 fotogrammi = durata×30. Parti più corte di 50 min: dichiarato dalla chat (materiale della prof insufficiente), ammesso dal §3.6.
- Controllo rapido: P1 NON COMPLETATO (controllo_rapido.py partito due volte, ma con la macchina molto carica non è arrivato in fondo in 50 min: nessun ESITO, nessun foglio generato da me); P2 NON COMPLETATO (idem). Quindi niente «OK» da riportare. Misure fatte a parte con ffmpeg sui file ricomposti: P1 −16,2 LUFS, picco −1,5 dBTP, LRA 3,1; P2 −16,3 LUFS, picco −1,4 dBTP, LRA 4,5 (entro −16±1, ≤ −1 dBTP). Nessuna pausa muta ≥2,5 s (silencedetect −45 dB: massimo 1,91 s). Il json e il foglio consegnati dalla chat dicono ESITO OK (non rifatto da me).
- BLOCCANTI: nessuno
  - Verificato: soste Q1 (1138,8 s) e Q2 (2402,3 s) in P1, Q3 (1177,0), Q4 (2334,5) e VF (2474,3) in P2 cadono tutte sulla scheda blu «Quiz» / «Verifica finale» (visto a t e t+2 s); la verifica non è a fine video ma sulla sua scheda, seguita da sigla finale. 4 tappe = 4 quiz (5 domande ciascuno nel QZ della pagina) + VF da 10 domande. Dopo ogni scheda quiz il video prosegue con titolo del nuovo argomento/glossario (campionato a +4, +10, +20, +30 s): nessuna spunta, «Risposta A» o crocetta. Compiti: CT.ap con 5 compiti nella pagina P2 (ultima Parte), CT vuoto in P1 (giusto); compiti.json con 5 esercizi uguali. Nel video: «GRAZIE PER L'ATTENZIONE» con audio e avviso dei diritti, intro «Compiti» con jingle, 5 compiti uno alla volta con bordo giallo, riga finale «Svolgi i compiti qui sotto e premi Consegna…». Nome della prof: 0 occorrenze nei .vtt; sulle slide solo nella fascia gialla; piè di pagina «materia + Pagina N». Nessun numero di lezione, fondo bianco, nessuna scheda bianca vista in 120 fotogrammi (1 ogni 40 s) più sequenze fitte sul finale. Tondo della prof centrato sul viso e in movimento, niente tondo nell'introduzione animata.
- MIGLIORIE:
  - Parte 2, 05:40–07:40 e 08:20 circa — titolo «I banchetti: congressuali, aziendali, privati e cerimoniali» su 2 righe, la seconda riga tocca il bordo della card sotto (stesso difetto già segnalato dalla chat per P1 ~19:14, ~34:17 «Ristorazione viaggiante: a terra, a bordo, su strada e per mare», P2 ~14:41).
  - Parte 1, 35:00–35:40 — parola chiave troncata: «Ristorazione navale o» (nella colonna destra).
  - Parte 1, ~32:20–33:00 e Parte 2, ~17:00 — card con doppio pallino («• • Le imprese interessate…», «• Seguire nei minimi particolari…», elenco puntato dentro card già col pallino).
  - Parte 2, ~22:20 — slide «Gender gap e parità di genere»: card isolata «Rafforzamento dell'immagine e della reputazione aziendale.» è un frammento di elenco, non una frase intera e fuori contesto (card non «intera» come richiesto dal §4).
  - Parte 2, 02:00–04:50 e 31:00–34:00 — struttura mappe: la mappa 3 (catering/banqueting/eventi) e la 4 vengono entrambe dopo l'argomento 4; l'argomento 3 va da pillola a quiz senza mappa (scelta dichiarata dalla chat). Non c'è una «mappa finale della lezione» unica: nel ripasso finale (~40:20) si vedono le mappe 2 e 4. Le 4 mappe non hanno il titolo-domanda del docente (domande scritte dalla chat, dichiarato).
  - Parte 1, ~11:40–12:20 — due campioni consecutivi (a 40 s l'uno dall'altro) mostrano la stessa card in corso («Infine, si distinguono la ristorazione a domicilio…»): card sola ≥40 s, durata esatta non misurata (rischio >60 s).
  - Tondo della prof piccolo e morbido (sorgente 62 px mostrato a ~130 px, dichiarato); tono della foto cambia durante la Parte 1 (webcam originale); intero Parte 2 il tondo ha sfondo diverso rispetto alla Parte 1.
  - Rapporto di consegna non aggiornato in alcuni punti: dice «Compiti: nessuno» e P2 41,47 min / 74642 fotogrammi, mentre il video ora contiene i compiti (43:00, 77426 fotogrammi); dispensa A4 e PDF mappe non rigenerati con i compiti (dichiarato dalla chat).
  - Segnalato dalla chat e da portare a Sara (non toccato): temperatura a voce «75 °C» (trascrizione automatica) contro +65 °C nel PDF; quiz scritti dalla chat e non ancora approvati dalla master; nome della materia (PDF «Laboratorio dei servizi enogastronomici - Settore Cucina» vs file di avvio «Laboratori enogastronomici cucina»).
- NON VERIFICATO: controllo_rapido.py (non arrivato in fondo, vedi sopra; OCR del piè di pagina e «schermata identica oltre 3 min» quindi non misurati da me: ho solo il campione 1 fotogramma/40 s, senza casi evidenti oltre 90 s); sincronia card ±1 s sui 10 punti (la chat stessa dichiara solo 4/10 confermati e 29 card interpolate: da controllare a occhio); voci non verificate con trascrizione (nessun whisper): la chat segnala APPROF_1 e APPROF_3 con istruzioni di stile lette a voce, tagliate i primi 17 s, in APPROF_3 «servir.» e «aver.» dubbi, non riascoltate; pronuncia dei nomi stranieri (cook & chill, cook & hold, free-flow, event planner…) non verificata; nel .vtt il nome della prof non compare, ma i sottotitoli non sono stati riletti; giunzioni del docente: confrontate 9 fini-pezzo della tabella tagli (P1 1:01,8 / 5:41,5 / 17:06,9 / 26:55,7 / 38:18,7; P2 4:32,5 / 18:55,2 / 30:25,3 / 35:42,1) con le fini dei cue del .vtt (tutte coincidono entro ±0,2 s e chiudono la frase), ma non posso ascoltare né vedere il taglio nel video; sincronia labbra e timbro (−14,2 dB P1, −9,6 dB P2, dichiarati) non misurati; saturazione della sorgente dal min 31:11 dell'originale (dichiarata) non valutabile all'ascolto; quiz: scatto jingle a +0,5 s non rimisurato (dichiarato 0,000/−0,003 s); mappe: scritte ≥34 px e costruzione ramo per ramo solo a campione su fotogrammi (testo leggibile a 1080p, legenda BES in alto a destra presente); dispensa A4 e PDF mappe non aperti; approfondimenti e acquerelli non visti uno a uno (campione: confronto commerciale/collettiva, catena del caldo e freddo, banqueting, tavoli del buffet coerenti col testo); non verificato che «le immagini corrispondano a ciò che dice il docente» oltre al campione.

Cucina 1 · [DEFORMATA] no
Metodo: riquadro card (380x212, 1,792 = 1376/768) e ricerca MSE di (largh,alt) dell'originale nel riquadro; precisione ~±1%.
- COPERTINA P1 @42s: orig 1376x768, mostrata 520x290, scarto +0,1%
- A1 (P1 @285s): mostrata 380x212, 0,0%
- A2 (P1 @1000s): 380x212, 0,0%
- A3 (P1 @1400s): 380x212, 0,0%
- A4 (P1 @2400s): 380x212, 0,0%
- A5 (P2 @350s): 380x212, 0,0%
- A6 (P2 @1105s): 380x212, 0,0%
- A7 (P2 @1500s): 380x212, 0,0%
- A8 (P2 @2370s): 380x212, 0,0%

Cucina 2 · [DEFORMATA] no
Card 1034x580 (1,783); fit MSE nel riquadro interno, precisione ~±1%.
- azzurri (AP1 P1 @440s): orig 1376x768, mostrata ~1018x563, +1,0% (limite di risoluzione)
- bianchi (AP2 P1 @1255s): +1,0%
- anguilla_migrazione (AP3 P1 @1700s): +1,0%
- acquacoltura (AP4 P1 @2195s): 0,0%
- freschezza (AP5 P2 @580s): 0,0%
- conservazione (AP6 P2 @995s): 0,0%
- sfilettatura (AP7 P2 @1610s): 0,0%
- molluschi_crostacei (AP8 P2 @2090s): +1,0%
- cotture (AP9 P2 @2555s): +1,0%
- acqua_dolce (ripasso "Prima di continuare" P2 @20s, card 980x548): -0,2%
Non misurabile: copertina P1 (solo testo, nessuna immagine nel video: non e' un difetto di proporzioni).

Cucina 3 · [DEFORMATA] no
- COPERTINA Pasticceria (P1 @40s): orig 1376x768; SIFT+RANSAC (1730 inlier): scala x 1,0084, y 1,0077, mostrata ~1388x774, scarto +0,07% (l'immagine sborda di ~137 px a destra del fotogramma: ritaglio, non deformazione)
- A1_conservazione (P1 @365s): card 860x480, scarto -1,2% (resid. di griglia)
- A2_friabili (P1 @1150s): -0,2%
- A3_sfoglia (P1 @1525,3s, fotogramma in dissolvenza, fit con guadagno): +0,7% (griglia)
- A4_lievitati (P1 @1950s): +0,7%
- A5_meringhe (P1 @2680s): +0,7%
- A6_conserve (P2 @240s): -0,2%
- A7_cacao (P2 @820s): +0,7%
- A8_gelato (P2 @1365s): -0,2%
- A10_fairtrade (P2 @2370s): +0,7%
- ripasso Parte 2 (P2 @30s, usa A1): -1,2%
Non misurati: A9 (nel video A9x1..x3 sono solo testo, nessuna immagine), A3_choux, cover_parte2 (non trovata in scena).

Cucina 4 · [DEFORMATA] no
Originali tutti 1376x768 (1.792). Rapporto sx/sy misurato su bbox contenuto (soglie 40/70), codice con object-fit:contain.
- COPERTINA (P1 ~25 s): orig 1164x642 -> mostrata 679x378, scarto -0.9%
- AN1 (~437 s): 1217x317 -> 710x183, +1.1%
- AN3 (~1006 s): 1142x587 -> 676x347, +0.1%
- AP4 (~1524 s): 923x632 -> 547x373, +0.4%
- AN4 (~2464 s): 1145x433 -> 678x257, -0.2%
- AP8 (~3168 s): 917x507 -> 539x299, -0.3%
Non misurati: AN2, AP5, AP7.

Cucina 5 · [DEFORMATA] SÌ (copertina, BLOCCANTE)
Originali tutti 1376x768. Codice usa IMG_COPERTINA da /work/prod/img_clean/ (versione ripulita), non l'originale.
- COPERTINA (24 s e 28 s): contenuto (tavola) orig 723x471 -> mostrata 375x219; sx 0.52, sy 0.465; scarto +11.2% (orizzontalmente allungata / verticalmente schiacciata) -> DEFORMATA. Visibile anche nella scena ARGS (~95 s) che riusa la stessa immagine (non misurata).
- A1 marchi (515 s): 926x665 -> 528x377, +0.6%
- A2 nordovest (978 s): 900x577 -> 514x325, +1.4%
- A3 nordest (1366 s): 1271x259 -> 727x148, +0.1%
- A4 centro (1690 s): 908x574 -> 519x329, -0.3%
- A5 sud (1987 s): 975x625 -> 556x356, +0.1%
- A6 isole (2390 s): 1047x417 -> 597x237, +0.3%
Non misurata: IMG_GLOSS (non trovata nel fotogramma del glossario a 2600 s).

Cucina 6 · [DEFORMATA] no
Originali tutti 1376x768. Misura su bbox contenuto (soglia 70, per A4 anche 100/140); immagini mostrate in riquadro-card con contain.
- COPERTINA (P1 32 s): orig COPERTINA -> mostrata 528x277, scarto +0.1%
- A1 NOVELFOOD (P1 877 s): 625x400, -1.4%
- A2 QUALITA (P1 1560 s): 662x398, -0.9%
- A3 LIBERATERRA (P1 2350 s): 702x345, -0.1%
- A4 CELIACHIA (P1 3086 s): 694x286; +4.7% a soglia 70 (rumore da tratti chiari della spiga), 0.998-1.008 a soglie 100/140 e scala x=0.688 = scala y attesa -> non deformata
- A5 TIPICI (P2 840 s): 729x396, +0.6%
- A6 HACCP (P2 1710 s): 740x505, +0.7%
Non misurate: ALLERGENI, FILIERA, GAMME, TONNO, VINO (non viste nei fotogrammi campionati).

Cucina 7 · [DEFORMATA] no
- COPERTINA 0:25 (orig IMG_COPERTINA 1376x768): mostrata 770x432 (da bbox contenuto) — scarto -0.57%
- A1 (Romani) 9:00 (1376x768): scala x 0.6446 / y 0.6445 — scarto +0.01%
- A3 (piatti) 34:38 (1376x768): x 0.6319 / y 0.6309 — +0.16%
- A5 (donazione) 62:45 (1376x768): x 0.6370 / y 0.6341 — +0.45%
- A2, A4 senza immagine. Non misurate le immagini delle scene D.

Cucina 8 · [DEFORMATA] no
- COPERTINA P1 0:25 (IMG_cover_menu 1376x768): scala x 0.5799 / y 0.5812 (mostrata ~800x446) — scarto -0.22%
- A1 P1 9:20 (IMG_marketing 1376x768): x 0.5817 / y 0.5815 — +0.03%
- A2 P1 37:32 (IMG_social 1376x768): x 0.5806 / y 0.5785 — +0.37%
- A3 P2 3:52 (IMG_storia_menu 1376x768): x 0.5810 / y 0.5810 — +0.01%
- A4 P2 27:57 (IMG_progettazione 1376x768): x 0.5807 / y 0.5815 — -0.14%
- Non misurate: immagini delle scene D/altre.

Cucina 9 · [DEFORMATA] no
(metodo: template matching 2D, scansione sx/sy sull'originale 1376x768)
- COPERTINA P1 0:25 (IMG_COPERTINA 1376x768): mostrata 821x458 — scarto 0.0% (bbox -0.46%)
- A1 P1 6:00 (IMG_A1_tipologie): miniatura 260x146 — -0.4%
- A2 P1 27:15 (IMG_A2_mensa): miniatura 220x122 — +0.4%
- A3 P2 4:55 (IMG_A3_planning): miniatura 440x246 — 0.0%
- A4 P2 30:45 (IMG_A4_buffet): miniatura 300x168 — -0.4%
- Nota: in lez09 le immagini degli approfondimenti sono miniature piccole (~160-440 px): precisione di misura ~±1.5%.

Cucina 1 · risposte nel video: NESSUNA (P1 Q1-Q4, P2 Q5-Q8+VF; finestre -6..+108 s guardate)
Cucina 2 · NESSUNA (P1 Q1-Q4, P2 Q5-Q9+VF)
Cucina 3 · NESSUNA (P1 Q1-Q5, P2 Q6-Q10+VF)
Cucina 4 · NESSUNA (P1 Q1-Q8+VF) · soste riallineate: TORNANO tutte (18/18 fotogrammi stop.t e +2 s su scheda blu Quiz/Verifica finale); CFG.dur 3612.1 = video 3612.1 (delta 0.0)
Note non bloccanti fuori ambito: "GRAZIE PER L'ATTENZIONE" nero muto a fine P1 di Cucina 3 e prima dei Compiti in Cucina 2/3/4 (4 non ha sigla con avviso diritti visibile); Cucina 2 P2 Q5: una card sola ~90 s.

Cucina 5 · risposte nel video: NESSUNA. Parte 1, soste Q1–Q6 e VF: finestra stop.t-6…+84 s guardata a passi di 6 s. Dopo ogni scheda quiz ("Metti alla prova", ~12 s) compare subito il contenuto normale (titolo argomento / glossario / "Fine della lezione"). Nessuna spunta, nessuna opzione verde/rossa, nessuna "risposta giusta". VF: scheda ~18 s, poi "Fine della lezione". Durata video = CFG.dur (2877.03).
Note fuori scopo: ripasso Nord-Est (24:35) con riga glossario sovrapposta all'ultima card; "Grazie per l'attenzione" muto fisso (46:33) prima dei compiti.

Cucina 6 · risposte nel video: NESSUNA. P1 Q1–Q4 e P2 Q5, Q6, VF: finestra stop.t-6…+108 s a passi di 6 s guardata. Dopo ogni scheda quiz (~10-12 s, solo titolo + "5 domande · serve almeno l'80%") segue subito il contenuto normale (titolo argomento / glossario / "Grazie per l'attenzione"). Nessuna spunta, nessun verde/rosso, nessuna "risposta giusta". Q4 (P1, t=3138.78): la scheda dura ~11 s e la Parte finisce (3149.62 = CFG.dur). Durate video = CFG.dur in P1 e P2.

Cucina 7 · risposte nel video: NESSUNA. P1 Q1–Q5 e VF: finestra stop.t-6…+108 s a passi di 6 s guardata. Dopo ogni scheda quiz (~10-12 s: titolo, 5 pallini, "5 domande · serve almeno l'80%") segue subito il contenuto normale (titolo argomento / glossario / "Grazie per l'attenzione"). Nessuna spunta, nessun verde/rosso, nessuna "risposta giusta". Durata video = CFG.dur (4056.15). Fuori scopo: "Grazie per l'attenzione" statico prima dei compiti; tondo della prof piccolo nelle slide.

Cucina 9 · risposte nel video: NESSUNA. P1 Q1, Q2 e P2 Q3, Q4, VF: finestra stop.t-6…+108 s a passi di 6 s guardata. Dopo ogni scheda quiz (~10 s, "5 domande · serve almeno l'80%") segue subito il contenuto normale (slide argomento / glossario / "Grazie per l'attenzione"). Nessuna spunta, nessun verde/rosso, nessuna "risposta giusta". Q2 (P1, t=2402.27): scheda ~7 s e la Parte finisce (2409.2 = CFG.dur). Durate video = CFG.dur in P1 e P2. Fuori scopo: a +18 s dopo VF dissolvenza con "Compiti" sovrapposto alla prima domanda.

### Controllo mirato «risposte nel video» (finestra intera dopo ogni sosta, un fotogramma ogni 6 s) e ricontrollo Cucina 4
- Cucina 1, 2, 3, 4, 5, 6, 7, 9: **nessuna risposta** nel video (né spunte, né verde/rosso, né «risposta giusta»). Non verificato: audio. Cucina 8: risposte PRESENTI (bloccante, vedi sopra).
- **Cucina 4 dopo il riallineamento della master: soste OK.** Q1–Q8 e VF cadono tutte sulla scheda blu «Quiz»/«Verifica finale» (fotogrammi a stop.t e +2 s); CFG.dur 3612,1 = durata video. Resta da fare: rigenerare timeline/scheda_pubblicazione sul video finale (i tempi quiz_s dei json erano quelli vecchi). In Cucina 4 dopo la verifica si vede solo «Grazie per l'attenzione», senza avviso dei diritti nei fotogrammi guardati.
- Difetti visti di passaggio (non bloccanti): «Grazie per l'attenzione» nero/statico prima dei compiti in Cucina 2, 3, 4; Cucina 2 Parte 2 (Q5): card sola ferma ~90 s; Cucina 5 ~24:35 riga del glossario sovrapposta all'ultima card; Cucina 9, ~18 s dopo la verifica finale, «Compiti» sovrapposto alla prima domanda.

### Controllo «immagini DEFORMATE» (richiesto da Sara 28/12 21:30) · Cucina 1–9
Metodo: rapporto larghezza/altezza dell'immagine mostrata nel video (copertina + approfondimenti, 3–8 per lezione, a piena risoluzione) contro gli originali `scambio/<tag>/img/` sul ramo `voci-<tag>`; soglia 3%. Originali tutti 1376×768.
- **Cucina 5 · [DEFORMATA] — BLOCCANTE.** Copertina, Parte 1, ~0:24–0:28: tavola 723×471 → 375×219, scala 0,52 in orizzontale e 0,465 in verticale, scarto **+11,2%** (allungata in larghezza, schiacciata in altezza). Compare allo stesso modo anche nella scena «Gli argomenti di oggi» (~1:35, non misurata). Nel montaggio la copertina è letta da `img_clean/IMG_COPERTINA.png`, versione ripulita dell'originale: da rifare con *contain*. Gli approfondimenti A1–A6 sono a posto (scarti ≤1,4%).
- Cucina 1 · [DEFORMATA] no (copertina +0,1%, A1–A8 0,0%).
- Cucina 2 · [DEFORMATA] no (9 immagini + ripasso, scarto max +1,0% = passo di misura). La copertina P1 è solo testo.
- Cucina 3 · [DEFORMATA] no (copertina +0,07%, A1–A10 entro ±1,2%). Nota: la copertina sborda di circa 137 px a destra del fotogramma (ritaglio, non deformazione).
- Cucina 4 · [DEFORMATA] no (copertina −0,9%, altre entro ±1,1%).
- Cucina 6 · [DEFORMATA] no (scarti entro ±1,4%); A4 «celiachia» incerta (+4,7% con una soglia, 0,2–0,8% con le altre): considerata non deformata, da riguardare a occhio.
- Cucina 7 · [DEFORMATA] no (max 0,57%). Cucina 8 · no (max 0,37%). Cucina 9 · no (miniature piccole 160–440 px, incertezza ±1,5%, scarti ≤0,46%).
- Non misurato: le immagini non campionate (circa 3–8 per lezione); Cucina 10 (non ancora consegnata).

