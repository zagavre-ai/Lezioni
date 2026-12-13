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
