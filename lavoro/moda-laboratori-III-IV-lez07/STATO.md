# Stato lavoro · lez07 Confezionamento (21/12)

## Struttura decisa
- Parte 1: sigla · copertina (voce B_BENVENUTO, poi intro della prof frasi 0-1) · argomenti 1-3 (A1 confezionamento industriale, A2 punti di cucitura e cuciture, A3 macchine e automazione) · sigla finale.
- Parte 2: sigla · SPIEGONE · argomenti 4 (componenti, senza mappa: la mappa 4 della prof è unica e va in fondo all'arg. 5) e 5 (ciclo e qualità, mappa 4) · glossario · ripasso finale · mappa finale · verifica (10 domande xlsx) · sigla finale · intro Compiti · COMPITI.
- Mappe: 4 della prof (A1, A2, A3, A5=mappa 4). Il titolo è una domanda scritta da me con parole sue (dichiarato nel rapporto). Mappa finale (FIN) fatta con i titoli delle sue 4 mappe.

## Pipeline (cartella /home/user/w, copiata in lavoro/<tag>/b)
- `trascr.json` → `frasi.json` (frasi con tempi); `cards.py` (correzioni ASR + card); `prof.py` (pezzo della prof: card, tondo 270 px, pause >1,2 s a 0,6 s solo tra frasi, audio highpass 80 + afftdn); `runall.py` elenca i pezzi (indici di frase).
- `scenes.py` / `scene_list.py` / `mappe.py`: schede blu, quiz, pillole, approfondimenti, glossario, compiti, spiegone, verifica, mappe BES. Tutto usa le voci in `/home/user/w/vox/NOME.wav` se ci sono, altrimenti durata stimata (segnaposto).
- `parte.py`: assembla una Parte (trans.wav a ogni giunzione, -16 LUFS, una sola codifica CRF 19).
## Da fare con le voci (arrivano sul ramo voci-<tag>, cartella vox/)
1. copiare le voci in /home/user/w/vox, trascriverle (`vNOME.words.json` = [[t,parola]]), confrontare col testo, bordi <0,03.
2. rigenerare: `scene_list.py titoli quiz pillole approf mappe fine spiegone`, copertina, copertina+intro prof.
3. assemblare le due Parti, vtt, timeline, scheda, dispensa, controllo_rapido, agente separato, rapporto.
