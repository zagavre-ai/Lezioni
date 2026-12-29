# Storia V · Lez. 18 · L'Italia repubblicana (2 Parti) — Correzioni 28/12

Video: `Storia_V_Lez18_Parte1_1080p_v3.mp4` (2643,44 s, 236 MB) e `Storia_V_Lez18_Parte2_1080p_v3.mp4` (2932,58 s, 260 MB). Pezzi da 90 MB + sha256 (ricomporre con `cat Storia_V_Lez18_ParteN_1080p_v3.mp4.part* > …`; l'ultima riga del .sha256 è quella del file intero).
Punto di partenza: il ramo `revisione-storia-V-lez18` non esisteva più, quindi Vimeo 1253235729 (P1) e 1253235902 (P2), rendition 1080p. **Attenzione:** quel 1080p è la ricodifica di Vimeo (≈0,7 Mbit/s), non l'originale; le Parti sono state ricodificate per intero (x264 veryfast CRF 19, AAC 192k 48 kHz, 1080p30), quindi la qualità non supera quella di partenza.

## Correzioni 28/12
- **[P1 48:33, 48:48; 17:47, 42:53] BLOCCANTE, quiz duplicato con risposte rivelate: FATTO.** Verificato sul 1080p: dopo ogni scheda blu «QUIZ» seguivano le 5 schede bianche «Domanda N di 5» con la scheda «Risposta corretta · X» e il riquadro «Perché» (audio solo il fondo musicale a −38 dB, nessuna voce del docente). Tolti i tre blocchi (tempi sul video originale): 1054,70→1189,60 (134,9 s), 2535,50→2659,50 (124,0 s), 2826,50→2937,30 (110,8 s). Totale −369,7 s: 3013,18 → 2643,44 s.
- **[P2 51:36, 54:07, 56:39; 18:53, 33:59] BLOCCANTE, quiz duplicato e verifica di sbarramento svelata: FATTO.** Stessa cosa, comprese le 10 schede «Domanda N di 10» della Verifica finale con risposta e «Perché». Tolti: 1119,10→1248,60 (129,5 s), 2004,90→2126,20 (121,3 s), 2979,50→3106,70 (127,2 s), 3192,90→3507,90 (315,0 s; fine della scheda «Verifica finale», poi sigla finale). Totale −693,0 s: 3625,62 → 2932,58 s.
- Resta quello che deve restare: le schede blu **QUIZ** (con titolo dell'argomento) e la scheda **Verifica finale** (10 domande, soglia 80 %) sono le soste della pagina e non mostrano risposte. Dopo la Verifica restano sigla finale con avviso diritti → intro «Compiti» con jingle → compiti 1–4 letti → riga «Svolgi i compiti…». Visti nei fotogrammi di giunzione e nel foglio.
- **Tagli: nessuna voce del docente toccata.** Ogni tratto tolto va dall'inizio della dissolvenza «scheda blu → scheda bianca» alla fine della dissolvenza «ultima scheda bianca → scheda successiva» (misurate a 30 fps sul riquadro del titolo, non sulla luminosità). Il docente non parla in nessuno di quei tratti. Giunzioni: dissolvenza al nero 0,3 s in uscita e 0,3 s in entrata (audio 0,1 s), cioè nessun taglio secco. Il jingle `titolo.wav` dell'argomento seguente e la sigla finale restano interi; ho controllato i fotogrammi di tutte le 7 giunzioni (nessun fantasma delle schede bianche).
- Fatta una prima versione con i tagli sulla soglia di luminosità: lasciava un fantasma della scheda domanda/risposta nelle dissolvenze; scartata e rifatta con i tagli precisi. Consegnata solo la seconda.

## Soste (`soste_storia-V-lez18-p1.json`, `-p2.json`)
t = inizio scheda + 1,8 s, **ogni valore controllato con un fotogramma** sul video nuovo (scheda QUIZ col titolo giusto; VF = scheda «Verifica finale»).
- P1: Q1 1051,93 (invariata) · Q2 2397,8 (era 2532,7) · Q3 2564,83 (era 2823,73). Durata pagina: **2643,44**.
- P2: Q4 1116,27 (invariata) · Q5 1872,63 (era 2002,13) · Q6 2725,9 (era 2976,7) · VF 2812,3 (era 3190,3; la scheda VF inizia a 2810,5). Durata pagina: **2932,58**.
Gli inizi argomento (`tappe.t`) cambiano: vedi `timeline_ParteN_v3.json` (T2 P1 = 1054,7; T3 = 2400,6; T5 P2 = 1119,1; T6 = 1875,4). Gli `CUES` della pagina e le didascalie dopo il primo taglio vanno spostati: in alternativa usare i `.vtt` consegnati. Pagine da aggiornare dalla master.

## Timeline, scheda, sottotitoli
`timeline_ParteN_v3.json` e `scheda_pubblicazione_ParteN_v3.json`: **ricostruiti** (le originali non sono più sul repository) dai tempi della pagina (`CFG.tappe`/`stops`) rimappati sul video nuovo, con la durata MISURATA sul file finale; i quiz sono quelli di `quiz.json` del ramo `voci-storia-V-lez18`. Nella timeline mancano i segmenti D* del docente (non recuperabili). `.vtt` ricavati dai `CUES` della pagina (641 e 660 didascalie, nessuna caduta nei tratti tolti) con i tempi rimappati: sono quelli esistenti spostati, non rifatti sul video finale.

## Compiti
`compiti.json`: 4 esercizi, testo preso dalla pagina (`CT.ap`).

## Controllo rapido (`controllo_rapido_*.json`, foglio fotogrammi)
P1: 1920×1080 30 fps, 236 MB, −16,3 LUFS, picco −1,2 dBTP, nessuna pausa muta, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min → **ESITO OK**. P2: 260 MB, −16,4 LUFS, picco −1,2, stesse voci vuote → **ESITO OK**. Foglio P2 guardato (sigla/compiti fino a 47:51 visibili).

## Non fatto / non verificato
- Migliorie di A.md **non toccate**: sigla finale e intro «Compiti» in P2 (ci sono; l'intro dura più di 3,5 s? non misurato), piè di pagina «STORIA» senza «V», approfondimenti come slide, mappa piccola P1 40:48, card sole oltre 60 s, slide con metà vuota.
- Non verificati: tagli a metà frase, sincrono, timbro e voci Kore (nessun tratto del docente toccato; è stato rifatto l'audio in un solo passaggio AAC sul montaggio), correttezza delle domande/risposte della verifica (non toccata), dispensa e PDF mappe.
- Il video di partenza è la ricodifica Vimeo 1080p; il master non è disponibile.
- Nel tratto tolto restava solo il fondo musicale (−38 dB), nessun jingle `quiz.wav`: lo scatto del quiz (a +0,5 s dalla scheda QUIZ) resta nel tratto conservato.
