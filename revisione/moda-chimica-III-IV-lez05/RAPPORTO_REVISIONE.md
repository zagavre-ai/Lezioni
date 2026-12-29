# RAPPORTO_REVISIONE · Chimica applicata e nobilitazione dei materiali per i prodotti della moda · Fibre vegetali (Tecnico Sistema Moda III+IV)

Due Parti. Parte 1: 43,3 min (2596,7 s). Parte 2: 48,9 min (2935,7 s). 1920×1080, 30 fps, x264 CRF 19, AAC 192k 48 kHz. Peso: Parte 1 171 MB, Parte 2 220 MB. Il video va riassemblato con `cat Chimica_LezN_ParteN_1080p.mp4.part* > Chimica_LezN_ParteN_1080p.mp4` (sha256 nel file `.sha256`).

## Stato dei controlli (misurati)
| Controllo | Parte 1 | Parte 2 |
|---|---|---|
| controllo_rapido | **ESITO OK** | **DA CORREGGERE** solo per 6 pause mute di 2,6–3,1 s (non bloccanti, §12) |
| Volume | −16,1 LUFS, picco −1,5 dBTP | −16,1 LUFS, picco −1,2 dBTP |
| Piè di pagina / schede con fasce / schermate ferme >3 min | nessuno | nessuno |
| Scatto jingle quiz (controllo_jingle) | Q1 −0,023, Q2 +0,006, Q3 +0,002 s | Q4 +0,006, Q5 −0,001, Q6 +0,006, Q7 −0,011 s (tolleranza 0,05) |
| Timbro (HF>4 kHz / >100 Hz) | originale −15,4 dB, finale −18,0 dB (misurato su un campione) | idem |
| Voci segnaposto residue | nessuna | nessuna |

Pause mute Parte 2 (non bloccanti): 21:50 fine A5 (3,1 s), 24:00 e 24:15 schede quiz Q5 (2,6 s), 33:33 fine A6 (2,8 s), 44:27 fine Q7 (2,7 s), 47:46 intro Compiti (3,0 s). Non corrette per non rifare il montaggio; da sistemare come miglioria.

## Fine di ogni pezzo della prof (§2.2)
Le frasi sono individuate sulla trascrizione automatica (Parakeet): le ultime parole possono contenere errori di riconoscimento (es. «e l'aiuta», «fili grani», «Sun»), l'audio però è la voce originale della prof e termina sulla fine della frase.
Correzione fatta in revisione: il pezzo D5 finiva su una frase lasciata a metà («Nel momento in cui invece»); ora finisce a fine frase.

| Pezzo | Parte | Minuto di fine (video) | Ultime parole del docente | Frase finita |
|---|---|---|---|---|
| D0 | 1 | 1:08 | …sarà sempre inerente alle fibre di origine vegetale. | sì |
| D1 | 1 | 3:05 | …o anche processo microbiologico che viene chiamato macerazione. | sì |
| D2 | 1 | 23:14 | …a quella che è la canapa e l'aiuta. | sì |
| D3 | 1 | 40:27 | …è stata la canna utilizzata e il cotone. | sì |
| D4 | 2 | 12:45 | …colore appunto giallastro proprio appunto del Sun stesso. | sì |
| D5 | 2 | 21:14 | …la produzione di carta fine e fili grani. | sì |
| D6 | 2 | 33:03 | …la produzione di sacchi e di tellerie pesanti. | sì |
| D7 | 2 | 40:25 | …andare a commercializzare oppure di andare ad acquistare. | sì |

Tagli oltre le pause: **nessuno**. Sono state accorciate solo le pause della prof oltre 1,2 s a 0,6 s tra due frasi (inizio 0,30 s, coda 0,40 s). Nessun taglio da proporre a Sara.

## Difetti noti (da migliorie, non bloccanti a mio giudizio)
- Parte 2, spiegone (1:01) e schede «approfondimento» A4/A5/A6 (13:15, 21:25, 33:36): l'ultima card tocca il piè di pagina o esce in basso; nelle A5/A6 una frase della voce non è interamente visibile. Da ridisegnare con 3 card.
- Parte 1: le card delle slide della prof sono la trascrizione automatica, con correzioni di termini (dizionario) ma non rilette riga per riga: possono restare incespicamenti (es. «Nel momento in cui parliamo di…» spezzato in card brevi).
- Acquerelli 1376×768: sufficienti, non altissima risoluzione.
- Spiegone: solo righe di testo, senza immagini.
- Sottotitoli: tempi derivati dalla timeline (per le voci Kore proporzionali ai caratteri).
- Compiti: tempi proporzionali (non usato `COMPITI_tempi.json`).

## Scelte e anomalie del materiale (da ricontrollare)
- La prof parafrasa il PDF (solo 22% di corrispondenza esatta): le card seguono quello che dice, non il PDF.
- Refusi corretti nelle nostre grafiche: «SLino» → «Lino» (mappa); aggiunto «NaOH (soda caustica)» per rispiegare la sigla; maiuscole/accenti dei nomi con dizionario.
- Titoli delle mappe: la prof non ha la domanda come titolo, scritta da me con le sue parole: «Quali sono le fibre minori, da foglia, da frutto e da alghe?» (C), «Come si riconoscono le fibre vegetali?» (D) e analoghi per A e B.
- Quattro mappe del prof = quattro mappe separate (A origine/estrazione, B fibre da fusto, C fibre minori, D saggi). Nessuna mappa finale unica (la prof non l'ha fatta). Lino, canapa, juta non hanno mappa propria: chiudono con la pillola.
- Anomalie nel PDF: fluoroglucina sul lino greggio dà «rosa» in un punto e «incolore» in un altro (Q2_5 scritto secondo il testo del quiz); ramiè/canapa di Manila «rosso-arancio» nel PDF, «rossa» a voce; «prime capsule» (Q4_2); cocco «irregolari»; il PDF e il file xlsx non coincidono del tutto. Numeri riportati come li dice la prof.
- Quiz: 35 domande dal materiale della prof (approvati dalla master).

## Non verificato
- Confronto voce–testo di tutte le voci Kore: eseguito sulla trascrizione, ma il confronto automatico ha dato corrispondenza bassa su titoli brevi e quiz (numeri scritti in lettere) e non l'ho riletto uno per uno: **non è un OK**.
- Sincronia labbra/voce: non misurata con strumento (pezzi tagliati su audio e video insieme).
- Controllo con agente separato (§11): non eseguito.
- Dispensa A4 e PDF delle mappe: non prodotti in questa consegna.
- Controllo severo con tutti i 10 punti card/trascrizione: solo controllo rapido e foglio.
- Tempi: la consegna supera le 2 ore e mezza (attesa di voci/acquerelli e ricodifiche).

## Contenuto della consegna
Video a pezzi da 90 MB con sha256, `.vtt` sul video finale, `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json`, `compiti.json`, `quiz_argomenti.json`, foglio fotogrammi e json del controllo rapido, tabella fine pezzi.

## Aggiunta (13/12)
`verifica.json`: le 10 domande del test Excel della prof, parole identiche (solo spazi a capo uniti); `a` = risposta corretta, `w` = 5 risposte sbagliate; soglia 80%. Nel video le opzioni sono mostrate tutte e 6 con la giusta in posizione alternata.
Migliorie segnalate dalla master (video non rifatto): etichetta «Terzo compito» nei compiti; testo che esce dal fondo della scheda in glossario e verifica.

---
# Correzioni 28/12 (consegna `_v2`)
File: `Chimica_Lez5_Parte1_1080p_v2.mp4.part*` e `Chimica_Lez5_Parte2_1080p_v2.mp4.part*` (pezzi da 90 MB, sha256 nei `.sha256`). I file `_v1` (senza suffisso) sono stati tolti dall'albero (restano nella storia git). Durata, numero di fotogrammi (77895 / 88066), audio (copiato bit per bit dall'originale), timeline, scheda di pubblicazione e `.vtt` sono **identici** a prima: le soste della pagina restano giuste, `timeline_ParteN.json` e `scheda_pubblicazione_ParteN.json` non cambiano e non sono stati rigenerati (stessi tempi, verificato: durata contenitore 2596,656 s e 2935,677 s come prima). Pesi: Parte 1 179 MB, Parte 2 229 MB.

## Metodo (nessun rifacimento del montaggio)
Sono state ricodificate (x264 veryfast, CRF 19, stessi parametri) solo le scene toccate, a partire dai fotogrammi del video già consegnato; tutto il resto è copia dei pacchetti originali. I tagli cadono sui fotogrammi chiave dell'inizio e fine scena. Il video finale è stato rimontato con timestamp originali: controllo md5 di fotogrammi a campione fuori dalle scene toccate = identici all'originale; decodifica completa senza errori.

## 1) BLOCCANTE — risposte del quiz visibili nel video: **FATTO**
- Scene rifatte: tutte le schede quiz, tutte le domande: Parte 1 Q1, Q2, Q3 (5 domande ciascuna); Parte 2 Q4, Q5, Q6, Q7 (5 domande ciascuna). In ogni domanda, dal momento della rivelazione in poi (opzione verde con ✓, altre opzioni attenuate, riquadro della spiegazione) le opzioni tornano nello stato neutro, identico a quello prima della risposta: nessun ✓, nessun verde, nessuna spiegazione. Domanda, opzioni, titolo, piè di pagina e sfondo animato sono i fotogrammi originali; le dissolvenze di inizio/fine scena sono rispettate.
- Misura: nessun fotogramma con pixel verdi di «opzione corretta» in nessuna delle 7 schede (prima ≈ 2800 pixel in ogni fotogramma di rivelazione, ora 0) e controllo visivo a campione dei fogli.
- La **verifica di sbarramento** (Parte 2, 46:06) non aveva mai la rivelazione (10 domande, nessun verde): non toccata.
- Stessa durata e **stesso audio**: lo scatto del jingle quiz e le voci non sono stati toccati.
- ⚠️ **Da decidere alla master:** la voce Kore delle schede quiz dice ancora a voce «La risposta giusta: …» e legge la spiegazione (è nell'audio, che non va toccato per regola di questa correzione). Se anche la voce è un difetto, servono nuovi testi per `testi_voci.json` e nuove voci: segnalato, non fatto.

## 2) BLOCCANTE — acquerelli degli approfondimenti schiacciati (−33%): **FATTO**
- Scene A1–A7 (Parte 1: A1 fusto, A2 lino, A3 canapa; Parte 2: A4 juta, A5 ramiè, A6 foglia, A7 saggi). L'immagine nel riquadro bianco (660×560 px) è ora ridisegnata «contain»: larghezza 660, altezza 368 (rapporto 1,793 = quello dell'originale 1376×768 = 1,792), centrata, con margine bianco sopra e sotto, né stretch né taglio. Originali presi da `scambio/<tag>/img/` del ramo `voci-<tag>`.
- Misura del rapporto larghezza/altezza: scarto tra fotogramma e originale **0,1%** (sotto il 3% richiesto) in tutte e 7; scarto medio assoluto di pixel contro la resa «contain» attesa 0,5–0,9 livelli su 255, contro 7–19 con la resa schiacciata. Controllo a metà e a fine di ogni scena (immagine ferma, dissolvenza di entrata compresa).
- Carte di testo, titolo e voce delle scene: non toccate. Immagini sempre 1376×768 originali: non c'è ingrandimento oltre l'originale (risoluzione limite dell'acquerello, già nota).

## 3) «Da verificare» Parte 1, 31:33 (T2b→map2) «formazione del tessile»: **NON è di questa lezione**
La voce è nel punto B.md «Chimica · Lez. 10 · Ausiliari», non in Lez. 5. Nella Lez. 5 a 31:33 c'è la slide «La canapa» (card «Nel momento in cui invece andiamo ad analizzare la canapa…», frase finita). Non toccato.

## Controllo rapido (sui video `_v2`)
- Parte 1: **ESITO OK** (−16,1 LUFS, picco −1,5 dBTP, nessuna pausa muta, nessun nome docente nel piè, nessuna scheda con fasce, nessuna schermata ferma >3 min, titolo 2/2 parole).
- Parte 2: **DA CORREGGERE** solo per le 6 pause mute di 2,6–3,1 s già note (21:50, 24:00, 24:15, 33:33, 44:27, 47:46), difetto NON bloccante (§12) presente anche in `_v1` e **non corretto** perché richiederebbe di cambiare l'audio e la durata (le soste della pagina). Tutto il resto del controllo OK (−16,1 LUFS, −1,2 dBTP, nessun nome nel piè, nessuna fascia, nessuna schermata ferma). Fogli e json aggiornati in cartella.
- Foglio di fotogrammi di entrambe le Parti guardato: schede quiz blu a tutto schermo senza risposte; approfondimenti con acquerello a proporzioni corrette.

## Non verificato / non fatto
- Controllo con un agente separato (§11): non eseguito; eseguiti solo i controlli automatici sopra (verde nei quiz, rapporto immagini, md5, decodifica) più guardare il foglio.
- Sincronia labbra/voce: i pacchetti video fuori scena sono copie originali con timestamp invariati; l'audio è copiato intero; non rimisurata con strumento.
- Altre migliorie di B.md (card tagliate in basso nello spiegone e in A4/A5/A6, 5ª opzione della verifica che esce dal fondo, pause mute Parte 2): non toccate (non bloccanti).
- Residuo: in A5 (21:24 e seguenti) l'ultima card esce dal fondo (come in v1): miglioria non corretta.
