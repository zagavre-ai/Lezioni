# RAPPORTO_REVISIONE · Letteratura V, lez. 13 (Italo Svevo) · Parte 2

## Correzioni 28/12
Difetto BLOCCANTE (controllo A.md, P2 54:36): **compiti non nel video**.
- **FATTO.** Video di partenza: 1080p da Vimeo (id 1252999861, 324 MB), mai il 720p. Tutto il video fino a 54:24,7 (3264,7 s) è copiato senza ricodifica; è stato ricodificato solo il finale (dalla scheda «Fine della lezione» in poi) con gli stessi parametri (x264 veryfast CRF 19, AAC 192k 48 kHz, 1080p 30 fps). La scheda muta «I compiti della lezione / Rispondi e premi Consegna» (3275,3 s, 3 s, senza voce) è stata tolta e sostituita da:
  1. **intro «Compiti»** (circa 4 s, blu scuro a tutto schermo, Figtree/Bricolage, logo Telesio) con jingle `titolo.wav` e `trans.wav` (kit/suoni) e dissolvenza di 0,3 s; la voce dice «Compiti. Leggi con calma ogni consegna.»;
  2. **i 4 compiti del docente** (testo di `CT.ap` della pagina p2, parole esatte), uno alla volta in una card con bordo giallo e pallino giallo (testo 52 px, una card per compito, ogni compito 17–19 s), con `trans.wav` e dissolvenza di 0,3 s a ogni cambio;
  3. **voce Kore `COMPITI`** (voci-letteratura-V-lez13, vox/COMPITI.wav, 82,4 s, 6 frasi, già controllata «6/6 frasi» in ESITI.txt) con dissolvenza di 30 ms ai bordi; i compiti sono letti con «Primo./Secondo./Terzo./Quarto.» come nel testo voce approvato; i tempi di ogni card sono presi dalle pause della voce, la card compare 0,35 s prima del numero;
  4. **chiusura**: scheda «I compiti della lezione» con la riga a voce e sullo schermo «Svolgi i compiti qui sotto e premi «Consegna»: arrivano al docente nel tuo quaderno dei compiti.», poi dissolvenza a nero.
- Nessun nome del docente (né voce né schede). Nessuna voce nuova richiesta alla master: la voce COMPITI era già giusta.
- Durata: 3278,5 s → **3358,7 s** (+80,2 s); 100761 fotogrammi = 3358,7 × 30; 313 MB. **La pagina va aggiornata dalla master**: `CFG.dur` 3278.4 → 3358.7. Le soste non cambiano (Q4 3078,13, VF 3261,33: il video prima del finale è identico al precedente), quindi nessun `soste_*.json`.
- La pagina dopo il video apre i compiti da svolgere (CT.ap): invariata.

## Misure
- `controllo_rapido.py` sul video finale: **ESITO OK** (arrivato in fondo; 1920×1080 30/1, 313 MB, −16,2 LUFS, picco −1,5 dBTP, nessuna pausa muta > 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma > 3 min, titolo in copertina 2/2). Foglio fotogrammi guardato: a 54:48 si vede la card «Compito 1 di 4».
- Finale (da 3262 s): LUFS −16,2; pause mute più lunghe 1,5 s (silencedetect −50 dB, d ≥ 1 s).

## Non verificato / limiti
- Il controllo dell'agente separato (§11) **non è stato fatto**: l'ha fatto lo stesso agente che ha montato il finale.
- La voce COMPITI non è stata riascoltata né ritrascritta da me (nessuna trascrizione disponibile in questo ambiente): mi affido all'esito della master (6/6 frasi). Il nome «Una vita, Alfonso Nitti» è letto come nel testo voce; sullo schermo restano le parole del docente (con parentesi).
- Bordi della voce (ultimi 50 ms < 0,03) non misurati; applicata dissolvenza di 30 ms.
- Sottotitoli `.vtt`: tutti i cue della pagina fino al finale + 10 cue nuovi per i compiti con tempi presi dalla voce (cue lunghi divisi alle frasi): tempi dei cue nuovi approssimati, da rigenerare sul finale se serve.
- `timeline_Parte2_v2.json` e `scheda_pubblicazione_Parte2_v2.json` **ricostruiti** dalla `CFG` della pagina gh-pages: la timeline/quiz_argomenti originali non sono su nessun ramo (il ramo `revisione-letteratura-V-lez13` non esisteva). Il blocco `quiz` non è riscritto (resta quello della pagina).
- Controlli bloccanti già verificati dal controllo A (tagli a metà frase, sincrono, voci Kore del resto della Parte) non rifatti: il resto del video è identico bit per bit al precedente.
- Le MIGLIORIE (pillole piccole P1, nome docente in 1 fotogramma P1, glossario con «[GLOSSARIO]», spiegone debole, scheda bianca 51:21, piè di pagina mappa, pagine del libro con testo piccolo) **non sono state toccate**. Parte 1: nessun bloccante, nessuna modifica.

## Pezzi
`Letteratura_Lez13_Parte2_1080p_v2.mp4.parte_00…03` (90 MiB l'uno) + `.sha256` (pezzi e file intero). Ricomporre con `cat …parte_0* > Letteratura_Lez13_Parte2_1080p_v2.mp4`.
