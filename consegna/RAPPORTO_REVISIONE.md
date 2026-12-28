# Rapporto di revisione · Letteratura V · Giovanni Verga · Parte 1 (letteratura-V-lez05)

Video consegnato: `Letteratura_Lez5_Parte1_1080p_v2.mp4` (a pezzi da 90 MB, con sha256). Partito dal 1080p di Vimeo (id 1252938290), non dal 720p.

## Correzioni 28/12

### BLOCCANTE · pagine antologiche troppo piccole (T3, T5, T7, T8, T9, T10, T12) — FATTO (con i limiti sotto)
- Rifatte **61 scene** a pagina intera, solo nel riquadro della card: 31 di T3 (1197–1676 s), 8 di T5/T7/T8 (2437–2604 s), 22 di T12/T9/T10 (2660–3206 s). Le scene sono state riconosciute confrontando ogni fotogramma con le immagini del materiale del docente (release `mazzotti-letteratura-V`, `Letteratura_Lez5_videodispensa.pptx`, immagini a ~2000 px).
- Ogni pagina è ritagliata sul testo (via i margini bianchi), ingrandita a tutta larghezza della card e mostrata con **testo vero della pagina a passo di riga ≥ 40 px (corpo circa 31–33 px)** nelle 53 scene di testo; se non entra tutta, scorre piano dall'alto in basso per la durata della scena.
- Note laterali, note a piè di pagina (3 colonne) e domande sono su **una seconda schermata** della stessa scena, ingrandite a passo ≥ 40 px, dopo il testo. Dissolvenza tra le schermate 0,4 s.
- Tolti QR, «Audiolettura», «Analisi interattiva», «Entra nel testo» come già nel video di partenza.
- Il video non è stato rimontato: sono state ricodificate solo 3 finestre (1191,5–1677,6 s; 2433,3–2607,3 s; 2658,2–3207,3 s, tagli a keyframe, x264 veryfast CRF 19). Il resto è copiato senza ricodifica. **L'audio è copiato intatto dall'originale** (parole del docente non toccate). Tempi di inizio/fine e dissolvenze di ogni scena misurati sul video originale: durata e fotogrammi invariati (3559,913 s, 106796 fotogrammi), quindi **soste e quiz invariati: nessun `soste_*.json` necessario**.
- Il tratto che nel video di partenza era tagliato dal bordo della card (p. 17, ultima riga) ora è intero.
- **Limite, non risolto:** 8 scene (T3 intestazione 1197 s; T5 intestazione 2463 s; T7 intestazione 2557 s; T12 intestazione 2660 s; T9 intestazione 2920 s; T10 intestazione 3100 s, più 1665 s e 2751 s con passo 37 px) contengono i riquadri di presentazione dell'editore («Temi principali», brevi introduzioni a 2000 px di larghezza): sono righe lunghe di corpo piccolo non separabili senza riscrivere il testo, quindi restano a passo di riga 27–37 px (corpo circa 21–28 px). Sono testi dell'editore, non letti dal docente. Se la master vuole anche questi sopra i 30 px serve rifarli come testo digitato (rischio errori di trascrizione): da decidere.
- Non verificato: l'accoppiamento scena↔immagine è automatico (confronto di immagini, errori bassi e ordine crescente); controllati a occhio solo 20 scene circa. L'agente separato leggero del §11 **non è stato eseguito** da me.

### MIGLIORIE (non toccate, fuori dal compito)
- Schede «Schema di ripasso» bianche (28:25, 33:22), finale senza compiti letti/sigla finale con diritti, mappa compressa 55:37: **non fatto**. `compiti.json` con i 4 compiti della pagina è allegato per la master.

## Controlli
- `controllo_rapido.py` sul video finale: vedi `controllo_rapido_*.json` e `foglio_fotogrammi_*.jpg` (esito riportato in fondo).
- Fotogrammi = durata × 30: 106796 = 3559,913 × 30 OK. Peso 360 MB (< 400). Audio identico all'originale (copia).
- NON verificato (non di mia competenza qui): tagli a metà frase, sincronia labiale, timbro, voci Kore (invariati rispetto al video di partenza).

## Esito controllo rapido (sul video finale v2)
`controllo_rapido.py` arrivato in fondo: **ESITO OK** — LUFS −16,4, picco −1,4 dBTP, nessuna pausa muta, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, 1920×1080 30 fps, 359 MB. Foglio dei fotogrammi guardato: le pagine antologiche a 21:00, 23:29, 25:57, 40:47, 43:15, 45:44, 48:12, 50:40, 53:09 ora hanno il testo grande; la scheda delle note a 21:00 mostra le note laterali ingrandite. Restano come prima (migliorie): schede di ripasso bianche, finale senza compiti.
Nota: a 45:44 la prima riga della schermata in scorrimento è tagliata a metà: è il tratto di testo che scorre (effetto voluto dello scorrimento, non un taglio della card).
