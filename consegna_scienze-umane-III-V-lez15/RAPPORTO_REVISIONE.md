# RAPPORTO DI REVISIONE · Scienze umane · «La religione nella società contemporanea» · Parte 1 (unica)
Tag `scienze-umane-III-V-lez15` · 22/12/2026 · una sola Parte: durata 41,7 min (meno di 50: materiale della sola lezione, non allungata).

## Misure (sul video finale)
- Formato 1920×1080, 30 fps; fotogrammi = durata × 30 (75079 = 2502,63 s × 30). Peso ~299 MB (sotto 400). x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica finale.
- Volume −16,5 LUFS, picco −1,2 dBTP. Nessuna pausa muta oltre 2,3 s (misurata sull'audio finale).
- `controllo_rapido.py`: **ESITO OK** (foglio dei fotogrammi e json consegnati). Foglio aperto e guardato.
- Scatto del jingle quiz: Q1–Q4 e Verifica entro ±0,002 s (misura per correlazione sul video finale).
- Fermi del docente: freezedetect sul riquadro, 0 fermi ≥ 1 s.
- Timbro della voce: livello >4 kHz meno livello >100 Hz = −17,0 dB nel video pulito contro −16,8 dB nell'originale (limite −9/−20). OK.

## Struttura (minuti sul video finale)
Sigla 0:00 · copertina con benvenuto (voce Kore) 0:14 · introduzione del prof sulla copertina 0:41 (35 s) · Arg.1 1:16 · Quiz1 7:35 · Arg.2 7:40 · Quiz2 19:04 · Arg.3 19:08 · Quiz3 29:00 · Arg.4 29:04 · Quiz4 36:49 · glossario 36:53 · ripasso finale 38:00 · mappa 38:39 · verifica 39:53 (t_verifica 2393,8 s) · sigla finale con avviso diritti 40:03 · intro Compiti 40:07 (t_compiti 2407,5 s) · compiti letti da Kore 40:10 · fine 41:42. (Tempi esatti in `timeline_Parte1.json`.)
Ogni argomento: titolo con jingle, prof con slide, approfondimento animato (voce Kore), pillola di ripasso (jingle repaso, righe che si accendono con la voce), quiz 5 domande. Transizioni: dissolvenza 0,5 s + trans.wav a ogni cambio di pezzo.

## Tagli del docente (inizio/fine di ogni pezzo)
Tutti i tagli e le dissolvenze cadono nel silenzio (almeno 0,5 s di silenzio prima e dopo). Le «ultime parole» vengono dalla trascrizione automatica (Whisper base, imprecisa).
| Pezzo | Fine (min video) | Ultime parole | Frase finita |
|---|---|---|---|
| Introduzione sulla copertina | 1:16 | «…cercheremo di capire… ben altri passaggi» | **da riascoltare** (pausa di 1,9 s dopo; la trascrizione non permette di dire se la frase è completa) |
| Arg.1 | 6:22 | «…libri sacri» | sì |
| Arg.2 | 17:50 | «…per integrarsi lentamente nella società» | sì |
| Arg.3 | 27:45 | «…mescolando contenuti di religioni diverse» | sì |
| Arg.4 | 35:38 | «…forma di immortalità personale» | sì (fine del video del prof) |
Pause oltre 2,5 s accorciate a circa 1 s (7 punti, in secondi del video originale): 230.71–233.25, 266.19–268.59, 344.87–346.72, 588.75–590.75, 818.9–820.89, 958.39–960.19, 1257.46–1259.52. Parole del prof non toccate; nessuna ripetizione o incespicamento tolto.

## Slide e card
- Card intere dalle slide del prof, max 3 per slide, 40 px, bordo giallo sulla frase in corso. Il prof spesso anticipa a voce la slide seguente e poi rifà il giro: le slide seguono ciò che dice, non quella del suo video. I momenti di accensione sono calcolati sulla trascrizione automatica (parole chiave + testo), con scarto stimato di qualche secondo: **la tabella dei 10 punti controllati non è stata fatta** (vedi «Non verificato»).
- Le slide del prof sono state divise per rispettare le 3 card (es. «Le principali tipologie 1/2 e 2/2»).
- **Pagine aggiunte con le parole del prof (non erano nelle sue slide):** «Le cinque dimensioni della religiosità» (2 pagine) e «Un caso emblematico: la comunità Amish» (tratto 16:00–18:30 circa del video originale). Ho tolto il nome del sociologo perché la trascrizione non permette di leggerlo con certezza. «Rumspringa» è dedotto dalla trascrizione («room spring»). **La master ricontrolli.**

## Refusi corretti nelle nostre slide / anomalie nel materiale del prof
- Slide: «Troeltsh» → «Troeltsch».
- **Mappa del prof:** non corrisponde agli argomenti del video (parla di definizione sostantiva e funzionalista, mai trattate nella lezione); nodo incompleto «L'ordine per la religione si fonda su che è postulato…» (lasciato com'è); il ramo rosso in alto non ha etichetta (la mappa parte dal nodo «Tentativo più ambizioso…»); in fondo il nodo «Rischio = …» lasciato con «=» (letto «uguale»). La mappa resta unica, come quella del prof, con il titolo «Cos'è la religione» come nodo centrale. Colori BES: usati solo pesca (concetto centrale) e paglierino (tutti gli altri nodi); la legenda mostra i cinque colori. Scritte 34 px, legenda 34 px.
- Il materiale del prof non contiene quiz per argomento: **le 20 domande dei 4 quiz le ho scritte io** dalle slide e dal parlato (`quiz_argomenti.json`): servono l'approvazione della master. La verifica è il test Excel del prof (10 domande, `verifica_finale.json`).
- Compiti: 4 compiti dal PDF del prof, `compiti.json`; voce unica COMPITI con le parole esatte, un compito alla volta con bordo giallo; riga finale «Svolgi i compiti qui sotto e premi Consegna…».

## Immagini
Nessuna immagine esterna né foto di persone: solo grafica nostra. Nessun nome del docente nelle voci o nelle animazioni (compare solo nella fascia gialla).

## Limiti noti
- Riquadro del prof: la webcam originale è 246×138 px; il ritaglio 4:3 è ingrandito 2,2 volte (un po' morbido; nitidezza leggera applicata).
- Sigla iniziale = quella preparata dalla master (`Sigla_Scienze_umane_15s.mp4`); sigla finale del kit.
- Dispensa A4 (20 pagine: copertina + slide con la webcam ferma solo nella dispensa) con testo invisibile; PDF delle mappe (copertina MAPPE + mappa).
- Sottotitoli `.vtt`: parole del prof da trascrizione automatica con correzione dei soli nomi propri principali (**da rileggere**); voci Kore dai testi esatti. Fatti sul video finale.
- Il controllo di consegna dell'agente separato è stato fatto sul foglio e sul json (non sul video). Ha segnalato: legenda e titolo della mappa troppo piccoli (**corretti**: ora 34 px, titolo tolto perché il nodo centrale è il titolo); «titolo in copertina 3/4 parole» (falso allarme OCR su «società» con l'accento, la copertina è giusta); glossario con testo 30 px (limite minimo accettato).

## Non verificato
- Sincronia labbra/voce misurata a ±0,04 s: **non misurata**; audio e video del prof vengono dallo stesso file, tagliati insieme, senza spostamenti.
- Bordo giallo a inizio frase su 10 punti con la trascrizione: **non fatto**.
- Voci Kore: pronuncia dei nomi stranieri non riascoltata da me; controllo dei bordi (<0,03) non rifatto (la master le ha controllate).
- Controllo di tutte le voci contro il testo: fatto dalla master.
- Schermate identiche: `controllo_rapido.py` non segnala nulla; però nell'arg.2 e nell'arg.3 la stessa slide resta per 4 minuti circa (cambiano solo le card accese, dim e bordo): è la pagina «Comte e Marx» (7:49–11:30) e «La religione nella società di oggi» (21:40–25:20). Possibile miglioria non bloccante.
- Una card sola oltre 60 s in alcuni punti (spiegazioni lunghe del prof): non bloccante.
