# RAPPORTO DI REVISIONE · Scienza e cultura dell’alimentazione · «Conservazione e cottura» (lezione 13) · Prof.ssa Caputi

Tag: `alb-alimentazione-III-IV-lez13`. Chat di produzione. Modello: «Gonna».

## 1. Esito dei controlli (misure)

| Misura | Parte 1 | Parte 2 |
|---|---|---|
| `controllo_rapido.py` | **OK** | **OK** |
| Durata | 48.51 min | 42.8 min |
| Formato | 1920x1080 30/1 | 1920x1080 30/1 |
| Fotogrammi | 87311 | 77033 |
| Peso | 200 MB | 254 MB |
| Volume (LUFS) | -16.6 | -16.2 |
| Picco vero (dBTP) | -3.5 | -2.0 |
| Pause mute oltre 2,5 s | 0 | 0 |
| Nome del docente nel piè di pagina | nessuno | nessuno |
| Schede con fasce | nessuna | nessuna |
| Schermate ferme oltre 3 min | nessuna | nessuna |

Il foglio dei fotogrammi di ogni Parte è stato aperto e guardato. Codifica: x264 veryfast CRF 19, AAC 192k 48 kHz, 30 fps, una sola codifica per pezzo e unione senza ricodifica del video.

Scatto del jingle del quiz (`controllo_jingle.py`, atteso inizio scheda + 0,5 s, scarto accettato ±0,05 s):
```
Parte 1
Q1 atteso 1068.118 trovato 1068.110 scarto -0.008 OK
Q2 atteso 2524.851 trovato 2524.876 scarto +0.025 OK
Q3 atteso 2892.685 trovato 2892.699 scarto +0.014 OK
Parte 2
Q4 atteso 870.918 trovato 870.912 scarto -0.006 OK
Q5 atteso 1988.118 trovato 1988.104 scarto -0.014 OK
Q6 atteso 2261.885 trovato 2261.879 scarto -0.006 OK
```
Timbro della voce del docente (sopra 4 kHz meno sopra 100 Hz, 60 s del pezzo D1 contro lo stesso tratto dell’originale): originale −9,2 dB, pezzo −10,1 dB. Dentro il limite −9/−20 dB. Il filtro non cambia il timbro.

## 2. Struttura e durata
La lezione intera dura circa 91 minuti. Oltre i 65 minuti si divide a fine argomento: **Parte 1** = sigla, copertina, introduzione del docente, argomenti 1–3, chiusura. **Parte 2** = sigla, spiegone (ripasso animato della Parte 1), argomenti 4–6, glossario, ripasso finale, mappe finali, verifica di sbarramento, sigla finale con avviso diritti, intro «Compiti» e compiti letti dalla voce Kore. Con 91 minuti le due Parti restano sotto i 50 minuti (non ne vengono due da 50–60). Non ho allungato né inventato niente.

Ordine degli argomenti = ordine del docente. La mappa 3 (metodi chimici **e impatto nutrizionale**) è collocata dopo l’argomento 5 perché copre anche la cottura: l’argomento 3 si chiude con pillola e quiz.

## 3. Cosa ho deciso (da confermare)
- Quiz: una scheda blu «Quiz» per argomento nel video (jingle `quiz.wav` a +0,5 s) e le 5 domande in `quiz_argomenti.json`. Idem la verifica (scheda + `verifica_finale.json`). **Confermato dalla master.**
- I titoli delle 5 mappe sono domande **scritte da noi** (il docente non le ha): «Perché si conserva e cosa altera gli alimenti?», «Quali metodi fisici si usano per conservare?», «Come si conserva con la chimica e cosa cambia cuocendo?», «Perché si cuoce e come arriva il calore?», «Che cos’è la cucina molecolare?».
- Mappe ridisegnate in vettoriale con **le parole e le frecce del docente** (sigle come UHT, HPP, MAP, CAP, HTST restano come le scrive lei nella mappa: le spiega la voce Kore). Colori BES assegnati da noi (pesca centrale, paglierino titoli dei rami, celeste date e temperature, menta esempi, lilla conseguenze). La mappa finale (`MF`) mostra le 5 mappe in sequenza, ognuna ferma almeno 4 s; la voce MAPPA_FINALE è quella della master.
- Titolo della copertina: «Conservazione e cottura» (titolo della slide e del video del docente; il PDF dei compiti dice «Conservazione e cottura alimentare»).
- Il segmento «Ora torniamo dalla professoressa» (`RITORNO`) non è stato usato: gli approfondimenti stanno in fondo a ogni argomento e non interrompono la prof a metà.
- Dispensa A4 e PDF mappe: uno per Parte (`Dispensa_A4_ParteN.pdf`, `Mappe_A4_ParteN.pdf`; mappe 1–2 nella Parte 1, mappe 4, 3, 5 nella Parte 2). Pagine = fotogrammi del video (stessi numeri di pagina del piè di pagina), testo invisibile ottenuto con OCR (selezionabile, non perfetto). Nelle slide della prof il tondo compare vuoto nella dispensa.
- Sottotitoli `.vtt`: per i pezzi della prof dalla trascrizione automatica con correzioni minime (`chimicofisici`, `craudi`, `novantaC`…); per le voci Kore dal testo esatto. **Non ricontrollati parola per parola.**

## 4. Tabella dei tagli del docente (fine di ogni pezzo)
| Pezzo | Parte | Minuto video (fine) | Inizio (prime parole) | Fine (ultime parole) | Frase finita |
|---|---|---|---|---|---|
| D0 | 1 | 2:47 | I concetti che riguardano le proprietà | in modo naturale nel corso del tempo. | sì |
| D1 | 1 | 15:19 | Queste alterazioni da cosa derivano? Derivano | contemporaneamente va a garantire la sicurezza del prodotto. | sì |
| D2 | 1 | 37:53 | Nel momento in cui invece ci | periodo in acqua calda che arriva a novantaC. | sì |
| D3 | 1 | 45:40 | Per andare a rallentare o impedire | per appunto la produzione di yogurt e craudi. | sì |
| D4 | 2 | 12:16 | caratteristiche organolettiche dell'alimento stesso. | supera appunto i 4 punti, i 4 kJ. | sì |
| D5 | 2 | 29:23 | Una | a ingerirla per quello diciamo che viene tollerato. | sì |
| D6 | 2 | 35:04 | Un'altra situazione importantissima che si è | paese italiano e che oggi vengono ancora rispettati. | sì |

Inizio e fine di ogni pezzo cadono nel silenzio. Nei punti di attacco il livello nei primi/ultimi 0,1 s è tra −38 e −44 dB (rumore di fondo). Nessuna frase tagliata a metà. **Tagli proposti oltre alle pause (decide Sara): nessuno.**

Pause accorciate: 30 pause, 26,1 s in tutto (oltre 1,2 s tra due frasi → 0,6 s; oltre 2,5 s non di fine frase → circa 1 s).

## 5. Controllo di 12 card contro la trascrizione
| Card | Prime parole della card | Accensione (s nel video sorgente) | Inizio frase nel parlato (ASR) | Scarto s | Esito |
|---|---|---|---|---|---|
| 9 | La conservazione degli alimenti ha come | 231.8 |  | None | DA CONTROLLARE |
| 67 | I trattamenti termici si dividono in | 1290.5 |  | None | DA CONTROLLARE |
| 95 | In Italia, l'autorizzazione legislativa per la | 1860.7 | 1860.3 | 0.37 | OK (entro 1 s) |
| 124 | La cottura non è solo una | 2382.3 | 2378.4 | 3.81 | DA CONTROLLARE |
| 141 | Preserva aromi e qualità nutrizionali; | 2678.5 |  | None | DA CONTROLLARE |
| 165 | Il calore rompe i legami che | 3053.9 | 3053.2 | 0.61 | OK (entro 1 s) |
| 172 | Questa trasformazione migliora ulteriormente la digeribilità | 3180.4 | 3180.7 | -0.35 | OK (entro 1 s) |
| 182 | L'amido, invece, reagisce in modo diverso | 3394.8 | 3395.1 | -0.35 | OK (entro 1 s) |
| 195 | Questa reazione è innescata e accelerata | 3576.8 | 3577.2 | -0.35 | OK (entro 1 s) |
| 204 | La maggior parte delle vitamine è | 3711.8 |  | None | DA CONTROLLARE |
| 209 | Le vitamine idrosolubili generalmente risentono nella | 3774.8 |  | None | DA CONTROLLARE |
| 221 | L'obiettivo non è solo estetico, ma | 3971.0 |  | None | DA CONTROLLARE |

5 card su 12 hanno l’inizio della frase nel parlato entro ±1 s. Per le altre 7 la prima parola della card non si ritrova nella trascrizione (il docente parafrasa il PDF): **non verificate a orecchio**, da far guardare all’agente separato.

## 6. Anomalie nel materiale della docente (riportate come le dice lei)
- «Secondo le fonti» a inizio slide: frammento non collegato al testo.
- Pressione HPP scritta «5000–15.000 bar».
- Saccarosio: «5 kg» in una slide e «2 kg» in un’altra.
- CAP definito «Controlled Atmosphere Packaging» (in altro punto «atmosfera controllata»).
- Benzopirene: attribuzione dell’origine da controllare.
- A voce dice «120 °C», nel PDF «100–120 °C».
- Nella verifica Excel la domanda 8 ha due risposte sbagliate quasi uguali («Produrre conserve» e «Conserve»); le domande 8, 10 e 12 hanno «Nessuna delle risposte è corretta» tra le sbagliate.

Refusi corretti nelle nostre slide: fitofemoagglutinine → fitoemoagglutinine, caconina → chaconina, tecnologie a membrana → tecnologia a membrana, chimico fisici → chimico-fisici, «Cause fisico chimico» → fisico-chimiche, «Questa è caratterizza» → «Questa caratterizza», Shelf-life → shelf-life, Hurdle Technology → hurdle technology, una parentesi di troppo tolta, pH senza maiuscola. La master li ricontrolla.

## 7. Immagini
12 acquerelli della master. `IMG_FREDDO` aveva scritte inglesi («Reefer Truck», «Banco Frigo Supermercato», «Freezer Domestico»): le ho **ritagliate** (immagine più bassa). Meglio rigenerarla senza scritte. Foto del docente: nessuna usata oltre al tondo ripulito.

## 8. Voci Kore (controllo)
29 voci trascritte con il motore del kit e confrontate col testo: cifre coincidenti in tutte tranne ARGOMENTI (la trascrizione salta «Quattro: la cottura», ma il vuoto di 4 s fa pensare che la voce lo dica; **da ascoltare**). Bordi: negli ultimi 50 ms ampiezza < 0,03 (misura della master, `controllo_voci.json`). Somiglianza minima 0,829 (P3_PILLOLA) e 0,898–0,9 per M3 e M4: da ascoltare i punti dove la trascrizione salta parole.
**Durata degli approfondimenti** (voce): A1 37,6 s, A2 39,0 s, A4 39,3 s, A5 33,0 s, A5B 33,8 s, A6 35,1 s: **sotto i 40 s**; A2B 63,1 s: **sopra i 60 s**; A3 48,7 s ok. Non ho allungato con parole non del docente.
Nomi stranieri e latini (hurdle technology, shelf-life, spray drying, Cryovac, sous-vide, Maillard, UHT) da far ascoltare.

## 9. Controllo separato (agente non coinvolto nel montaggio)
Mappe, quiz, verifica e compiti sono stati controllati da un agente separato. Trovati: mappe 1, 2 e 3 con parole del docente tolte (frecce «→» sostituite da «:», parentesi e dettagli mancanti); mappa 2 con collegamento fuorviante. **Corretti**: le mappe sono state ridisegnate con tutte le parole e le frecce del docente (confronto visivo con l’originale), poi rigenerate nei pezzi video e nei PDF. Non ho rifatto un secondo controllo esterno dopo la correzione.
Altri rilievi dell’agente sui quiz: distrattori deboli in Q5.5 («I sali minerali»), Q1.5, Q6.3; nessun doppione; tutte le risposte coerenti con il riferimento.
Quiz: `quiz_argomenti.json` ha {"title","items":[{"p","a","w":[3],"ref"}]} per Q1–Q6.

## 10. NON verificato
- Sincronia labbra/voce misurata in numeri (il video del docente è montato con il suo audio nello stesso intervallo e nessuna modifica di velocità; non misurato).
- Dimensione in pixel dei testi delle mappe e delle card misurata (letto sul foglio e sui fotogrammi: card 40 px, mappe 34 px).
- Confronto parola per parola dei sottotitoli.
- Ascolto delle voci Kore e dei nomi stranieri.
- Controllo millesimale a 4× delle mappe (fatto a vista da un agente separato, non a pixel).
- Gli altri punti del §11 «da guardare» sono stati controllati sul foglio dei fotogrammi.

## 11. File
Video a pezzi da 90 MB con sha256, `.vtt`, `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json` (sul video finale), `quiz_argomenti.json`, `verifica_finale.json`, `compiti.json`, dispense e mappe PDF, foglio dei fotogrammi e json del controllo rapido, tabelle. Il video «video originale» del docente non è stato modificato.
