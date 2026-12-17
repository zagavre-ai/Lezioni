# Rapporto di revisione · Prodotti ittici (alb-cucina-III-IV-lez02)
Materia (come nel PDF): «Laboratorio dei servizi enogastronomici · Settore Cucina». L'avvio della master dice «Laboratori»: **da confermare**.

## Consegna
- Parte 1: 36,15 min, 65069 fotogrammi (=durata×30), 182 MB. Parte 2: 42,19 min, 223 MB. Entrambe 1920×1080, 30 fps, x264, AAC 192k 48 kHz.
- Video a pezzi da 90 MB (`.parte_00…`): si ricompongono con `cat`. sha256 in `SHA256SUMS.txt` (anche del file intero).
- `.vtt`, timeline e schede di pubblicazione (rigenerate sul video finale), quiz, `verifica.json`, dispense PDF con testo invisibile, fogli dei fotogrammi e json del controllo rapido.

## Misure
- `controllo_rapido.py`: **ESITO OK** su entrambe le Parti. LUFS −16,5; picco −2,4 (P1) e −1,7 (P2); nessuna pausa muta; nessun nome del docente nel piè di pagina; nessuna fascia sulle schede; nessuna schermata uguale oltre 3 min.
- Fogli dei fotogrammi guardati: piè di pagina solo materia e «Pagina N», schede blu a tutto schermo, tondo con fascia gialla, card intere (max 3).
- Scatto `quiz.wav` rispetto a +0,5 s: P1 Q1–Q4 −0,019/+0,015/+0,002/−0,001 s; P2 Q5–Q9 −0,001/+0,002/+0,002/−0,005/+0,005 s (scarto entro 0,02 s; la regola chiede 0,0 s).
- Timbro (>4 kHz rispetto a >100 Hz): T1 originale −9,3 / pulito −9,4 dB; T5 originale −10,0 / pulito −10,2 dB. Misurato solo su questi due pezzi.
- Pause della docente oltre 1,2 s accorciate solo tra due frasi: 15 tagli, circa 16 s in tutto.
- Introduzione della docente: 1:27 (max 3 min).
- Revisione separata (agente leggero, sul foglio e sui json): nessun difetto bloccante; ha segnalato l'assenza dei compiti (la lezione non ne ha) e lo spiegone con una sola schermata campionata.

## Fine dei pezzi della docente (tutti su frase finita)
| Parte | Pezzo | Minuto fine | Ultime parole | Frase finita |
|---|---|---|---|---|
| 1 | Introduzione | 1:27 | Quindi iniziamo con la descrizione inerente al pesce. | sì |
| 1 | T1 | 7:05 | un corpo più lungo e schiacciato sul dorso. | sì |
| 1 | T2 | 19:13 | Può comunque essere recuperato, diciamo, dagli allevamenti. | sì |
| 1 | T3 | 26:42 | Favignana, quella di Cabras e quella di Orbetello. | sì |
| 1 | T4 | 34:54 | acqua salata, ai crostacei ma anche ai molluschi. | sì |
| 2 | T5 | 9:26 | specie stagionali al quale appunto possiamo fare riferimento. | sì |
| 2 | T6 | 15:02 | invece fare riferimento al prodotto surgelato e basta. | sì |
| 2 | T7 | 25:17 | una molta molta attenzione per la loro pulizia. | sì |
| 2 | T8 | 33:18 | preparazione che possiamo attuare sui diversi prodotti ittici. | sì |
| 2 | T9 | 39:42 | che possiamo realizzare durante diciamo i nostri lavori. | sì |
(Orari esatti dei pezzi in `timeline_ParteN.json`.)

## Struttura
Parte 1: sigla, copertina, introduzione della docente, argomenti, poi per ogni argomento 1–4: titolo, docente, approfondimento animato, ripasso, quiz da 5 domande.
Parte 2: sigla, spiegone della Parte 1, argomenti, argomenti 5–9 come sopra, glossario, ripasso finale, verifica di sbarramento (10 domande, 80%), sigla finale con diritti.
**Compiti: assenti**, perché la lezione non ne ha (come da avvio). **Mappe: assenti**, il PDF non ne ha; nessuna inventata.

## Da decidere (master/Sara)
1. **Parti sotto i 50 min** (36 e 42): il totale è circa 79 min, quindi la divisione è obbligatoria, ma nessuna Parte arriva a 50. Nulla è stato allungato.
2. Nome esatto della materia («Laboratorio» o «Laboratori»).
3. Sigla FAO: nella grafica ho scritto l'estensione «Organizzazione delle Nazioni Unite per l'alimentazione», che **non è nel PDF**. Da approvare o togliere.
4. Tagli proposti nei pezzi della docente: nessuno effettuato né proposto.
5. Spiegone: scelta di immagini approssimativa.

## Anomalie nel materiale della docente (non corrette)
- «gransoporo» (probabilmente «granciporo»): lasciato come nel PDF.
- Paragrafi sulla stagionalità ripetuti a p. 14 e p. 16–17; «Per la preparazione delle code degli scampi» doppio a p. 33/34.
- La docente dice «4-8 filetti», la risposta del quiz vecchio dice «Quattro filetti».
- Il PDF scrive «Laboratorio» al singolare.

## Cose NON verificate o limiti
- Sincronia labbra/voce a 0,04 s **non misurata**: garantita solo dal montaggio con tagli esatti a fotogramma e campione (il tentativo di misura era troppo rumoroso, ±3 fotogrammi).
- Timbro misurato solo su T1 e T5, non su ogni Parte.
- Card oltre 60 s (non bloccante): 4 (P1 29:39 circa 62 s; P2 T5 76 s e 63 s, T6 75 s).
- Tondo piccolo (circa 118 px) perché la sorgente è a bassa risoluzione (59 px).
- Nella dispensa il numero di pagina del PDF non coincide con «Pagina N» del video (il video conta solo le slide bianche).
- Nessun inserto Kore oltre a un approfondimento per argomento. Nessuna immagine da Wikimedia usata; acquerelli della master.
- Il revisore separato non ha verificato audio, mappe, verifica e sigla finale.
- Sottotitoli: errori del riconoscimento corretti con il vocabolario del PDF; numeri come nel testo della voce.
