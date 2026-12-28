# RAPPORTO REVISIONE · Letteratura V · Lez. 12 · Parte 1 (tag letteratura-V-lez12)

## Correzioni 28/12 — STATO: **NON CONSEGNATA** (manca la voce COMPITI della master)

Video di partenza: Vimeo 1252951394, rendition 1080p (1920×1080, 30 fps, 3328,2 s, 311,5 MB). Non è stato usato il 720p.
Il ramo `revisione-letteratura-V-lez12` non esisteva: creato ora, **senza video** (il video nuovo non può ancora essere chiuso).

### 1. Durata Vimeo 3328,2 s ≠ pagina 3398,2 s — VERIFICATO: è vero; **non ancora corretto**
- Il video Vimeo è davvero più corto: finisce a 55:28 con la coda dei compiti troncata.
- Differenza con la pagina: 3398,17 − 3321,6 (fine della sigla finale) = **76,6 s**, cioè la durata che avrà la coda compiti con voce. Quando la coda è montata, il video dovrebbe tornare vicino ai 3398 s. La durata esatta si misura sul file finale (dipende dalla voce).
- Altra differenza trovata, **non nei bloccanti ma che la master deve sapere**: i tempi della pagina (`stops`, `tappe.top`, `CUES` dei sottotitoli) vengono da un montaggio diverso da quello su Vimeo, che ha **14 s in più per ogni argomento** (Q1 +14, Q2 +28, Q3 +42, Q4 +56, Q5 +70 s; vedi `tappe_*.json`). Quindi anche i **sottotitoli della pagina (CUES) non sono in sincrono** col video dall'argomento 1 in poi. Il `.vtt` sul video finale **non è stato fatto** (serve trascrizione dell'intera Parte; non era nei bloccanti): da rifare sul video finale.

### 2. Soste Q1–Q5 e VF — **FATTO** (file `soste_letteratura-V-lez12-p1.json`)
Tempi = inizio scheda quiz/verifica + 1,8 s, misurati sul video 1080p (inizio scheda = inizio della dissolvenza, confermato dallo scatto del jingle quiz.wav a +0,5 s per correlazione audio, e da un fotogramma a −0,15 / +0,15 / +1,8 s per ognuna):
`Q1 615,29 · Q2 1109,39 · Q3 1690,16 · Q4 2363,29 · Q5 3122,94 · VF 3313,87`
Sono validi anche per il video finale: la coda nuova comincia a 3321,6 s, dopo la verifica. La pagina non è stata toccata.
Anche le schede quiz degli argomenti 1–4 ci sono (il controllo le dava come «non verificate»): il quiz è blu scuro con scatto a +0,5 s.

### 3. Compiti tagliati — **PARZIALE: tutto pronto, manca solo la voce**
- Verificato: i compiti sulla pagina (`CT.ap`) sono le **4 domande del docente**; sulla scheda del video c'erano invece titoli riassuntivi. Nel video c'erano anche già l'intro «Compiti» (≈3,5 s) e la scheda esercizi, ma muti e senza le domande.
- Fatto: testo per la voce **COMPITI** (le 4 domande del docente in fila, senza virgolette, più la riga «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti») aggiunto a `scambio/letteratura-V-lez12/testi_voci.json` sul ramo `voci-letteratura-V-lez12` (commit 1d44bf1) e richiesta alla master con `stato.py --serve_master`. **COMPITI.wav non è arrivata.**
- Fatto: la coda è costruita e provata con una voce finta (solo per provare il montaggio, non è nel video): sigla finale → intro «Compiti» 3,6 s con `trans.wav` e `titolo.wav` → due schede con 2 card ciascuna (testo 40 px, fondo blu scuro animato, card in corso con bordo e pallino gialli, le altre attenuate) → scheda di chiusura. Ogni compito è tagliato nel silenzio e separato da 0,9 s; la scheda cambia nelle pause; dissolvenza 0,3–0,5 s; nessun silenzio oltre 2,5 s; voce a −16 LUFS con dissolvenze di 30 ms.
- Già codificato: video da 0 a 3321,6 s (x264 veryfast CRF 19) e audio, in `/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez12/` (`partA.mp4`, `audioA.wav`).
- Per finire, quando c'è COMPITI.wav (circa 10 min): `python3 -I strumenti_correzione/finalizza.py COMPITI.wav lavoro/` — trascrive la voce, trova gli inizi dei compiti, monta, produce `Letteratura_Lez12_Parte1_1080p_v2.mp4`, `timeline_Parte1_v2.json`, `scheda_pubblicazione_Parte1_v2.json`. Poi: pezzi da 90 MB + sha256, `controllo_rapido.py`, foglio fotogrammi, confronto parola per parola della voce con il testo.

### Controlli
- `controllo_rapido.py`: **NON ESEGUITO** (non c'è ancora il video finale).
- Agente separato: **NON ESEGUITO**.
- Parole del docente: non toccate (video originale ricodificato identico fino a 3321,6 s; modificata solo la coda).
- Non verificato: tagli a metà frase, sincrono labiale, pronuncia (non erano nei bloccanti, il materiale non è stato toccato).

### Cosa serve dalla master
1. Generare **COMPITI** (testo già su `voci-letteratura-V-lez12`) e caricarla in `scambio/letteratura-V-lez12/vox/COMPITI.wav`.
2. Poi riprendere da «Per finire» qui sopra; la pagina va aggiornata con le soste del file json (e con `tappe`/`top`).
3. Decidere sui sottotitoli (`CUES` della pagina fuori sincrono).

### Migliorie non toccate (come da istruzioni)
Pause mute 2,5–3,1 s, slide con 5 card, schede «Parole chiave» piccole, «Prof. Giorgio Mazzotti» nel piè di pagina.
