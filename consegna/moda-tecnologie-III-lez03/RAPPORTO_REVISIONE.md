# RAPPORTO · Tecnologie dei materiali e dei processi produttivi e organizzativi della moda · «Filatura»

**STATO: CONSEGNA PARZIALE (12/12).** Montaggio completo di entrambe le Parti, ma **19 voci Kore su 26 non sono ancora arrivate** (quota master finita): nelle schede che le aspettano la voce è un silenzio di durata stimata. Per questo i controlli «pause mute» del controllo rapido dicono DA CORREGGERE (le pause mute sono tutte schede senza voce: 6 nella Parte 1, 13 nella Parte 2). Appena le voci sono sul ramo `voci-moda-tecnologie-III-lez03` rifaccio le sole schede interessate, rimonto, ricodifico, rilancio i controlli e consegno i video. **I video NON sono su questo ramo finché le voci mancano** (evito di caricare due volte 430 MB); lo stato resta IN_REVISIONE.

Voci presenti e già montate: INTRO_BENVENUTO, QUIZ_INTRO, A1/A3/A4/A5/A6_PILLOLA. Mancano: VERIFICA_INTRO, A1–A10_APPROF, A2/A7/A8/A9/A10_PILLOLA, SPIEGONE_P2, GLOSSARIO, RIPASSO_FINALE. Immagini: tutte e 10 usate (1376×768, acquerelli; sono la risoluzione generata dalla master). L'approfondimento di A4 (La torsione) non ha immagine perché `immagini.json` non la prevede: schede a testo, da decidere con la master se ne vuole una.

## Struttura (2 Parti, ~56 + 52 min)
- Parte 1: sigla, copertina con voce di benvenuto, introduzione della prof (40 s, tagliata solo di pause), argomenti 1–5.
- Parte 2: sigla, spiegone della Parte 1 (voce Kore), argomenti 6–10, glossario, ripasso finale, verifica di sbarramento (18 domande dell'Excel), sigla finale con avviso dei diritti.
- Ogni argomento: titolo con jingle, prof nel tondo ripulito con fascia gialla, approfondimento animato, pillola di ripasso, quiz da 5 domande (scatto a +0,5 s).
- **Nessun «Compiti»**: la lezione 3 non ha compiti (come da avvio), quindi nessun `compiti.json` e nessuna intro Compiti.
- **Nessuna mappa**: la prof non ha mappe in questa lezione, niente mappe inventate, niente PDF mappe; ogni argomento chiude con pillola + quiz.

## Misure (versione con segnaposto)
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | 56,14 min | 51,93 min |
| Peso | 209 MB | 211 MB |
| LUFS | −15,9 | −16,0 |
| Picco | −0,3 dBTP (**fuori**: nel rimontaggio uso limite −3 prima della codifica) | −0,5 dBTP (idem) |
| Formato | 1920×1080 30 fps | idem |
| Timbro voce prof (HF>4 kHz / LF>100 Hz) | −17,8 dB | −19,0 dB (originale −18,0; ammesso −9…−20) |
| Scatto quiz | scarto −0,015 s (misura a 8 kHz), 5/5 OK | 5/5 OK |
- Controllo rapido: nome del docente nel piè di pagina 0; schede con fasce 0; schermate ferme oltre 3 min 0; titolo in copertina letto. Fogli dei fotogrammi guardati: sfondo bianco, schede blu a tutto schermo, tondo con fascia gialla, colonna destra con parole chiave, piè di pagina solo materia e «Pagina N».

## Tagli e pause (proposta, decide Sara)
- Applicato soltanto: pause oltre 1,2 s dopo fine frase accorciate a 0,6 s; oltre 2,5 s a 1,0 s; tagli solo nel silenzio, agganciati alla griglia di 1/30 s. 43 tagli, circa 40 s in totale. Labbra e voce restano in sincrono (stessa traccia video-audio, nessuno stiramento).
- Nessun altro taglio. **Proposta:** non tagliare le riprese «ripeto…» della prof (sono parole sue); se si vuole accorciare, i candidati sono le riletture del PDF a voce nei minuti 12–13 e 31–33 (Parte 1).
- Tabella con fine di ogni pezzo (minuto, ultime parole, frase finita sì/no): non ancora compilata; la compilo nella riconsegna con le voci.

## Scelte di fedeltà
- Il testo delle card sono le frasi del PDF della prof, allineate alla sua voce (la trascrizione automatica ha troppi errori). Dove la trascrizione non permette l'aggancio (72 frasi su 318) la card compare alla frase vicina: possibili scarti di qualche secondo, da guardare nei 10 punti di controllo.
- Sigle rispiegate: UA/CE/Ne/LART come nel testo delle voci.
- Sottotitoli `.vtt`: generati dalle card (testo del materiale della prof) agganciate ai tempi del video finale; il programma standard non girava qui. Introduzione della prof (40 s) senza sottotitoli.

## Anomalie nel materiale della prof (non toccate, riportate come lei le dice)
1. PDF: «como nei filati corespun», «A partir dagli anni '60», «1 torsione / 1 resistenza» (cifra 1 al posto di una/un): **corretti nelle nostre card** (come, A partire, una/un).
2. «motore» per Open End (probabile «rotore»); «anelle o boccole»: riportati come li dice.
3. Denari: «matassa di 450 m, 1 denaro = 0,05 g»: come dice lei, nessun calcolo.
4. «dir. CE/42/2006» (forma usuale 2006/42/CE); «CEE/73/23 e CEE/93/68»; «U%9 / U%14»: come scritto.
5. Excel: la domanda sugli estintori ad acqua dà un motivo (motori elettrici) che non è nel PDF; l'Excel ha 18 domande (non 32 come nel vecchio PIANO.md).
6. Voce: lapsus a circa 3595 s («Scusatemi, non può avvenire direttamente dal diametro»); passo poco chiaro «dal dando o dal cotone» a circa 882 s (A2).
7. Quiz: schema di `quiz_argomenti.json` ripreso da `kit/inglese/quiz_argomenti_lez01.json` (`Qn: {title, items:[{p,a,w,ref}]}`); la verifica usa lo stesso schema, soglia 0,8.

## Cosa NON è stato verificato
- Voci mancanti (19): nessun controllo di trascrizione, numeri, bordi (<0,03) e pronuncia, tranne le 7 arrivate (controllo della master `controllo_voci.json`).
- Controllo finale da agente separato (§11): **da fare sulla riconsegna**, non su questa versione con segnaposto.
- Dispensa: stati finali delle slide con testo invisibile; **senza tondo della prof** (non è nell'immagine della slide); copertina = copertina delle slide (contiene anche la riga «Tecnico Sistema Moda · terzo anno»); le pagine con voci mancanti si rifanno.
- Pronuncia dei nomi stranieri (Open End, self-acting, ring): solo nelle voci già arrivate.
