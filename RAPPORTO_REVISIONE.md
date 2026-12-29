# Storia V · Lez. 9 · Parte 2 — Correzioni 28/12

Video: `Storia_V_Lez09_Parte2_1080p_v3.mp4` (pezzi da 90 MB + sha256; ricomporre con `cat Storia_V_Lez09_Parte2_1080p_v3.mp4.part* > …`). Punto di partenza: Vimeo 1253130860, 1080p (il ramo `revisione-storia-V-lez09` non esisteva più).

## Correzioni 28/12
- **[P2 48:22-49:54] BLOCCANTE, 10 domande ripetute mute (92,4 s): FATTO.** Verificato sul 1080p: dopo la scheda «Verifica finale» (inizio ≈48:20, sosta VF a 2901,63 s) seguivano 10 schede «Domanda N di 10» con le opzioni A-D, mute (nessuna voce, nessun jingle), fino alla scheda «Grazie per l'attenzione». Tolto il tratto 2903,5 s → 2995,0 s (sul video originale). La verifica resta una sola scheda breve (come nelle altre lezioni): la sosta VF della pagina mostra il test; nessuna risposta sullo schermo.
  - Giunzione: scheda «Verifica finale» (ferma, in dissolvenza a nero, 1 s) → sigla finale «Grazie per l'attenzione» con avviso dei diritti → intro «Compiti» → Esercizi 1-4 → riga «Consegna». Nessun taglio a metà voce: il tratto tolto è tutto muto (la voce finisce a 2899 s con «…verifica finale»; l'audio ricomincia con il jingle della sigla a 2994,4 s, che resta intero).
  - Compiti 1-4 e riga «Svolgi i compiti qui sotto e premi Consegna: …» presenti (visti nel foglio e nei fotogrammi di giunzione).
  - Ricodificati solo ≈5,9 s (giunzione); il resto video copiato senza ricodificare. Audio rifatto in un solo passaggio AAC 192k 48 kHz sul montaggio (stessi campioni dell'originale, tagli nel silenzio).
- Test Excel «dentro il video»: le 10 domande erano un duplicato del test della sosta VF; secondo il CLAUDE.md (§3.4) la verifica sta nel video come sosta VF, come nelle altre lezioni. Non ho toccato la sosta.
- Durata: 3070,83 s → **2980,28 s** (−90,5 s). Tutti i tempi prima di 2903,5 s restano uguali; dopo, −90,5 s.

## Soste (`soste_storia-V-lez09-p2.json`)
Invariate (tutte prima del taglio): Q6 566,67 · Q7 970,6 · Q8 1488,83 · Q9 1739,13 · Q10 2446,5 · VF 2901,63. VF verificata con fotogramma (scheda «Verifica finale» visibile da ≈2899,8 s). Nuova durata pagina: 2980,28.

## Timeline e scheda
`timeline_Parte2_v3.json`, `scheda_pubblicazione_Parte2_v3.json`: **ricostruiti** (la timeline originale non è più sul repository): segnaposti T6–T10, Q6–Q10, VF, SIGLA, COMPITI dai tempi della pagina e dalle soste; durata misurata sul file finale. Mancano i segmenti D* del docente (non recuperabili): sottotitoli `.vtt` NON rifatti.

## Compiti
`compiti.json` (4 esercizi, testo preso dalla pagina).

## Controllo rapido (`controllo_rapido_*.json`, foglio fotogrammi)
1920×1080 30 fps, 299 MB, LUFS −16,x, picco −1,1; nessun nome del docente nel piè di pagina; nessuna schermata ferma oltre 3 min; nessuna pausa muta oltre 5,3 s. ESITO del programma «DA CORREGGERE» solo per 3 pause mute di 5,2–5,3 s sulle mappe (8:41, 23:58, 39:56): **preesistenti, MIGLIORIE non bloccanti**, non toccate. Il bloccante (pausa muta 92,4 s) non c'è più.

## Non fatto / non verificato
- Migliorie di A.md (glossario P2, mappe ferme 5,3 s, schede con una card, sigle) non toccate.
- Timbro, sincronismo, tagli del docente: non toccati (tagli solo nel muto).
- Parte 1 non toccata. Pagina gh-pages da aggiornare dalla master (durata 2980,28; compiti spostati di −90,5 s: Esercizio 1 ≈2909,4 s; didascalie CAP dopo 2995 s: −90,5 s).
