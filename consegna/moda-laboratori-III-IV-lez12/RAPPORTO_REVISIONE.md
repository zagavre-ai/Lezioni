# RAPPORTO DI REVISIONE · Laboratori tecnologici ed esercitazioni · «Cappotti» · Parte 1

Tag `moda-laboratori-III-IV-lez12` · docente: Prof.ssa Piera Caputi · una sola Parte (37 min 11 s).

## Consegna
- Video `Laboratori_Lez12_Parte1_1080p.mp4` (a pezzi da 90 MB, sha256 in `SHA256_pezzi.txt` e `SHA256_video_interi.txt`): 1920×1080, 30 fps, 66944 fotogrammi = 2231,467 s × 30, x264 veryfast CRF 19, AAC 192k 48 kHz, 161 MB, una sola codifica.
- `Laboratori_Lez12_Parte1.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json` (rigenerati sul video FINALE), `quiz_argomenti.json`, `verifica_finale.json`, `compiti.json`, dispensa A4 `Dispensa_Laboratori_Lez12.pdf`, foglio dei fotogrammi e json del controllo rapido.
- **Nessun PDF delle mappe**: la docente non ha fatto mappe («NO MAPPE»). Ogni argomento si chiude con la pillola di ripasso; non c'è mappa finale.

## Controllo rapido (kit/tools/controllo_rapido.py)
ESITO **OK**: formato 1920x1080 30/1, 161 MB, -16.1 LUFS, picco -1.1 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti. Foglio dei fotogrammi guardato.
- Altri controlli miei: `controllo_jingle.py` (path del quiz.wav adattato a kit/suoni): scatto del jingle quiz a +0,5 s, scarto **0,000 s** per Q1–Q6. Audio finale: loudnorm a due passate, −16,1 LUFS, picco −1,4 dBTP (misura ebur128 sul wav prima della codifica AAC; −1,1 dBTP dopo).

## Struttura montata
Sigla (15 s) · copertina con titolo esatto «Cappotti» + 6 argomenti + voce di benvenuto · introduzione della prof (22,9 s, ≤ 3 min) con il tondo solo quando parla · per ogni argomento: titolo con `titolo.wav`, prof nel tondo con card intere (≤ 3 per slide, 40 px, bordo giallo all'inizio della frase), approfondimento animato con voce Kore (7 in tutto: 1,2×2,3,4,5,6), pillola di ripasso con `repaso.wav`, quiz da 5 domande con `quiz.wav` · glossario animato (8 termini) · ripasso finale · verifica di sbarramento (test Excel della docente, 7 domande, soglia 80% = 6 giuste su 7) · sigla finale con avviso diritti · intro «Compiti» con jingle · compiti letti da Kore (4, parole esatte del PDF).
Transizioni: `trans.wav` + dissolvenza di 0,4 s a ogni cambio di pezzo (52 scene, 51 transizioni).

## Tabella delle fine-pezzo della docente (minuto nel video finale)
| Pezzo | Inizio (min:s) | Fine (min:s) | Ultime 6-8 parole | Frase finita |
|---|---|---|---|---|
| INTRO | 0:35.7 | 0:58.6 | quella di difendere il corpo umano dal freddo. | sì |
| T1 | 1:03.1 | 5:09.9 | la lana è, diciamo, uno degli elementi centrali. | sì |
| T2a | 6:36.1 | 8:39.6 | bisogno dell'indicazione di F per il dritto filo. | sì |
| T2b | 9:15.9 | 11:19.6 | quattro modelli dedicati diciamo alla produzione dei cappotti. | sì |
| T3a | 12:41.6 | 13:28.5 | in questo caso viene realizzato in modo bicolore. | sì |
| T3b | 13:55.8 | 16:50.6 | come l'orlo delle maniche, sarà posto a sottopunto. | sì |
| T4a | 17:42.7 | 19:31.0 | dedicato proprio a questo settore manuale. | sì |
| T4b | 20:08.5 | 23:17.5 | finali. | sì |
| T5a | 24:04.4 | 25:42.7 | finale del cappotto, ovvero questa forma a trapezio. | sì |
| T5b | 26:18.7 | 27:53.3 | ovviamente le componenti del nostro cappottino a trapezio. | sì |
| T6a | 28:45.7 | 30:37.3 | per riuscire ad essere indossato senza alcun problema. | sì |
| T6b | 31:14.3 | 32:37.5 | quattro modelli di riferimento inerenti ai nostri cappotti. | sì |
| FINE | 33:29.6 | 34:00.4 | quelli del tracciamento e allo sviluppo del cartamodello. | sì |

Tutti i pezzi cominciano e finiscono su frase intera secondo la trascrizione automatica (la fine «finali.» di T4b è un segmento ASR breve che chiude la frase precedente: da riascoltare). Tagli fatti solo nelle pause (pause > 1,2 s portate a 0,6 s) — i pezzi sono tutti contigui nel parlato, **nessun taglio di contenuto**. Proposta di tagli (decide Sara): nessuna.

## Audio della docente
Pulizia: passa-alto 80 Hz, riduzione leggera del rumore (afftdn). Timbro (energia > 4 kHz rispetto a > 100 Hz): originale/pulito T1 −6,9/−6,9 dB, T3b −9,7/−9,8, T4b −9,6/−9,6 (differenza ≤ 0,1 dB: timbro non alterato); nella Parte finale (T1, mixato con il resto) −8,7 dB. Il valore dell'originale di T1 è già sopra la banda −9/−20 (voce molto chiara), quindi il −8,7 non nasce dalla pulizia.
Sincronia labbra/voce: video e audio dei pezzi sono tagliati sugli stessi intervalli, quindi lo scarto è 0 per costruzione; **non misurato con uno strumento**.

## Il tondo
La webcam originale è 852×480 e il tondo della prof è di soli ~62 px: ingrandito a 220 px (210 px nel video) è morbido; non migliorabile senza cambiare i tratti. Il tondo resta fermo 0,47 s sotto la dissolvenza all'inizio e alla fine di ogni pezzo (< 1 s).

## Cartamodelli e schemi rifatti in vettoriale — NON conformi al «millesimo»
Tracciamento automatico a strati di colore (potrace) delle immagini raster della docente (300–800 px); non ridisegnati a mano. Controllo fatto da un agente SEPARATO (4×, distance-transform sui contorni; dettagli in `controllo_figure.md`).
**Difetti trovati (tutti RESIDUI, nessuno corretto):**
1. Scritte: gli SVG non hanno testo vero, le lettere sono tracciate, ingrossate e con alone; bianco su azzurro degradato o illeggibile in 8 («v.v.» → «ψψ»), 30, 37, 40, 41; didascalia della 37 storpiata. «Scritte identiche» solo parziale.
2. Colore: tratteggio rosso reso grigio-bruno quasi ovunque, verde della 17 grigio, figurino 13 da rosso ad arancione, riempimenti della 22 troppo scuri/saturi, azzurro alterato in 28, 30, 40; linee nere rese grigie in 4, 13, 25, 35.
3. Spessore: linee sottili 1,8–2× più spesse in 16, 17, 37; doppio contorno nei plat 13, 21, 42.
4. Figura 42: il viewBox taglia il DIETRO del plat a metà.
5. Figure 12, 22, 23, 24, 32, 33, 34, 42, 43 ritagliate in altezza (testo sotto escluso).
Contorni: posizione dei bordi entro 1,5–2 px (p99) nella maggior parte delle figure; fuori soglia 12, 18, 23, 32, 33, 34, 43 (sbavature/bordi in più). Rette e curve non misurate separatamente. Verificate a vista 15 figure su 36.
**Proposta:** la master assegni a un'altra chat il ridisegno a mano (vettoriale vero, testo vero) delle figure 8, 22, 30, 37, 40, 41, 42; poi si rimonta solo le scene interessate. Le figurine/foto (2,3,5,14,26,36) sono raster ingranditi 3×.
Le foto di vestibilità image2 e image3 (+4°/+5°/+6°, non coerenti con +6/+3 detto dalla docente) non sono usate.

## Anomalie nel materiale della docente (da portare a Sara)
- Materia: nel PDF «Laboratori tecnologici - Tecnico Sistema Moda»; usata la forma «Laboratori tecnologici ed esercitazioni» (come nelle altre consegne): da confermare.
- Vestibilità: il PDF scrive «v.v. +6"» (virgolette), la docente dice «gradi»: usato «°».
- Montgomery: nel PDF l'orlo della manica è «orlo profilato», fondo capo e maniche «orlo a sottopunto»: riportato come lo dice lei.
- Test Excel: 7 domande (non 5); domanda 1 numerica (1789). Soglia 80% = 6 su 7.
- La docente nomina molte volte «diciamo»: nelle card i riempitivi sono tolti (la voce non si tocca).
- Card ricostruite dalla trascrizione automatica con correzioni di refusi dell'ASR (es. «jacca→giacca», «federa→fodera», «Rendington→redingote», «bratella→bretella»); alcuni punti incerti sono da ricontrollare: «carta anagrafica», «costruita grazie all'utilizzo di tessuti pesanti».
- **Difetto noto delle card**: poche card (le attenuate in anteprima, p.es. «…a trapezio Un altro», «…Arriva alla Midi.») riportano due segmenti ASR uniti male; non bloccante ma da migliorare.

## Immagini
Immagini dei cartamodelli/schemi: dal pptx della docente (alta risoluzione disponibile). Acquerelli: generati dalla master (`immagini.json`). Nessuna immagine da Wikimedia o dal web.

## Dispensa
A4 orizzontale, 159 pagine: copertina con solo materia e titolo «Cappotti» (stessa grafica della copertina del video, senza l'elenco), poi le slide come nel video, ognuna con strato di testo invisibile (render mode 3). Piè di pagina: materia + «Pagina N». Il tondo nella dispensa è vuoto (anello senza foto): difetto estetico.

## Cosa NON è stato verificato
- Sincronia labbra misurata con strumento; bordi delle voci Kore < 0,03 (uso i dati del controllo della master: bordo_fine 0,0; le dissolvenze di 0,4 s coprono i bordi nel montaggio);
- Pronuncia dei nomi stranieri (montgomery, revers, redingote, bouclé, bretella): non riascoltati uno per uno;
- Scritte dei cartamodelli identiche una per una (vedi sopra);
- Tempi: la lezione ha superato le 2 ore e mezza (già dichiarato alla master).
- L'agente separato ha controllato solo le figure; il resto della lista §11 l'ho verificato io sul foglio dei fotogrammi e sui json (non un agente distinto).
