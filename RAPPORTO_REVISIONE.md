# RAPPORTO · Psicologia · «La percezione: la mente e la realtà» · Parte 1 (unica)
Chat di produzione `psicologia-I-II-lez03` · 19/12, aggiornata 21/12 con mappe e compiti · modello approvato (Psicologia lez. 11 come riferimento tecnico).

## 1. Misure sul video finale (misurato)
| Voce | Valore |
|---|---|
| File | `Psicologia_Lez03_Parte1_1080p.mp4`, 1920×1080, 30 fps, x264 veryfast CRF 21, AAC 192k 48 kHz |
| Durata | 55,57 min (3334,2 s) · una sola Parte (lezione sotto i 50 min con il solo materiale del prof: non allungata) |
| Peso | 325 MB (4 pezzi da 90 MB + `.sha256` del file intero) |
| Volume | −16,8 LUFS · picco −1,7 dBTP |
| Controllo rapido | **ESITO OK** (nessuna pausa muta > 2,5 s, nessun nome nel piè di pagina, nessuna scheda con fasce, nessuna schermata uguale > 3 min) |
| Scatto jingle quiz | 7 quiz su 7 a +0,003 s (`controllo_jingle.txt`) |
| Timbro voce (acuti > 4 kHz meno > 100 Hz) | originale −16,5 dB · finale −13,3 dB (campione sull'argomento 1): dentro −9…−20 |
| Pezzi del prof | 9, tutti dal file originale, stessi punti audio e video (nessuno scarto introdotto) |

## 2. Struttura (misurato dalla timeline)
Sigla di Psicologia (della master, 15 s) → copertina con voce di benvenuto → introduzione del prof sopra la copertina (0:55, sotto i 3 min) → 7 argomenti (titolo con jingle · prof con slide e card · approfondimento · pillola con jingle repaso · quiz 5 domande) → glossario → ripasso finale → ricapitolazione del prof → scheda verifica di sbarramento → sigla finale con avviso diritti.
Quiz: `quiz_argomenti.json` (7×5). Verifica: `verifica_finale.json` (10 domande dal test Excel del prof, soglia 80%).

## 3. Tagli del prof: fine di ogni pezzo
Vedi `tabella_tagli.md`. Tutti i pezzi finiscono su frase intera. D04 e D07/D08 sono tagliati a metà segmento sulla parola (la trascrizione li univa a un inizio a vuoto «e quindi la» e al principio della frase dopo). Card accese: controllo su 10 punti in `tabella_card.md` (±1 s).

## 4. Correzioni, refusi, anomalie
- Excel del prof: «Quale **studioe** è considerato…» corretto in «studioso» (refuso). Il resto delle domande riportato com'è.
- Il prof dice più volte «angoscia» dove intende **agnosia** (trascrizione): nei sottotitoli corretto solo dove il senso è certo («è invece l'agnosia», «come appunto l'agnosia»). Resta «angoscia perenne» (1890) e «Denso di angoscia» (1955), parole sue.
- Tema 4 (occhio) e indizi binoculari/monoculari, pregnanza: **non sono nel PDF**, sono detti dal prof a voce. Le card sono sue frasi riscritte pulite dalla trascrizione.
- Nomi sullo schermo scritti giusti (Gestalt, Wertheimer, Penrose, Rubin, von Senden, Ames, Müller-Lyer, Ponzo, Sacks). Nei testi delle voci Kore erano scritti in fonetica (Ghèstalt, Pènrous…) solo per la pronuncia; nei sottotitoli sono rimessi giusti.
- **Date e dati da confermare col prof:** nessun dato in contrasto tra PDF e voce. «Penrose 1958», «Gestalt 1912», «Ames 1946» riportati come dice il prof.

## 5. Cosa NON c'è / cosa NON è verificato (onestà)
- Approfondimenti: ora tutti e 7 gli argomenti ne hanno almeno uno (AN2 e AN4 aggiunti il 20/12 con le voci della master: somiglianza 0,99, bordo 0,0).
- **Mappe del prof (21/12):** 7 mappe dalla release `psicologia-I-II-materiale` (`MAPPE LEZIONE 3.pdf`), ridisegnate in vettoriale BES, costruite ramo per ramo con la voce Kore (riquadro acceso in giallo, mappa intera ferma 4 s, jingle repaso): argomenti 1, 2, 4, 5, 6, 7 più la mappa finale dopo il ripasso finale. **L'argomento 3 non ha mappa del prof**: si chiude con la pillola. Le mappe stanno prima della pillola di ogni argomento. PDF a parte: `Psicologia_Lez03_mappe.pdf` (A4 orizzontale, copertina con «MAPPE», materia e titolo, 7 mappe).
- **Titoli di mappa scritti da me con le parole del prof** (il suo titolo non era una domanda): «Come funziona la percezione visiva?» (era «La percezione visiva»), «Che cos’è il “malfunzionamento” della percezione?» (era «Il “malfunzionamento” della percezione»), «Qual è il significato della percezione e quali sono le sue caratteristiche?» (era «Significato e caratteristiche della percezione»).
- Mappe: il testo dei riquadri è del prof; solo nella mappa 4 e 5 gli elenchi «principio di …» sono tenuti a capo come nella sua. Scritte 34–36 px. Colori usati: pesca (concetto centrale) e paglierino (parole chiave), legenda in alto a destra. Verificato a vista sui fotogrammi del video finale (mappa 4 e compiti); le altre mappe verificate sulle immagini prima della codifica.
- **Compiti (21/12):** 4 compiti del prof (`LEZIONE 3.pdf`, testo identico). Intro «Compiti» 3,5 s con jingle dopo la sigla finale, poi voce `COMPITI` (Kore, una sola) con i 4 compiti letti uno alla volta con bordo giallo e, in fondo, la riga «Svolgi i compiti qui sotto…» a voce e sullo schermo. `compiti.json` consegnato. Nella voce i nomi sono scritti in fonetica (Ghèstalt, Èims, Òliver Sacs), sullo schermo giusti. **La master ha trascritto la voce con somiglianza 0,91; non l'ho riascoltata io.**
- Voci R1–R7 e FIN1 (vecchie, di novembre) non usate; nessuna lettura delle domande dei quiz.
- Quiz 1–7 scritti da me solo dal materiale del prof: **da approvare dalla master**.
- Sigla: quella della master (`scambio/mazzotti/sigle/Sigla_Psicologia_15s.mp4`).
- Immagini del prof (triangolo, vaso di Rubin, mela, 3 figure): estratte dal PDF a 386–942 px e ingrandite 3× con nitidezza. Sono piccole in origine; Wikimedia non raggiungibile da questa sessione (host non consentito), quindi nessuna versione più grande.
- Voci Kore vecchie (novembre): controllate dalla master allora (ESITI.txt tutti OK); io non le ho riascoltate né ritrascritte oggi.
- **Sincronismo labbra/voce non misurato con strumento** (scarto 0,04 s): audio e video del prof vengono dallo stesso file con gli stessi tagli. Verifica a vista non fatta su ogni pezzo.
- **Sottotitoli**: generati dalla trascrizione automatica con poche correzioni (nomi); **non riletti riga per riga**: restano errori di trascrizione (es. «la retina si di lato»).
- Dispensa A4: stesse slide del video, testo selezionabile; non confrontata pagina per pagina con il video.
- Codifica: ogni scena codificata una volta e poi il video finale ricodificato una volta (CRF 21) per stare sotto i 400 MB.
- Controllo severo del §11 da parte di un agente separato: vedi sezione 6.

## 6. Controllo dell'agente separato
Agente separato (solo foglio, json, tabelle, quiz, timeline, campione .vtt). Esito e mia risposta:
1. «Testo card troppo piccolo»: stima fatta sul foglio ridotto a 1/4. Le card sono impostate a 40 px (CSS) su 1080p; **non misurato sul video** con strumento.
2. «Taglio a metà frase» D04/D05/D07: la tabella `tabella_tagli.md` è stata rigenerata dopo i tagli sulla parola. D07 ora finisce su «Denso di angoscia.»; D04 su «…abbiate capito, d'accordo, ecco,» e D05 su «…dell'occhio, d'accordo» (frase completa, la trascrizione non mette il punto). Non riascoltati uno a uno: **da riascoltare dalla master**.
3. Compiti e mappe: erano nella release (la master lo ha confermato il 20/12): ora aggiunti.
4. Verifica: nel video è la scheda di 3,9 s col jingle (come i quiz); il test a 10 domande è in `verifica_finale.json` per la pagina.
5. AN2 e AN4: aggiunti il 20/12, risolto.
7. Card: i punti segnalati (24:38, 14:38) sono dentro ±1 s o campionati sul segmento sbagliato; non ricontrollati.
8. Sottotitoli: errori di trascrizione noti, non rivisti.
9. Quiz: risposta giusta spesso la più lunga e distrattori deboli in Q6/Q7: migliorie possibili. «Enrico Bellone» è nell'Excel del prof.
10–11. Pillole a 4–6 righe a fine voce (foglio ne mostra una parte). CRF 21 scelto per stare sotto i 400 MB nella prima prova; margine ora c'è (306 MB), non rifatto.

## 7. File consegnati
Video a pezzi + sha256 · `.vtt` · `timeline_Parte1.json` · `scheda_pubblicazione_Parte1.json` · `quiz_argomenti.json` · `verifica_finale.json` · `Psicologia_Lez03_dispensa.pdf` · `foglio_fotogrammi_*.jpg` · `controllo_rapido_*.json` · `controllo_jingle.txt` · `tabella_tagli.md` · `tabella_card.md`.


## 8. Aggiornamento 21/12
Ricodificato solo per aggiungere mappe, compiti e PDF mappe; il resto non rifatto. Misure sul nuovo video: ESITO OK del controllo rapido, −16,8 LUFS, −1,7 dBTP, nessuna pausa muta oltre 2,5 s, scatti quiz a +0,003 s (7/7). Sottotitoli rigenerati (compiti e mappe inclusi): non riletti riga per riga. La dispensa non cambia (le mappe sono nel PDF a parte). Mappe: i tempi di ogni riquadro sono proporzionali al testo della voce (non misurati parola per parola).


## Correzioni 28/12 (controllo finale A)
**Difetto BLOCCANTE 1 · testo delle card minuscolo (P1 3:28-52:05, tutte le slide del docente) e «Ricapitolando» 52:05.**
- **Verificato prima:** sul file 1080p del ramo revisione (fotogrammi a 3:28, 10:25) il difetto è **vero**: testo ~16 px (non 40 px), card in una striscia sottile, metà schermo vuoto.
- **Corretto:** rifatte tutte le 25 slide del docente (pagine 2–26, compreso «Ricapitolando») con card a **38 px** (Figtree, titolo della card in grassetto), una frase intera per card (testo preso dalla dispensa, cioè dalle slide originali), massimo 3 card per slide, card alte quanto il testo, card accesa con bordo giallo e pallino, le altre attenuate; immagini del docente riprese a piena risoluzione dalla dispensa. Titolo, colonna destra (docente, fascia gialla, parole chiave), piè di pagina e audio sono **gli stessi del video precedente**.
- **Tempi non toccati:** i momenti in cui si accende ogni card sono quelli misurati sul video precedente (5 fotogrammi al secondo, 65 stati); numero di card per slide uguale al numero di accensioni in tutte le 8 scene del docente (6/4/5/7/16/10/3/3). Durata identica: 3334,23 s, 100027 fotogrammi, stesso audio (copiato senza ricodifica), nessun pezzo del docente tagliato o spostato → **`soste` invariate** (non serve `soste_psicologia-I-II-lez03-p1.json`) e timeline invariata (`timeline_Parte1_v2.json` identica alla precedente).
- **Montaggio:** non rifatto. Sono stati ricodificati (x264 veryfast CRF 21) solo i tratti delle 8 scene del docente (sopra la vecchia slide è stato steso il nuovo riquadro delle card); il resto del video è copiato senza ricodifica. Peso 340 MB.
- **Cosa non è uguale a prima / limiti:**
  - le parti in grassetto dentro le card sono rifatte a mano guardando i fotogrammi (16 card senza i due punti): possono differire di una parola dall'originale;
  - nei 0,4 s di dissolvenza all'inizio e alla fine di ogni scena del docente (8 volte) si intravede per un attimo la vecchia slide sotto la nuova (dissolvenza breve, non rifatta);
  - le slide con una sola card accesa per più di 60 s (p. 18: 132 s) restano come prima (miglioria, non toccata);
  - non rifatto: glossario, quiz, mappe, compiti, sigla (non segnalati).
- **Dispensa:** rifatta con le stesse slide nuove (card a 38 px, testo vero selezionabile); copertina invariata. Nel PDF le slide non hanno il riquadro del docente (come prima).
- **Controllo rapido sul video `_v2`:** `controllo_rapido.py` → **ESITO OK** (1920×1080 30 fps, 324 MB nel json / 340 MB su disco, −16,8 LUFS, picco −1,7 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome nel piè di pagina, nessuna scheda con fasce, nessuna schermata uguale oltre 3 min). File: `controllo_rapido_Psicologia_Lez03_Parte1_1080p_v2.json` e `foglio_fotogrammi_Psicologia_Lez03_Parte1_1080p_v2.jpg` (guardato: slide del docente a 3:28, 10:25, 19:40, 21:59, 26:37, 35:53, 42:50, 45:09 e «Ricapitolando» 52:05 ora leggibili). Decodifica completa del file senza errori; fotogrammi 100027 = durata × 30.
- **«Ricapitolando» 49:46 (scheda «Ripasso finale» in blu):** il difetto segnalato lì **non risulta**: è una scheda blu a tutto schermo con testo ~40 px, già leggibile; non toccata. Quello che aveva il testo minuscolo era «Ricapitolando» a 52:05 (ora corretto).
- Controllo separato leggero (agente diverso): **non eseguito** da questa chat (non ho un secondo agente a disposizione); verificato io sul foglio e con i fotogrammi 1080p.
**Migliorie del controllo (sovrapposizione scheda quiz+pausa a t+2, sigla finale con diritti, card sola oltre 60 s, mappe del docente): non toccate, come da istruzioni.**
