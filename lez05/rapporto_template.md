# RAPPORTO DI REVISIONE · Origine animale (Scienza e cultura dell’alimentazione, III-IV Alberghiero)

Tag: `alb-alimentazione-III-IV-lez05` · Docente: Prof.ssa Piera Caputi (regole Caputi) · Consegna: 28–29/12.

## 1. Cosa si consegna
| Parte | Durata (min) | Fotogrammi | Peso (MB) | LUFS | Picco (dBTP) | Pause mute > 2,5 s | Controllo rapido |
|---|---|---|---|---|---|---|---|
{{TABELLA_PARTI}}

- Video 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica finale per Parte. Fotogrammi = durata × 30. Il picco è misurato sul file finale già in AAC.
- **Divisione in due Parti** dopo l’argomento «Conservazione, salumi e carne processata» (la lezione dura circa 101 minuti). Parte 1 = introduzione, carne, classificazione, conservazione (circa 55 min); Parte 2 = spiegone, valore nutrizionale e sostenibilità, prodotti ittici, molluschi e crostacei, glossario, ripasso finale, mappe, verifica, sigla finale, compiti (circa 46 min). **La Parte 2 è sotto i 50 minuti**: non si allunga (CLAUDE.md §3.6); se la master preferisce Parte 1 più corta, l’argomento 3 si può spostare in Parte 2 (la Parte 2 supererebbe i 65 minuti, quindi la divisione attuale resta la più equilibrata).
- Dispensa A4 orizzontale con strato di testo invisibile (OCR sui fotogrammi del video finale), PDF delle mappe con copertina «MAPPE», sottotitoli `.vtt` (spenti all’avvio, fatti sul video finale), `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json`, `quiz_argomenti.json`, `verifica.json`, `compiti.json`, `tabella_tagli.json`, foglio dei fotogrammi e json del controllo rapido.
- Il peso della Parte 1 (circa 394 MB) è vicino al limite: per restare sotto i 400 MB i pezzi «approfondimento animato» sono codificati a CRF 22 e con uno zoom lento (il resto a CRF 19).

## 2. Da sapere subito (cosa NON è a posto o non è verificato)
1. **Quattro acquerelli in più chiesti alla master** (`IMG_NUTRIENTI_CARNE`, `IMG_CARNE_PROCESSATA`, `IMG_RISCHI_ITTICI`, `IMG_CONSERVAZIONE_PESCE`). Se non sono arrivati prima della consegna, i quattro approfondimenti relativi usano acquerelli già presenti in altri pezzi (`IMG_SALUMI`, `IMG_COPERTINA`, `IMG_PESCE_FRESCO`) e l’immagine corrisponde all’argomento in modo più generico. Quando arrivano ricostruisco solo quei quattro pezzi.
2. **Pronunce non ascoltate** (nessun ascolto umano possibile in questa chat): SEUROP, Anisakis, Salmonella, würstel, IARC, FAO, Omega-3. Le voci sono confrontate con la trascrizione dalla master (`controllo_voci.json`), ma la pronuncia va ascoltata dalla master.
3. **Quiz scritti da noi** (30 domande, 5 per argomento, 3 risposte sbagliate ciascuna) solo con il testo del PDF della prof: vanno approvati dalla master (`quiz_argomenti.json`). I quiz mostrano solo la scheda, mai le risposte.
4. **Verifica di sbarramento**: 10 domande dal test Excel della prof (parole sue). Ogni domanda mostra la risposta giusta e le **prime 3 delle 5 risposte sbagliate** dell’Excel (le altre 2 non entrano nella scheda). Soglia 80% (8 su 10). `verifica.json` ha anche le 6 risposte originali (`tutte`).
5. **Titoli delle mappe 1 e 3**: la prof non ha scritto la domanda come titolo. Domande scritte con parole sue e dichiarate qui (CLAUDE.md §6): «Com’è fatta la carne e che cosa succede dopo la macellazione?» (mappa 1), «Come si conservano e si trasformano la carne e i salumi?» (mappa 3). Stessa cosa per le mappe 2, 4 e 5 («Come si classifica la carne?», «Quali sono rischi, tracciabilità e freschezza dei prodotti ittici?», «Qual è il valore nutrizionale e quale l’impatto ambientale di carne e pesce?»). La mappa 5 copre anche l’argomento 4 (valore nutrizionale), che non ha una mappa propria.
6. **Nessuna «mappa finale unica»**: la prof non ha fatto una mappa unica di lezione, quindi nel finale si vedono le sue cinque mappe una dopo l’altra (4 s ciascuna), senza inventarne una nuova.
7. **Pagine**: alcuni pezzi hanno più schede ma un solo numero di pagina (spiegone, glossario, ripasso finale, compiti, schede quiz): nella dispensa le loro schede ripetono lo stesso «Pagina N» del video. I quiz e la verifica hanno una scheda sola per pagina (domande diverse nel video).
8. **Accensione delle card**: le card sono le frasi del PDF della prof agganciate alla voce con un allineamento automatico; il bordo giallo non sempre cade entro ±1 s dall’inizio della frase (vedi `controllo_10punti.md`).
9. **Immagini del PDF della prof piccole**: «muscolo» (301×592), «macello» (875×192) e «tagli» (1112×686) sono state ingrandite con Lanczos (×4, ×3, ×2) più nitidezza leggera, senza cambiare il disegno. L’ingrandimento non crea dettagli nuovi: sono le immagini più deboli del video. Il disegno dei tagli ha una filigrana originale della prof.
10. **Livello audio**: le voci della prof, nella registrazione originale, hanno picchi veri oltre 0 dBFS; per tenere il picco sotto −1 dBTP il limitatore le ha schiacciate: il volume è −16,3/−16,6 LUFS (entro ±1) e il timbro resta tra −13 e −19 dB (tabella 6).
11. **Pause tra una frase e l’altra** della prof: accorciate come da regola Caputi (oltre 1,2 s → 0,6 s). Il risparmio totale è piccolo (circa 14 s).

## 3. Anomalie trovate nel materiale della prof (non toccate, solo segnalate)
- Intestazione del PDF: «Scienze e cultura dell’alimentazione» invece di «Scienza e cultura dell’alimentazione» (usata sempre la forma giusta nelle nostre schede).
- «delbotulino» (r. circa 349): refuso, nelle nostre slide scritto «del botulismo».
- «Mediterraneo,.» (punteggiatura doppia), «specie locali eccessive» (forse «eccedentarie»; scritto come nel PDF), alcune frasi poco chiare alle righe 349–353.
- Molluschi: il PDF dice che «devono essere venduti vivi» per gasteropodi e lamellibranchi e che i cefalopodi «possono essere venduti morti»: riportato così.
- «Esistono 12 zone» FAO ma ne sono elencate 9: riportato come dice la prof.
- «cappone … 3-4 anni» nel PDF sembra voler dire mesi: riportato come dice lei.
- 15.400 litri d’acqua per 1 kg di «carne di vitello»: numero riportato come dice lei; il test Excel lo conferma.
- Raccomandazione sale «circa 9 grammi al giorno»: riportata come detto.
- Frollatura dei bovini 10–15 giorni: riportata come detto.
- Sigle non spiegate nel PDF (DOP, IGP, PP, UA…): nelle voci e sulle schede sono spiegate dove compaiono (C.U.D., R.M., FAO, IARC, SEUROP). Nelle slide della prof compaiono con le sue parole.
- Refusi corretti nelle nostre slide: accenti e maiuscole dei nomi propri (Anisakis, Salmonella, SEUROP, Buonpescato italiano) e nomi scientifici.

## 4. Tagli della prof: inizio e fine di ogni pezzo (tutti su frase intera)
| Pezzo | Inizio (min) | Fine (min) | Prime parole | Ultime parole | Frase finita |
|---|---|---|---|---|---|
{{TABELLA_TAGLI}}

I pezzi della prof sono 14 (D0–D6b) e finiscono tutti su una frase intera. L’audio dei pezzi è scelto tra le pause. Le parole non sono cambiate: tolti solo i riempitivi («ehm», «um») e un frammento a vuoto («Adesso ehm», 2,2 s a 62:46).
**Tagli proposti per Sara**: nessuna parte della prof è stata tagliata oltre ai riempitivi; i passaggi che potrebbero essere accorciati (introduzione sul consumo di carne nella storia, circa 3 minuti) sono lasciati interi. Decide Sara.

## 5. Immagini e fonti
- Acquerelli (12 + 4): generati dalla master con `immagini.json`, stile figurino, mai tagliati.
- Immagini della prof (dal suo PDF): muscolo, macello, SEUROP, tagli (vedi punto 9 della sezione 2).
- Nessuna foto di persone reali; nessuna immagine presa dal web.

## 6. Voce della prof: controllo del timbro (rapporto tra acuti > 4 kHz e voce > 100 Hz, in dB, sull’originale e nel video finale)
| Pezzo | Originale | Finale |
|---|---|---|
{{TABELLA_TIMBRO}}

Tutti i pezzi sono tra −9 e −20 dB (limiti della regola); la differenza tra originale e finale è al massimo 0,9 dB.

## 7. Cosa è stato verificato e cosa NO
**Verificato (con misure):** formato, fotogrammi, peso, volume e picco del file finale (controllo rapido, ESITO OK per entrambe le Parti), pause mute > 2,5 s (nessuna), scatto del jingle del quiz a +0,5 s con scarto +0,002 s (tutti i quiz), pagine in piè di pagina (solo materia e «Pagina N»), schede scure a tutto schermo, nome del docente solo nella fascia gialla, foglio dei fotogrammi guardato, fine dei pezzi della prof su frase intera (tabella 4), timbro (tabella 6), mappe con legenda BES costruite ramo per ramo con voce Kore.
**Non verificato (o solo in parte):** pronuncia delle voci con nomi stranieri (nessun ascolto umano); sincronia delle labbra misurata a 0,04 s (i pezzi della prof sono estratti dal video originale e l’audio resta agganciato al video; non ho rifatto una misura numerica del sincrono); bordo giallo delle card entro ±1 s su tutte le frasi (misurato a campione, vedi `controllo_10punti.md`); nessun fermo immagine di 1 s del docente (il tondo è un video continuo; non misurato fotogramma per fotogramma); sottotitoli: testo della prof da trascrizione automatica corretta con le parole del PDF (può avere piccoli errori); dispensa: testo invisibile da OCR (può avere piccoli errori, il testo visibile è identico al video).
