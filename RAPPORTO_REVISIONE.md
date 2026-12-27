# Rapporto di revisione · Laboratori tecnologici ed esercitazioni · «Taglie» · Parte 1

Lezione `moda-laboratori-III-IV-lez14` (Tecnico Istituto Moda, III–IV anno). Una sola Parte, 60 min 24 s. Riconsegna 28/12 con le figure rifatte in vettoriale.

## Esito
- `controllo_rapido.py`: **ESITO «DA CORREGGERE» per un solo punto**: schermata uguale oltre 3 minuti (vedi «Difetti residui»). Tutto il resto del controllo è a posto: 1920×1080, 30 fps, 214 MB, −16,5 LUFS, picco −1,2 dBTP, fotogrammi 108719 = durata × 30, **nessuna pausa muta oltre 2,5 s**, nome del docente mai nel piè di pagina, schede a tutto schermo, titolo in copertina 1/1.
- Non l'ho sistemato perché servono più animazioni con voce Kore (quota voci della master): lo scrivo alla master, che decide.

## Misure
- Schermate ferme: l'intervallo massimo senza cambio di card/slide, calcolato dai tempi, è **68 s** (T4); il controllo rapido invece segnala ancora «schermata identica oltre 3 min» (9 tratti 3,2–7,2 min) con la sua soglia di somiglianza sul fondo della slide: come nella prima consegna, per le animazioni Kore decide la master.
- Controllo jingle del quiz: scarto +0,002 s su Q1–Q5. Durata e fotogrammi uguali alla prima consegna (108719).
- Durata 3623,97 s (60,40 min); video x264 (veryfast, CRF 18 sui pezzi, copiati senza ricodifica), AAC 192k 48 kHz.
- Volume −16,5 LUFS; limitatore per portare il picco a −1,2 dBTP.
- Timbro (acuti > 4 kHz meno volume > 100 Hz), nuovo contro originale, sugli stessi tratti: T1a −7,1 / −7,2 dB; T2b −8,5 / −8,3; T4 −9,5 / −9,4; T5b −8,8 / −8,7. Differenza ≤ 0,2 dB: la voce non è alterata. (Anche l'originale è a −7…−9,5 dB: la pulizia non cambia nulla.)
- Nessun fermo immagine del docente (il tondo è sempre video).

## Struttura
Sigla · copertina «Taglie» (benvenuto) · 5 argomenti [titolo con jingle · docente con slide · approfondimento animato · «Ora torniamo dalla professoressa» · mappa (argomenti 1, 3, 5) · ripasso con jingle · quiz da 5 domande] · glossario · ripasso finale · mappa finale · verifica di sbarramento (10 domande, soglia 80%) · sigla finale con avviso diritti · intro «Compiti» · compiti letti dalla voce Kore.
Timeline in `timeline_Parte1.json` (il pezzo del docente dell'argomento 4 si chiama `T4_docente`).
Jingle dei quiz a +0,5 s: scarto 0,002 s su tutti e 5 i quiz (`controllo_jingle_Parte1.txt`).

## Tagli del docente (fine di ogni pezzo)
Vedi `tabella_fini_docente.json`: tutti e 9 i pezzi finiscono su frase finita (minuto, ultime parole, frase finita sì). Pause oltre 1,2 s accorciate a 0,6 s solo tra due frasi. Tolti solo 6 segmenti di incespicamento (indici ASR 6, 56, 189, 201, 257, 297): **non verificato ascoltando**.
Tagli proposti al docente: nessuno.

## Anomalie nel materiale (riportate come le dice la prof)
- Per la camicia dice «taglia base 42 mm»; il PDF dice «taglia base 42».
- 5 cm ÷ 8 unità antropometriche = 0,625: la prof dice 0,6 cm; riportato 0,6 cm, senza calcoli aggiunti.
- Mappa 3: «linee orizzontali → larghezze»; il PDF dice «linee perpendicolari alla linea di start».
- Le 4 mappe del docente non hanno la domanda come titolo: **ho scritto le domande con le sue parole** (es. «Come si classificano le persone per altezza e per drop?»).
- La pagina «tabella generale delle misure» del PDF (p. 3) non è mai citata dalla prof: non usata.
- Nome della materia: il materiale dice «Laboratori tecnologici» (PDF) e «esercitazioni» (titolo); uso «Laboratori tecnologici ed esercitazioni», come nella sigla. La master confermi.
- Il parlato non è identico al PDF: le card sono frasi intere del PDF, accese quando la prof comincia a dirle.

## Refusi corretti nelle nostre slide
Slide e tabelle sono rifatte a partire dal PDF (accenti e maiuscole controllati); tabelle (classi, aliquote, calibrato) riscritte in vettoriale e controllate sui valori della slide originale ingrandita. Nessun refuso su nomi scientifici (non ce ne sono).

## Cartamodelli e disegni (rifatti in vettoriale, 28/12)
Decisione di Sara/master 27/12: le 10 figure (image6, 7, 8, 11, 12, 13, 14, 15, 17, 18 del pptx) sono state **rifatte in SVG** (`disegni_svg/`): linee e punte di freccia come tracciati vettoriali con i colori campionati dall'originale; **tutte le scritte come testo vero Figtree** (quote, didascalie, intestazioni, «start», «0 mm», ecc.), refusi della prof mantenuti (es. «Garodo P1» in image6: probabilmente «Metodo», da segnalare a Sara). Nel video e nella dispensa le slide con le figure sono state rifatte; nessun'altra scena e nessuna voce toccata.
**Come sono fatte, detto chiaramente:** non sono un ricalco a linea centrale puro. Rette, assi, tabelle, frecce e quote sono costruite da coordinate misurate sull'originale; i fasci di linee parallele dello «Sviluppo» sono ricostruiti dentro la banda d'inchiostro (nel raster sono fusi per aliasing: il numero esatto di linee non si recupera); in image6 alcuni angoli sono toppe di poligono prese dal contorno dell'originale, di colore uniforme.
**Controllo a 4× da un agente separato** (che non ha disegnato), in pixel della sorgente (rette 1,5 px, curve 2 px), 4 giri: dettagli e coordinate in `disegni_svg/CONTROLLO_DISEGNI.md`. Esito finale: **tutte e 10 «OK con residui»**, nessun difetto grande (linee mancanti/in più, scritte sbagliate).
- Difetti trovati nel 1° giro: tutte e 10 fuori limite (punte fino a 99 px a 4×; fasci sbagliati, linee in più/mancanti, linee doppie di spessore, «start» tagliato). Corretti nei giri successivi.
- **Residui (non bloccanti, per la master):** scarti 4–7 px sorgente su pochi pixel nei fasci di image6 (13 px in (186,1031)), image17 ((571,121) 6,6 px) e image18 (manica, fino a 5,8 px); image14/15 fino a 4,5 px; image8 5,8 px; image13 4,1 px (curva pannello 4); image7 5,8 px. p99 della maschera ≤ 1,3 px nelle figure. Frecce di image18 vicine alle «V» e alcune tacche in basso semplificate; piccoli blocchi neri più spessi (davanti di image17, orlo manica di image18); chiazze pallide nelle toppe di image6 (visibili solo da vicino).
- Le didascalie sono in Figtree (l'originale è un serif): stesse parole e a capo, forma dei glifi diversa.
- **Non verificato:** ogni cifra di image14, 15, 17, 18 una per una; la distinzione retta/curva (euristica); il confronto dei colori linea per linea.
- Le tabelle (classi, aliquote, calibrato) restano vettoriali HTML come prima.

## Immagini
- Acquerelli generati dalla master (immagini.json): copertina, A1 busto, A3 altezze, A4 punteruolo, A5 CAD. Non usati: A3 conformazioni e A5 camicia (nell'immagine c'è la scritta inglese «PENCIL ONLY»).
- Video sorgente della prof a 852×480: il tondo risulta morbido (non migliorabile).

## Voci Kore
51 voci (50 + MAPPAFIN) ricevute. Bordi sotto 0,03 in tutte. Controllo con trascrizione automatica: coerente con i testi (differenze solo di riconoscimento sulle voci brevi). **Non ascoltate una per una**: la pronuncia di «mass-market», «dx/dy/dl», «P1/P2» da verificare dalla master.

## Quiz, verifica, compiti
- `quiz_argomenti.json` (5×5, soglia 80%): **da approvare dalla master**.
- `verifica_finale.json`: 10 domande dal test Excel del docente (`test_finale.xlsx`, originale non toccato), risposte mescolate.
- `compiti.json`: 4 compiti con le parole del docente.

## Dispensa e mappe
- `Dispensa_A4_Parte1.pdf`: 72 pagine A4 orizzontale, stesse slide del video senza il tondo; copertina identica; testo invisibile selezionabile; piè di pagina materia + pagina.
- `Mappe_A4_Parte1.pdf`: copertina con «MAPPE», 4 mappe.
- Sottotitoli `.vtt`: fatti dalla trascrizione automatica del docente e dai testi delle voci Kore, sul video finale; i termini della prof non sono stati ricontrollati parola per parola.

## Difetti trovati e corretti in lavorazione
- Copertina: l'acquerello copriva titolo e argomenti → rifatta.
- Ripasso 2: testo fuori dallo schermo → adattamento automatico.
- Pause mute fino a 4,2 s tra scene e dopo le mappe → suono di transizione portato a livello udibile e collocato al confine; piccolo suono a metà della tenuta delle mappe e dei quiz.
- Picco +0,7 dBFS → −1,2 dBTP.

## Difetti residui / non verificati
1. **Schermata uguale oltre 3 minuti** (controllo rapido): 9 tratti da 3,2 a 7,2 min, sui pezzi lunghi del docente (le card cambiano a ogni frase del PDF, ma la prof parla a lungo su una frase). Per la regola di Caputi (max 90 s) servirebbero altre animazioni Kore dopo le parti tecniche: **chiedo alla master**.
2. Controllo al millesimo dei disegni: fatto da agente separato (vedi sopra). L'agente separato del §11 sul video finale non è stato lanciato: la lista del §11 è stata controllata da me sul foglio dei fotogrammi e dal json del controllo rapido.
3. Lip-sync: i pezzi sono tagliati e ricomposti dall'originale senza cambiare la velocità; scarto non misurato in modo strumentale.
4. Sottotitoli e voci non ascoltati.
