# RAPPORTO · Tecnologie dei materiali e dei processi produttivi e organizzativi della moda · «Filatura»

**STATO: CONSEGNA v2 COMPLETA (15/12).** Arrivate tutte le 26 voci Kore e le 10 immagini, tutto montato. Rispetto alla v1 cambia **solo la Parte 2**: la scheda «Verifica finale» ora ha la voce VERIFICA_INTRO (11,8 s, la trascrizione della master dà somiglianza 0,786: «Verifica finale. 18 domande. Per superarla serve almeno l'80% di risposte giuste.», parole giuste, solo numeri in cifre); la pausa di 3,1 s è sparita. La Parte 1 è identica alla v1 (stesso sha256, non ricaricata). Anche il picco audio della Parte 2 è stato abbassato: un colpo secco della voce della prof a 837 s (≈13:57) faceva sbordare l'AAC (−0,3 dBTP); con un limitatore il picco è −3,7 dBTP e il volume −16,9 LUFS (entro ±1).

Voci non riascoltate da me (nomi stranieri Open End, self-acting, ring): fa fede `vox/controllo_voci.json` della master (somiglianza 0,81–1,00, bordo finale 0,0); la master ascolta.
Immagini: 10 su 10 (1376×768, acquerelli, risoluzione generata dalla master). L'approfondimento di A4 (La torsione) non ha immagine perché `immagini.json` non la prevede: schede a testo.

## Struttura (2 Parti, ~56 + 52 min)
- Parte 1: sigla, copertina con voce di benvenuto, introduzione della prof (40 s, tagliata solo di pause), argomenti 1–5.
- Parte 2: sigla, spiegone della Parte 1 (voce Kore), argomenti 6–10, glossario, ripasso finale, verifica di sbarramento (18 domande dell'Excel), sigla finale con avviso dei diritti.
- Ogni argomento: titolo con jingle, prof nel tondo ripulito con fascia gialla, approfondimento animato, pillola di ripasso, quiz da 5 domande (scatto a +0,5 s).
- **Nessun «Compiti»**: la lezione 3 non ha compiti (come da avvio), quindi nessun `compiti.json` e nessuna intro Compiti.
- **Nessuna mappa**: la prof non ha mappe in questa lezione, niente mappe inventate, niente PDF mappe; ogni argomento chiude con pillola + quiz.

## Misure (versione consegnata)
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | 56,32 min (3379,33 s) | 53,15 min (3189,23 s) |
| Fotogrammi | 101380 = durata × 30 | 95677 = durata × 30 |
| Peso | 214 MB | 231 MB |
| LUFS / picco | −16,0 / −2,3 dBTP | −16,9 / −3,7 dBTP |
| Formato | 1920×1080 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica | idem |
| Timbro voce prof (HF>4 kHz / LF>100 Hz) | −17,8 dB (originale −18,0; ammesso −9…−20) | −19,0 dB |
| Scatto quiz | 5/5 entro 0,015 s (misura a 8 kHz) | 5/5 |
| controllo_rapido | ESITO OK | ESITO OK |
- Fogli dei fotogrammi consegnati e guardati. Ispezione §11 leggera fatta da un agente separato: nessun difetto bloccante. Non bloccanti: pausa 3,1 s sopra; nella dispensa le schede blu 16:9 stanno in A4 con fasce bianche (fedele al video); in Parte 2 a 16:34 una card della prof dice «comprende le seguenti formule:» e resta sospesa, come nella sua frase (non toccata).

## Tagli e pause (proposta, decide Sara)
- Applicato soltanto: pause oltre 1,2 s dopo fine frase accorciate a 0,6 s; oltre 2,5 s a 1,0 s; tagli solo nel silenzio, agganciati alla griglia di 1/30 s. 43 tagli, circa 40 s in totale. Labbra e voce restano in sincrono (stessa traccia video-audio, nessuno stiramento).
- Nessun altro taglio. **Proposta:** non tagliare le riprese «ripeto…» della prof (sono parole sue); se si vuole accorciare, i candidati sono le riletture del PDF a voce nei minuti 12–13 e 31–33 (Parte 1).
- Tabella con fine di ogni pezzo (minuto, ultime parole, frase finita sì/no): **non compilata**; i pezzi sono tagliati sui confini di frase della trascrizione automatica, non riascoltati uno per uno.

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
- Trascrizione, numeri, bordi e pronuncia delle voci Kore: solo tramite `controllo_voci.json` della master, non riascoltate qui.
- Controllo §11 fatto da un agente separato solo su foglio, json e file di consegna: non ha rivisto il video, né timbro, sincrono e tagli, né la copertina di benvenuto e la sigla finale (non sul foglio).
- Dispensa: 72 pagine per Parte, stati finali delle slide con testo invisibile; **senza tondo della prof**; copertina = copertina delle slide (con anche la riga «Tecnico Sistema Moda · terzo anno»); il piè di pagina è nell'immagine, quindi coincide col video.
- Sincrono labbra-voce: per costruzione (stessa traccia, tagli sulla griglia di 1/30 s), non misurato con uno strumento.
- Pronuncia dei nomi stranieri (Open End, self-acting, ring): solo nelle voci già arrivate.


## v2: cosa è stato ricontrollato
- Parte 2: controllo_rapido ESITO OK (nessuna pausa muta, −16,9 LUFS, −3,7 dBTP), fotogrammi 95677 = 3189,23 s × 30, scatto dei quiz Q6–Q10 entro 0,015 s. Sottotitoli, timeline e scheda di pubblicazione della Parte 2 rigenerati sul video finale; dispensa della Parte 2 rigenerata.
- Il controllo separato §11 è quello della v1 (leggero, su fogli e file); sulla v2 non è stato ripetuto da un agente separato: cambia una sola scheda.
- Voce VERIFICA_INTRO non riascoltata.
