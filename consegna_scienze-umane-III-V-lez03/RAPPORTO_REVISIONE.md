# Rapporto di revisione · Scienze umane · «Strategie di adattamento all'ambiente» (Parte 1)
Tag `scienze-umane-III-V-lez03` · Prof. Mazzotti · 1 Parte · 40 min 47 s (2446,9 s) · 73406 fotogrammi (= durata × 30) · 305 MB · 1920×1080 30 fps · AAC 192k 48 kHz.
Lezione più corta di 50 minuti: va bene (solo materiale del docente, regola §3.6).

## Esiti misurati
- `controllo_rapido.py`: **ESITO OK**, nessun errore (pause mute oltre 2,5 s: 0; nome del docente nel piè di pagina: 0; schermate ferme oltre 3 min: 0). Foglio dei fotogrammi e json consegnati e guardati.
- Volume −16,5 LUFS, picco −1,5 dBTP.
- `controllo_jingle.py`: scatto di ogni Quiz a +0,5 s con scarto da −0,014 a 0,000 s (soglia della procedura 0,05 s; non esattamente 0,0 s per Q1, Q3, Q4).
- Timbro del prof (rapporto energia >4 kHz / >100 Hz, 60 s dal blocco Allevamento): originale −15,7 dB, finale −17,2 dB (entro −9…−20).
- Voci Kore: coda di ogni file sotto 0,03 nei 50 ms finali (66 file). Dissolvenza 30 ms nel montaggio.
- Tagli del prof: tabella in `tabella_tagli.md`. Le 5 parti del prof cominciano e finiscono su frase intera (controllato sulla trascrizione); nessun taglio interno, nessuna pausa del prof superava 2,5 s.

## Struttura (minuti dal `timeline_Parte1.json`)
Sigla (quella vera, 15 s) · copertina con voce di benvenuto · introduzione del prof (0:29–1:20, riquadro solo mentre parla) · per ognuno dei 4 argomenti: titolo con jingle, prof con slide, approfondimento animato, mappa ramo per ramo, ripasso blu (jingle) + schema guidato, quiz da 5 domande · glossario (8 voci) · riepilogo finale · mappa finale · verifica di sbarramento (10 domande, test Excel del prof, soglia 80%) · sigla finale con avviso diritti. Transizioni: `trans.wav` + dissolvenza 0,35 s a ogni cambio.

## Cose da sapere (la master decide)
1. **Sigla di Scienze umane: quella vera** (`Sigla_Scienze_umane_15s.mp4`, dal ramo scambio-mazzotti). Il suo audio aveva un picco vero di +4 dBTP (file già saturato): l'ho abbassato di 5,5 dB con limitatore, quindi la sigla suona circa 5 dB più piano del resto (−21,9 LUFS invece di −16,4). Picco finale del video −1,4 dBTP, −16,6 LUFS. Se la master vuole la sigla a volume pieno serve un file con più margine.
2. **Compiti presenti** (dal PDF «LEZIONE 3.pdf»): intro «Compiti» 3,5 s con jingle, 4 compiti con le parole esatte del prof letti dalla voce Kore (una voce `COMPITI`, divisa tra le due schede alla fine del compito 2), riga finale «Svolgi i compiti qui sotto e premi Consegna…». `compiti.json` con 4 esercizi. Compiti anche nei sottotitoli e nella dispensa (3 pagine, ora 33). Le schede dei compiti hanno la card più alta del testo (non bloccante).
3. **Quiz scritti da me** (20 domande, `quiz_argomenti.json`) solo da parole del prof: **da approvare**.
4. **Titoli delle mappe** scritti da me come domanda con le parole del prof (il prof ha solo titoli-argomento). **Mappa finale composta**: le quattro mappe del prof riassunte con le loro parole (nessuna mappa unica del prof). Nella mappa 4 «IA» è spiegata: «IA, cioè l'intelligenza artificiale».
5. **Slide:** testi dalle slide del prof. Correzioni: «es.» → «per esempio» (BES). La slide «Caccia» è divisa in due (4 card → 2+2), «Impatto ambientale» divisa in due, la card «Agricoltura verticale» spostata nell'argomento Agricoltura (detta lì); slide «La pesca» **nostra**, con le parole dette dal prof (non c'è slide sua). Slide «Raccolta» 182 s con due card (la card 2 resta accesa 133 s): non bloccante.
6. **Nomi/ortografia:** «Vere Gordon Childe» (trascrizione: «Ver Gordon Child»), «Çatal Hüyük» (trascrizione: «Chataloju»), «Homo habilis» (trascrizione: «Hilis»). Nella trascrizione resta incerto «i Batois» (probabile nome di popolo): nei sottotitoli non corretto. Il prof dice «fine Mill Settecento» (probabile intoppo): lasciato com'è. **Anomalia da portare a Sara:** il prof dice che la caccia è «introdotta da forme arcaiche di Homo sapiens», mentre la domanda 2 del suo test dice che la caccia è stata introdotta da «Homo sapiens» e la slide dice Homo habilis ed Homo erectus.
7. **Webcam:** l'originale è piccola (247×139 px), ritagliata 4:3 (180×135) e ingrandita a 412×309: resa un po' morbida. Non migliorabile senza altro file.
8. **Sottotitoli** `.vtt`: prof dalla trascrizione automatica con poche correzioni sicure (da riletta per intero non fatta); voci Kore dal testo. Non rilette tutte.
9. **Nessuna immagine esterna e nessuna foto di persone:** animazioni solo con grafica vettoriale e testi del prof. Nessuna fonte da citare.
10. **Dispensa A4** (33 pagine, testo invisibile selezionabile) e **PDF mappe** (copertina «MAPPE», materia e titolo, 5 mappe): fatti dalle stesse schermate del video; le pagine animate sono l'ultimo fotogramma.

## Cosa NON è stato verificato
- Sincronia labbra misurata (non rifatta: audio e video del prof vengono dallo stesso file e dallo stesso taglio, mai spostati).
- `controllo_finale.py` (fermi del docente) non lanciato; vale `controllo_rapido`.
- Pronuncia dei nomi stranieri nelle voci Kore: affidata al controllo della master (non riascoltata da me).
- Controllo dell'agente separato: eseguito sul foglio, json e file di consegna (non sul video). Difetti trovati e come sono stati trattati: refusi nei campi `ref` di 3 quiz → corretti; riga vuota del rapporto → compilata; sha256 dei singoli pezzi → aggiunti; compiti e sigla (bloccanti per completezza) → dipendono dalla master, vedi sopra; schede degli approfondimenti con card più alte del testo (es. 35:31) → non corrette, non bloccante; il foglio non mostra glossario, mappa finale, verifica e sigla finale (struttura confermata solo da timeline e dal controllo rapido); le scritte delle mappe sono ≥34 px nel progetto ma non rimisurate sul video.
- Trascrizione confrontata parola per parola delle voci Kore: fatta dalla master.

## Altre note del controllo
- Verifica, domanda 9 (test Excel del prof): l'opzione errata «Reti, lance e fionde» contiene «lance», che è giusta: possibile ambiguità nel test del prof, non toccato.
- Domanda 2 della verifica (caccia introdotta da «Homo sapiens») contraddice la slide (Homo habilis ed Homo erectus): già in elenco anomalie, da portare a Sara.
- Scatto del jingle Quiz: scarto 0,000…0,014 s (non 0,0 esatto per Q1, Q3, Q4).

## Controlli sull'ultima versione (con sigla vera e compiti)
- `controllo_rapido.py`: **ESITO OK** (nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, titolo 4/4, −16,6 LUFS, picco −1,4 dBTP). Foglio dei fotogrammi guardato.
- Scatto jingle quiz: Q1 −0,012 · Q2 0,000 · Q3 −0,009 · Q4 −0,014 s (soglia 0,05).
- Fotogrammi 73406 = 2446,87 × 30. File da 305 MB. Video a pezzi da 90 MB con sha256 (anche del video intero).
- Non verificato di nuovo sull'ultima versione: avviso dei diritti dopo la sigla finale (non ricontrollato a vista), sottotitoli dei compiti (tempi proporzionali alle frasi), il controllo dell'agente separato non è stato rifatto sul video con compiti (solo sulla prima consegna).
