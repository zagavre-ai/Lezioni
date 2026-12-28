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

## Mappe inserite 27/12
Le mappe ritrovate dalla prof (PNG in `mappe/tecnologie/`, ramo `mappe-caputi-27-12`, **non modificati**) sono state ridisegnate in vettoriale con i colori BES (legenda in alto a destra, testo ≥ 34 px, stesse parole e stessa struttura della prof) e inserite nelle Parti già consegnate **alla fine del loro argomento, prima della pillola di ripasso**. Ogni mappa si costruisce riquadro per riquadro con la voce Kore (riquadro in giallo finché la voce parla) e alla fine resta ferma 3,6 s (+ dissolvenze). Voci generate dalla master (`vox/MAPPA_*.wav`), testi su `voci-<tag>`.

| Mappa | Parte | Minuto nel video nuovo | Durata scena | Durata voce | Titolo (domanda, scritto da noi con parole della prof) |
|---|---|---|---|---|---|
| 1 | Parte 1 | 10:22 | 71 s | 65 s | Che cos'è la filatura e quali sono i suoi cicli di lavorazione? |
| 2 | Parte 1 | 34:19 | 61 s | 55 s | Quali sono i filatoi, i finissaggi e le tipologie di filato? |
| — | Parte 1 | durata totale 56.3 → 58.5 min | | | |
| 3 | Parte 2 | 12:56 | 77 s | 71 s | Che cos'è la torsione e come si classificano i filati? |
| 4 | Parte 2 | 20:06 | 70 s | 64 s | Quali sono i filati fantasia e come si misura la titolazione? |
| 5 | Parte 2 | 47:11 | 83 s | 77 s | Come si controlla la qualità dei filati e come si garantisce la sicurezza sul lavoro? |
| — | Parte 2 | durata totale 53.2 → 57.0 min | | | |

**Come è stato montato.** Il docente non è stato ricodificato: le Parti consegnate sono tagliate ai fotogrammi chiave ai confini di scena e la scena mappa è inserita con copia dei flussi (video e audio originali invariati; solo l'audio è stato rimosso da capo con normalizzazione lineare a −16 LUFS per rientrare nelle norme). Tagli sempre fra due scene, mai dentro una frase del docente. Timeline, `.vtt` (cue delle mappe dal testo delle voci), scheda di pubblicazione rigenerati con i tempi nuovi.

**Controllo rapido (ESITO sul video finale):**
- Parte 1: OK (-16.1 LUFS, picco -2.1 dBTP, nessuna pausa muta oltre 2,5 s)
- Parte 2: OK (-16.0 LUFS, picco -2.2 dBTP, nessuna pausa muta oltre 2,5 s)
Foglio dei fotogrammi guardato per ogni Parte.

**PDF delle mappe:** `Mappe_Tecnologie_Lez3.pdf`, A4 orizzontale, vettoriale, copertina con «MAPPE», materia e titolo, nessun nome del docente.

**Refusi / anomalie / dubbi:** vedi l'appendice qui sotto (`RAPPORTO_MAPPE_27-12.md`). Le espansioni di sigle messe nelle voci per la regola «sigle spiegate» e non presenti nel materiale della prof sono segnalate là e già scritte alla master.

**Non verificato:** ascolto delle voci (pronuncia dei nomi stranieri); confronto «al millesimo» delle mappe da una sessione diversa; i sottotitoli delle mappe sono costruiti dal testo delle voci e non da ASR sul video finale; la dispensa A4 non è stata cambiata (non contiene le mappe, che sono nel PDF a parte); spiegone e mappa finale della lezione non rifatti (nessun ordine in tal senso).

## Compiti (28/12)
In fondo alla Parte 2, dopo la sigla finale con l'avviso dei diritti: intro «Compiti» di 3,5 s con jingle, poi le 5 domande della prof (parole esatte di `compiti.json`) lette dalla voce Kore (una sola voce `COMPITI`, generata dalla master) una alla volta con il bordo giallo, tempi presi dalla trascrizione della voce (copertura 0,989); chiude la riga «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti». Titolo di `compiti.json`: «Filatura» (tolto «Lezione 3»). Timeline (COMPITI_INTRO, COMPITI), `.vtt` (cue dai testi) e scheda rifatti. La Parte 2 dura ora 58,2 min (compiti compresi). Il testo della voce non è stato riascoltato da me.
**Parte 1:** è la stessa della consegna precedente con le sole mappe aggiunte (video in questa cartella). Segnalazioni della lez02/04 sul PDF mappe non valgono qui.

## Correzioni 28/12 (controllo B · BLOCCANTI)
Il video non è stato ricodificato: ricomposti i pezzi, sha256 dei video interi uguali a `SHA256_interi.txt` (P1 1cd0e3de…, P2 904751f8…). Correzione solo di metadati.
- **Soste Q1–Q5 (P1) e Q6–Q10, VF (P2) sbagliate** — FATTO. Tempi giusti in `soste_moda-tecnologie-III-lez03-p1.json` e `-p2.json` (radice del ramo) = inizio della scheda quiz/verifica nel video finale + 1,8 s. Ogni tempo verificato con un fotogramma ffmpeg: a quel secondo c'è la scheda blu «QUIZ» (o «Verifica finale», 18 domande) col titolo dell'argomento giusto, 11 su 11.
  - P1: Q1 714,467 · Q2 1352,2 · Q3 2141,867 · Q4 2750,6 · Q5 3500,933
  - P2: Q6 879,933 · Q7 1307,2 · Q8 1981,466 · Q9 2945,233 · Q10 3291,133 · VF 3403,8
- **Durata pagina ≠ video** — video finale P1 = 3511,233 s (58,5 min), P2 = 3494,067 s (58,2 min). Pagina vecchia: P1 3379 s (−131,9 s), P2 3182 s (−311,6 s; CFG.final = null). Non toccata la pagina: la aggiorna la master con i file `_v3`.
- **timeline e scheda `_v3`** — FATTO: `timeline_Parte1_v3.json`, `timeline_Parte2_v3.json`, `scheda_pubblicazione_Parte1_v3.json`, `scheda_pubblicazione_Parte2_v3.json`, con durata esatta del video finale, `soste_s` e blocco `final` (file, durata, sha256). I tempi delle schede erano già giusti nella v2; la scheda v2 aveva la durata arrotondata.
- Rapporto v2 («nessuna mappa», «nessun Compiti», 54:05) non allineato: vale il rapporto mappe 27/12 (5 mappe, Compiti in P2). NON riscritto il testo sopra.
- Non fatto: dubbi MIGLIORIA (scritte mappe, card «9;», apertura approfondimento 57:06).
