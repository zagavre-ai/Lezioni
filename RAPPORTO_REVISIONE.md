# Storia V · Lez. 6 · Il primo dopoguerra (1919-1925) · Parte 1 · video `_v2`

## Correzioni 28/12 (controllo finale A)
**Difetto BLOCCANTE · testo delle slide troppo piccolo, 4 card per slide, glossario minuscolo (P1 3:15-47:00 e 48:45).**
- **Verificato prima**, sul file 1080p di Vimeo (1253099665, 3120,83 s, 93625 fotogrammi): il difetto è **vero**. Card a ~28 px, 4 card insieme in 7 slide su 8 (la 8ª ne ha 3), glossario a ~24 px.
- **Non c'era il ramo `revisione-storia-V-lez06`**: parto dal video della pagina (Vimeo 1080p), come da istruzioni. Testi delle card presi dalle slide originali del docente (release `mazzotti-storia-V`, `SLIDE/LEZIONE 6.pdf`), identici alle parole già nel video.
- **Fatto:** rifatte le 8 slide del docente (arg. 1-8) con card a **40-42 px** (Figtree, titolo della card in grassetto), **massimo 3 card per slide** (le slide da 4 card sono divise in due schermate 1-2 / 3-4, con i numeri originali; la slide da 3 resta unica), card intere alte quanto il testo, card in corso con bordo giallo e pallino giallo, le altre attenuate.
- **Tempi di accensione:** misurati sul video precedente (4 fotogrammi al secondo, ±0,25 s) e riportati uguali; la schermata cambia solo quando si accende la prima card della coppia successiva. Nell'argomento 2 il docente passa dalla card 4 alla 3: rispettato. Titolo, riquadro del docente, fascia gialla, «Parole chiave» (evidenziate in sincrono con le card), piè di pagina e audio sono quelli del video precedente.
- **Glossario (8 voci, non 7)** rifatto a **36 px** (era ~24) su pannello scuro, con la riga in giallo agli stessi istanti di prima (2916,5 / 2948,8 / 2957,3 / 2964,3 / 2971,3 / 2978,8 / 2985,5 / 2992,5 s). Le righe lunghe vanno su due righe.
- **Montaggio non rifatto:** ricodificati (x264 veryfast CRF 19) solo i 9 tratti toccati (8 slide + glossario, circa 31 min); il resto del video è copiato senza ricodifica; audio copiato dal file originale. **Durata identica: 3120,83 s, 93625 fotogrammi = durata × 30.** Peso 276 MB (< 400). Decodifica completa senza errori. Nessun pezzo del docente tagliato o spostato → **le soste (Q1-Q8, VF) e la timeline non cambiano**: non serve `soste_*.json`.
- **Controllo rapido sul `_v2`** (`controllo_rapido_*.json`, foglio fotogrammi): 1920×1080 30 fps, nessun nome nel piè di pagina, nessuna scheda con fasce, nessun errore su card/testo. Esito «DA CORREGGERE» **solo per le migliorie non toccate** (sotto). Fotogrammi guardati a 5:12 (312 s), 16:40, 20:35, 35:50, 41:30, 45:00, 48:40, 49:45: card leggibili, max 3, riquadro e colonna destra intatti.

## Limiti / cosa non è uguale a prima
- Nei ~0,3 s di dissolvenza all'inizio e alla fine di ogni slide il nuovo riquadro delle card entra/esce in dissolvenza sopra la vecchia slide (si può intravedere la vecchia per un attimo).
- Le card sono accese ai tempi misurati ogni 0,25 s sul video vecchio; la corrispondenza frase-voce non è stata riascoltata (non verificato).
- Le card dell'arg. 7 non mostrano la card 1 accesa (nel video vecchio non lo era).
- **Non rifatti** (migliorie, come da istruzioni): 35 pause mute 2,5-4,2 s; schermata identica 8:00-11:48 (carta d'Europa); copertina senza «(1919-1925)» nel titolo; approfondimenti animati assenti; sigla finale con diritti; carte piccole. Dispensa e PDF mappe non toccati (non ho la dispensa di questa lezione sul repository: va rifatta dalla master/chat di produzione con le nuove slide se serve).
- `timeline_Parte1.json` / `scheda_pubblicazione_Parte1.json`: non rigenerati, perché durata, schede e soste sono identiche e il ramo di consegna precedente non esiste (nessun file di partenza); la pagina resta valida così com'è.
- Controllo separato leggero con un agente diverso: non eseguito (nessun secondo agente disponibile).

## File
`Storia_V_Lez06_Parte1_1080p_v2.mp4.parte_00..03` + `.sha256` (ricomporre con `cat`), `compiti.json` (4 compiti dalla pagina), `controllo_rapido_*.json`, `foglio_fotogrammi_*.jpg`.
