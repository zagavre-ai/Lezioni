# RAPPORTO · Psicologia · «Il linguaggio e le sue forme» · Parte 1 (tag psicologia-I-II-lez10)

## Misure (sul video finale)
- `Psicologia_Lez10_Parte1_1080p.mp4`: 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica. Durata 1996,3 s (33,3 min), **59889 fotogrammi = durata × 30**, peso **368 MB**. Una sola Parte (sotto i 65 minuti; lezione breve: va bene, nessun allungamento).
- Volume −16,0 LUFS, picco −1,1 dBTP. **Controllo rapido: ESITO OK** (json e foglio dei fotogrammi in consegna; il foglio l'ho guardato).
- Nessuna pausa muta oltre 2,5 s; nessuna schermata uguale oltre 3 minuti; nessun nome del docente nel piè di pagina.
- Timbro del prof (acuti >4 kHz meno tutto sopra 100 Hz): originale −16,0 dB, finale −16,4 dB (intervallo ammesso −9/−20). Audio del prof: solo filtro dei bassi (80 Hz) e riduzione leggera del rumore.
- Jingle dei quiz (`controllo_jingle.py`): scarto da −0,019 a +0,017 s per Q1–Q5 (soglia 0,05 s; **non 0,0 esatto**).
- Labbra/voce: video e audio del prof sono tagliati dagli stessi istanti sul file originale (stessa operazione), quindi lo scarto è quello dell'originale; **non ho fatto una misura separata** con `verifica_sync.py`.

## Tagli del prof (fine di ogni pezzo; tutti su frase intera, controllati sulla trascrizione)
| pezzo | minuto (fine) | ultime parole (trascrizione) | frase finita |
|---|---|---|---|
| intro | 1:07 | …Dal punto di vista scientifico e psicologico. | sì |
| s1 | 3:13 | …del sistema di parole, che definiamo appunto lingua. | sì |
| s2 | 5:48 | …di connessioni neuronali e biologicamente programmato per parlare | sì |
| s3 | 6:36 | …si stabilizza intorno ai due anni di età. | sì |
| s4 | 7:02 | …l'area di Verniche deputata alla comprensione dei significati. | sì |
| s5 | 7:23 | …dominano lo scenario internazionale. | sì |
| s6 | 10:09 | …l'apertura mentale e la conservazione delle minoranze linguistiche. | sì |
| s7 | 10:49 | …si uniscono in base a precise regole sintesi. | sì |
| s8 | 11:17 | …il reale significato delle frasi nel linguaggio parlato. | sì |
| s9 | 11:49 | …alle attività umane più complesse, poesia, giurisprudenza, politica. | sì |
| s10 | 13:58 | …parlare due lingue contemporaneamente fin dalla prima infanzia. | sì |
| s11 | 14:20 | …sociale e favorisce la conservazione delle minoranze linguistiche. | sì |
| s12 | 16:40 | …singole che esprimono il significato di un'intera frase. | sì |
| s13 | 17:08 | …come dire aprito invece di aperto in italiano. | sì |
| s14 | 18:42 | …con una rapidità e una facilità altrimenti inspiegare. | sì |
| s15 | 19:53 | …d'accordo, all'interno della sua del suo cammino evolutivo. | sì |
| s16 | 22:38 | …parlare in modo fluente ma privo di senso. | sì |
| s17 | 23:25 | …questo il ritorno alla psicologia che dobbiamo comprendere. | sì |
| s18 | 24:44 | …che c'è stato su, diciamo così, questi discorsi. | sì |
| s19 | 25:53 | …vita di relazione per lo sviluppo del linguaggio. | sì |
| s20 | 26:50 | …linguaggio ha degli aspetti psicologici da non sottovalutare. | sì |

- Tolti solo rumori e interiezioni isolate: «Що», «Mm» (×3), «Mam», «Hello. So», «Um». Pause lunghe (oltre 1,8 s) accorciate a circa 1 s. Parole del prof mai cambiate. Le trascrizioni automatiche contengono errori (es. «Verniche» = Wernicke): sulle card e sui sottotitoli i termini sono corretti.
- Intro del prof sopra la copertina: 1 minuto circa (sotto i 3). Il riquadro del prof compare solo da lì; copertina con la voce di benvenuto e scheda degli argomenti senza riquadro.
- Il prof dice «circostanze esterni, scusate l'errore»: la slide originale ha il refuso «externi» (corretto in «esterne» sulla nostra card); il suo pezzo parlato non è toccato.

## Struttura
Sigla (kit, Psicologia 15 s) · copertina + benvenuto Kore · introduzione del prof · argomenti · 5 argomenti (titolo con jingle · prof con slide/card · approfondimento animato 40–60 s · mappa del prof ramo per ramo, ferma 4 s · pillola di ripasso · quiz da 5 domande) · glossario (15 termini) · ripasso finale · mappa finale (la mappa «Lo sviluppo del linguaggio» del prof) · verifica di sbarramento (10 domande del test Excel, soglia 80%) · sigla finale con avviso dei diritti · intro «Compiti» · compiti del prof letti da Kore. Transizione (trans.wav + dissolvenza) a ogni cambio di pezzo.
- Argomento 3 (bilinguismo): il prof non ha una mappa per questo argomento → chiude con la pillola. 
- Le pagine 7–8 del PDF mappe (elementi e funzioni della comunicazione, assiomi) non riguardano questa lezione: non usate.
- Timeline: `T1..T5` titoli, `Q1..Q5` schede quiz (il jingle cade a +0,5 s dall'inizio), `V` verifica, `COMPITI`, `D0..D5` pezzi del prof.

## Cosa NON è a posto / non verificato (da guardare)
- **Card sotto i 40 px**: per far entrare frasi intere (max 3 card) il testo scende a 33–39 px in 8 slide su 20 (mai sotto 30). Non le ho divise in due.
- **Riquadro del prof ingrandito** da una webcam piccola (245×138 px nell'originale, ritaglio 4:3 di 184×138): immagine un po' morbida; la testa è già al bordo alto nell'originale. Non ho potuto migliorare altro senza alterare i tratti.
- **Immagini**: nessuna foto o opera aggiunta (nessun ritratto di persona reale); i grafici sono disegnati da noi. Nessuna fonte esterna.
- **Quiz**: le 25 domande dei 5 quiz sono scritte da me dal materiale della lezione (video, slide, mappe): **vanno approvate dalla master**. La verifica usa le 10 domande Excel del prof così come sono.
- **Glossario e approfondimenti**: solo frasi del prof/slide/mappe; i numeri sullo schermo sono in cifre, a voce in lettere. Le voci sono quelle della master (controllo_voci: tutte ≥ 0,95 di somiglianza). Sincronia di card e righe con le voci: tempi ricavati dalla trascrizione automatica delle voci, **non ascoltata voce per voce da me**; nomi stranieri (Skinner, Chomsky, Broca, Wernicke, Homo sapiens, Language Acquisition Device) da ascoltare.
- **Sottotitoli** (`.vtt`): fatti sul video finale con trascrizione automatica e correzione dei termini noti; possono restare errori di riconoscimento (**non riletti per intero**).
- **Controllo di un agente separato**: non eseguito; ho fatto il controllo rapido (§11) e i controlli sopra.
- Numeri e contenuti: nessuna anomalia trovata. Il prof dice «cinquemila e settemila lingue»: riportato così.
- Dispensa A4 (`Dispensa_…pdf`): slide senza riquadro del prof, copertina solo materia e titolo, strato di testo invisibile, 21 pagine. PDF mappe: copertina con «MAPPE» + 5 mappe ridisegnate in vettoriale (HTML→immagine ad alta risoluzione; **non vettoriali puri**).
