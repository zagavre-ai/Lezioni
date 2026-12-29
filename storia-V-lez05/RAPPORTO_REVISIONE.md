# Storia V · La Rivoluzione russa e la nascita dell'URSS · Parti 1 e 2 · Correzioni 28/12

Video: `StoriaV_Lez5_Parte1_1080p_v2.mp4` e `StoriaV_Lez5_Parte2_1080p_v2.mp4` (pezzi da 90 MB + sha256: `cat *.parte_* > file.mp4`).
Punto di partenza: Vimeo 1080p (ramo `revisione-storia-V-lez05` non esisteva; non esistono più nemmeno `consegna-`/`voci-storia-V-lez05`): P1 = 1253071274, P2 = 1253106768. Il docente e le voci non si toccano: l'audio è copiato bit per bit dal file di partenza.

## Correzioni 28/12

### BLOCCANTE · mappa del docente illeggibile / non costruita ramo per ramo
**Verifica prima (fotogrammi 1080p, misurato):** la mappa in P1 c'era, ma la controllo A non l'ha campionata. In P1 le mappe del docente erano 2 (argomento 2 «Come avviene la Rivoluzione di febbraio?» a 21:10–21:39 e argomento 4 «Come si svolge la Rivoluzione di ottobre?» a 43:08–43:28), in P2 altre 2 («Come si svolge la guerra civile russa?» a 14:53–15:21 e «Qual è la politica di Lenin dopo la fine della guerra civile?» a 24:53–25:20), più due miniature nello spiegone di P2 (0:44–1:32). Tutte costruite ramo per ramo con la voce, ma con testo di circa 14–16 px a 1080p (mappa piccola in un angolo della pagina): illeggibili. Il bloccante è quindi vero per tutte e 4 le mappe, non solo per quella di febbraio.

**Fatto (tutte e 4 le mappe, nelle stesse scene e agli stessi secondi, quindi durata, voce e soste invariate):** ridisegnate in vettoriale (HTML/SVG → 1920×1080), identiche a quelle del docente (`MAPPE LEZIONE 5.pdf`, release `mazzotti-storia-V`, pagine 1–4): stesse parole, stessa struttura, stesse frecce con le stesse etichette; titolo = domanda del docente; legenda BES in alto a destra; riempimenti pastello, bordo pieno colorato, testo blu notte, frecce blu notte; scritte dei riquadri 38 px, etichette delle frecce 34 px, titolo 60 px, legenda 30 px; nodo acceso in giallo mentre la voce lo legge; mappa intera ferma 3,4–3,9 s prima della dissolvenza (max 4 s).
Colori BES assegnati: concetto centrale pesca; «rivoluzione (marzo 1917)», «un governo bolscevico», «la Nuova politica economica» celeste (date/sequenze); parole chiave paglierino; «generali zaristi» e «Trockij» menta (esempi); conseguenze lilla («la possibilità di una rivoluzione socialista», «caratteri autoritari», «risultati economici disastrosi», «risultati positivi»).
Dissolvenze di 0,35 s in ingresso e 0,5 s in uscita (niente tagli secchi).

| Scena | Dove | Tempi di costruzione (voce esistente) |
|---|---|---|
| P1 febbraio | 21:09,7–21:38,9 | già costruita ramo per ramo dalla voce esistente: stessi istanti della versione vecchia |
| P1 ottobre | 43:08,0–43:28,5 | idem |
| P2 guerra civile | 14:53,4–15:21,1 | idem |
| P2 NEP | 24:53,4–25:20,4 | idem |
| P2 spiegone, febbraio | 0:44,4–1:11,3 | vedi limite sotto |
| P2 spiegone, ottobre | 1:11,3–1:32,2 | vedi limite sotto |

**Spiegone P2:** al posto delle due miniature a destra della card, nei momenti in cui la voce parla di quella parte della lezione (0:44–1:32) c'è ora la mappa a tutto schermo, costruita ramo per ramo: «difficoltà della guerra» su «Nel febbraio 1917…», «rivoluzione (marzo 1917)» su «lo zar Nicola II abdica», governo provvisorio e soviet su «Nasce il governo provvisorio… i soviet… dualismo di potere», rientro di Lenin e rivoluzione socialista su «Ad aprile torna Lenin… tutto il potere ai soviet, la pace e la terra»; stessa cosa per ottobre (argomento: «Dopo le giornate di luglio… i bolscevichi prendono il potere» poi «Ora vediamo che cosa fanno i bolscevichi al governo»). **Limite:** la voce dello spiegone legge le card, non le parole dei rami: alcune foglie («proseguire la guerra», «pace immediata», «caratteri autoritari») compaiono senza essere dette parola per parola. Le card dello spiegone per quei 48 s non si vedono più (la voce le legge comunque). Se Sara vuole la lettura esatta dei rami nello spiegone serve una voce nuova (durata +~40 s, soste di P2 da spostare); non l'ho chiesta alla master perché la voce esistente copre già il contenuto: decide la master.

**Non fatto / da sapere:**
- Il video di partenza è la codifica Vimeo 1080p (non il file master, non più nel repository): sulle parti ricodificate c'è una generazione in più (x264 veryfast CRF 19). P1 è stata ricodificata per intero; P2 a pezzi (stessi parametri) con concatenazione e audio copiato.
- `timeline_ParteN.json` e `scheda_pubblicazione_ParteN.json` **non rigenerati**: i sorgenti (timeline) non sono più su nessun ramo e durata, fotogrammi (P1 82447, P2 64293) e istanti di tutte le schede sono identici al file di partenza. Le pagine restano valide con CFG attuale.
- `soste_storia-V-lez05-pN.json`: **non servono** (durate e schede invariate: P1 2748,23 s, P2 2143,13 s; Q1–Q4 / Q5–Q9, VF alle stesse soste già verificate dalla controllo A).
- `compiti.json`: preso da `compiti_lezioni.json` (gh-pages), 4 compiti, invariati.
- Refuso del docente nella mappa 3: «Trockji» → scritto «Trockij» (nome corretto, coerente con le slide); da far ricontrollare alla master.
- Restano le MIGLIORIE della controllo A (titolo copertina «La rivoluzione russa», card tagliata nel ripasso finale P2, sigla finale/intro Compiti in P2, riga «Il docente spiega bene» nell'approfondimento, ecc.): non toccate, come da istruzioni.

## Misure sui file nuovi (controllo_rapido.py, ESITO OK entrambe)
| | P1 | P2 |
|---|---|---|
| formato | 1920×1080 30 fps | 1920×1080 30 fps |
| fotogrammi | 82447 (= originale) | 64293 (= originale) |
| durata | 2748,29 s | 2143,15 s |
| peso | 214 MB | 176 MB |
| LUFS / picco | −16,1 / −2,8 dBTP | −16,1 / −2,7 dBTP |
| pause mute > 2,5 s | nessuna | nessuna |
| schermate ferme > 3 min | nessuna | nessuna |
Fogli dei fotogrammi: `foglio_fotogrammi_*.jpg` (non campionano le scene delle mappe: le ho controllate a parte con fotogrammi ai tempi sopra, tutte e 6 le scene viste a 1080p).

## Cosa NON ho verificato
Parole del docente, sincro labiale, timbro, pronuncia dei nomi (audio non toccato, copia identica); controllo di un agente separato non eseguito (nessun agente separato disponibile in questa sessione): il controllo rapido e la visione dei fotogrammi li ho fatti io che ho montato.

## Strumenti
`strumenti/` : `mappe_def.py` (testi e struttura delle 4 mappe), `mappa_render.py`, `sostituisci.py` / `sostituisci2.py`, `spec_p1.json`, `spec_p2.json` (tempi). `mappe_nuove/`: le 4 mappe finali in PNG 1920×1080.
