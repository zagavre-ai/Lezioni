# Rapporto di revisione · Psicologia · «La comunicazione» (tag psicologia-I-II-lez11)

Una sola Parte: 34,4 minuti (2065,6 s), 1920×1080, 30 fps, 341–358 MB. Lezione breve per scelta: solo materiale del prof, niente allungamenti.
Struttura: sigla, copertina con benvenuto Kore, introduzione del prof (2 min 22 s), 4 argomenti (titolo con jingle, prof con slide, approfondimento Kore, mappa ramo per ramo, ripasso Kore, quiz da 5 domande), glossario, ripasso finale, mappa finale, saluto del prof, verifica di sbarramento (10 domande dal test Excel, soglia 80%), sigla finale con avviso diritti, intro «Compiti» con jingle, compiti del prof letti da Kore.

## Misure (controllo_rapido.py: **ESITO OK**) 
- Volume −16,1 LUFS, picco −1,3 dB. Pause mute oltre 2,5 s: nessuna. Nessun nome del docente nel piè di pagina. Nessuna scheda con fasce. Nessuna schermata uguale oltre 3 minuti.
- Scatto del jingle quiz (controllo_jingle.py): Q1 −0,001 · Q2 +0,002 · Q3 +0,005 · Q4 +0,005 s. OK.
- Timbro del prof (acuti 4–8 kHz rispetto a >100 Hz): originale −16,2 / −16,4 / −18,5 dB, finale −15,8 / −16,1 / −18,4 dB (argomenti 1, 2, 4). Dentro −9/−20.
- Sincronia labbra: pezzi tagliati con lo stesso intervallo su video e audio dello stesso file; non misurata separatamente.
- Voci Kore: controllo_voci.json della master (somiglianza 0,90–1,00, bordi finali 0,0). Fade 30 ms in ingresso, 50 ms in uscita.

## Pezzi del prof (tagli solo nelle pause, frasi intere; trascrizione automatica, i nomi sono quelli del materiale)
| Pezzo | Inizio | Fine | Prime parole | Ultime 8 parole | Frase finita |
|---|---|---|---|---|---|
| D00 | 0:37 | 2:59 | Buongiorno e benvenuti alla lezione sulla comunicazione.… | …Affrontiamo anche Shannon e poi torniamo in argomento. | sì |
| D01 | 3:03 | 10:22 | Ecco sì, il modello Shannon elaborato negli… | …palo alto. Che appunto adesso vado a spiegare. | sì |
| D02 | 12:28 | 19:53 | Un radicale cambio di prospettiva si deve… | …del corpo, espressioni del viso, sguardi e gesti? | sì |
| D03 | 21:40 | 22:38 | E così, appunto, parliamo anche, ovviamente, della… | …fondamentale soprattutto nelle relazioni educative e di aiuto. | sì |
| D04 | 24:18 | 28:46 | Chiaramente i mezzi di comunicazione.… | …sforzo cognitivo e di solito ha un'ampia presa. | sì |
| D05 | 32:25 | 32:41 | Qui concludiamo la nostra lezione sulla… | …Alla prossima lezione e ai prossimi contenuti. | sì |

Dentro i pezzi sono state accorciate solo le pause oltre 2 s (a circa 1 s). Nessuna parola tolta o cambiata. Il pezzo D01 comprende due passaggi del prof sulle stesse slide: restano entrambi (parole sue).

## Refusi corretti nelle nostre slide (originali non toccati)
- «Il modello di Shannon (Anni '40)» → «anni ’40»; «La Psicologia sistemico-relazionale» → «La psicologia …».
- Slide con più di 3 punti divise in due (Shannon, elementi e funzioni di Jakobson, assiomi, CNV); titolo «Gli ultimi due assiomi» → «Gli assiomi della comunicazione» perché le slide sono raggruppate 3+3. «CNV» spiegata in ogni card.
- Nei compiti letti da Kore le parentesi diventano due punti o virgole (parole identiche).

## Anomalie nel materiale (non toccate, per la master/Sara)
- A voce il prof elenca anche funzione fàtica («di contatto») e poetica di Jakobson; la slide ne riporta quattro. Slide fedele alla slide.
- A voce parla di «segnali prosodici/cinestetici/prossimici» e delle quattro distanze di Hall; la slide dice «paralinguistici/cinesici/prossemica». Le card seguono la slide.
- Nella mappa 4 il prof scrive «new media» (inglese): lasciato come nella mappa; la voce dice «new media».
- Il prof ripete due volte le slide (3 min 50 s e 12 min circa) e anticipa doppio legame e Rogers dentro il secondo argomento: tenuto così.

## Mappe
Del prof (4 mappe, 2 per pagina) ridisegnate in vettoriale, stesse parole e frecce, colori BES con legenda, nodo per nodo con la voce. **Titolo a domanda scritto da noi** per tutte e 4 («Che cos’è la comunicazione come trasmissione di informazioni?», «Che cos’è la pragmatica della comunicazione?», «Che cos’è la comunicazione come relazione?», «Quali sono i principali mezzi di comunicazione?»): da ricontrollare. La mappa 3 è una sola con due rami come nell’originale. Mappa finale: nostra sintesi dei quattro argomenti, solo con parole delle mappe.
Disposizione: le frecce di «scuola di Palo Alto», «modello di Jakobson», «Bateson», «Rogers» seguono la struttura del prof; coordinate rifatte a mano, non confronto al millesimo.

## Altre scelte
- Webcam: la sorgente è 243×136 px, ingrandita a 412×309 con ritaglio centrale: un po' morbida; la testa a volte è tagliata in alto (come nell’originale).
- Quiz: 20 domande scritte da noi dal materiale della lezione (non lette a voce). Verifica = 10 domande del test Excel del prof, senza modifiche.
- Dispensa A4 e PDF mappe: pagine HTML stampate in PDF (testo reale selezionabile). Nella dispensa mancano il riquadro del prof e le schede blu (solo copertina e slide).
- Sottotitoli .vtt: prof dalla trascrizione con correzioni dei nomi (Jakobson, Bateson, Palo Alto, assioma, Cacioppo) e frasi non verbali tolte; voci Kore dal loro testo con tempi proporzionali (non allineati parola per parola).
- Immagini: nessuna foto di persone né opere (il materiale del prof non ne ha); nessuna fonte esterna.

## NON verificato
- Non ho ascoltato le voci Kore (solo controllo_voci.json: es. M2 0,897 per «denuncia/enuncia» nella trascrizione automatica); pronuncia di Shannon, Jakobson, Palo Alto, Bateson, McLuhan, Cacioppo da controllare all’ascolto.
- Accensione card: tempi presi dalla trascrizione automatica, non misurati su 10 punti.
- Timbro del prof misurato solo sugli argomenti 1, 2, 4. Sigla iniziale/finale, intro «Compiti», mappe 3–4 ramo per ramo, dimensione testo (40/34 px), fotogrammi = durata × 30, bordi voci < 0,03: non misurati da me.
- Il lavoro ha superato le 2 ore e mezza per l’attesa delle voci.

## Controllo da agente separato (solo foglio, json, timeline, rapporto; senza video)
Nessun difetto bloccante. Difetti non bloccanti, non corretti:
1. Pillola P3 (23:40): 3 righe invece di 4–6 (la voce del ripasso ha solo 3 concetti).
2. Numeri di pagina nel piè di pagina assegnati per prima apparizione: non crescono nel tempo quando il prof torna su una slide (es. 3:35 «Pagina 3», 5:01 «Pagina 2»); coincidono con la dispensa.
3. Slide «Gli assiomi» (Pagina 11) per circa 2 min 52 s, card che cambiano evidenza: al limite dei 3 minuti.
