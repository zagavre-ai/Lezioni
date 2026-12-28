# RAPPORTO_REVISIONE · Letteratura V · Lez. 14 «Luigi Pirandello» · Parte 2

## Correzioni 28/12

Base di partenza: video della pagina (Vimeo 1253052735), scaricato a **1080p** (1920×1080, 30 fps, 2826,987 s). Il ramo `revisione-letteratura-V-lez14` non esisteva. Il sorgente originale del montaggio non c'è: il file di partenza è la codifica Vimeo (video circa 0,58 Mbit/s, audio AAC 189 kbit/s).

### Bloccante · mappa del professore (P2 42:12–43:34): FATTO
Il difetto era vero. Controllato sul video: dalla scheda quiz (41:27) la mappa va da 41:29,3 a 43:34,3 (nel video originale 2489,2–2614,3 s). Fondo blu scuro, riquadri scuri con testo chiaro, legenda minuscola, mappa intera con scritte di circa 4–5 px (720p) e titolo «MAPPA CONCETTUALE · LUIGI PIRANDELLO».

Cosa ho fatto:
- **Ridisegnata** la mappa del docente (`MAPPE/LEZIONE 14.pdf`, release `mazzotti-letteratura-V`) in HTML/SVG nitido a 1920×1080, **fondo bianco**, riquadri pastello con **bordo pieno colorato**, testo **blu notte**, frecce blu notte, caratteri Figtree e Bricolage Grotesque del kit. Colori BES (5): pesca = concetto centrale, celeste = date e sequenze (la vita), paglierino = parole chiave (rami e tematiche), menta = esempi e opere, lilla = conseguenze (ironia, umorismo, crisi delle certezze).
- **Legenda grande** in alto a destra (30 px, 5 voci in colonna, sempre visibile).
- **Parole identiche a quelle del docente**, riquadro per riquadro, stessa struttura e stesse ramificazioni (centro → vita / introduce in letteratura / tematiche / opere → novelle, romanzi, testi teatrali, saggi). Unico ritocco: una virgola dopo «poi Roma» nel riquadro del 1886 (come già nella versione precedente). Le date delle opere, che nella mappa del docente stanno su una riga piccola sotto il titolo, sono sulla stessa riga del titolo (stesse parole).
- **Costruzione ramo per ramo con la voce Kore già esistente `R1`** (la stessa del video precedente, non rigenerata; offset misurato per correlazione: R1 comincia a 2489,633 s): ogni riquadro compare quando la voce comincia a dirlo e resta **giallo con bordo spesso** finché la voce parla. Tempi presi dalla trascrizione di R1 (sherpa-onnx).
- **Testo da 34 a 42 px** (nessuna scritta sotto 34 px). Siccome i ~30 riquadri non entrano a 34 px in una sola schermata, la mappa è divisa in **5 schermate** che seguono l'ordine della voce, con il centro sempre presente: (1) la vita, 1867–1903; (2) la vita, dal 1903 al 1936 + «introduce in letteratura»; (3) tematiche; (4) opere: novelle e romanzi; (5) opere: testi teatrali e saggi. Tra una schermata e l'altra dissolvenza di 0,3 s, nessun taglio secco.
- **Mappa d'insieme** finale (6ª schermata) **ferma 4,0 s** (43:30,3–43:34,3), prima della dissolvenza verso il glossario. **Limite dichiarato:** non entra tutta a 34 px; l'insieme mostra centro, i quattro rami, e per ogni ramo solo i riquadri di secondo livello (vita: primo e ultimo riquadro; tematiche: i 3 riquadri; opere: novelle, romanzi, testi teatrali, saggi; ironia/umorismo/crisi). Le parole sono quelle del docente, ma non sono tutti i riquadri.
- **Titolo**: la mappa del docente non ha la domanda come titolo. Ne ho scritta una con le sue parole: «**Che cosa sappiamo di Luigi Pirandello: la vita, le tematiche e le opere?**» — da confermare alla master.
- Dissolvenze di ingresso (dalla scheda quiz) e uscita (verso il glossario) di 1 s e 0,8 s, nello stesso punto delle precedenti.
- **Audio non toccato** (copia della traccia originale): voce R1, trans.wav e jingle restano dove erano; la durata e i fotogrammi sono identici (84808 fotogrammi = 2826,933 s), quindi **le soste della pagina non cambiano** (nessun `soste_*.json` necessario).
- **Ricodificato solo il tratto toccato**: 129,1 s (3873 fotogrammi, da 2487,267 a 2616,367 s) in x264 veryfast CRF 19, profilo High 4.2, yuv420p, bt709; il resto del video è copiato senza ricodificare (giunzioni su fotogrammi chiave).
- Sorgenti per rifare le schermate: `mappa_sorgenti/` (schermate.py, rend.py, build.py, assembla.py) e `mappa_schermate/` (PNG delle 6 schermate).

### Migliorie (non toccate, salvo nella scena rifatta)
- Piè di pagina «Prof. Giorgio Mazzotti» (P1 e P2): non toccato (nella mappa rifatta il piè dice solo «LETTERATURA ITALIANA V» e «Pagina N»).
- Pausa muta 4,4 s sulla mappa intera: ora la mappa d'insieme resta ferma 4,0 s (voce finita a 43:30,0).
- Tutte le altre migliorie dell'esito (spiegone P2, verifica finale con carattere a spaziatura fissa e fasce, intro «Compiti», copertina a testo piccolo, pagine del libro, P1): **non fatte**.
- Parte 1: **non toccata** (nessun bloccante).

### Verificato / non verificato
- Verificato guardando i fotogrammi del video nuovo: ingresso, 5 schermate, insieme, uscita, e la sincronia delle evidenziazioni con la voce in 9 punti.
- Controllo rapido: vedi sezione sotto.
- **Non verificato**: tagli a metà frase, sincrono labiale e il resto del video (non toccati, copia identica); pronuncia di R1 (voce già approvata dalla master nel video precedente); la dispensa/PDF mappe (non fa parte di questa correzione: se serve il PDF della mappa nuova, va rigenerato).
- Titolo-domanda della mappa: da approvare.

### Controllo rapido (`controllo_rapido.py`, arrivato in fondo) — ESITO: **DA CORREGGERE** (non OK)
File: `controllo_rapido_Letteratura_Lez14_Parte2_1080p_v2.json`, `foglio_fotogrammi_Letteratura_Lez14_Parte2_1080p_v2.jpg` (guardato: 42:12 e 43:30 mostrano la mappa nuova).
Misure: 1920×1080 30 fps, 47,12 min, 259 MB, LUFS −16,8, picco −2,4 dBTP, nessuna schermata identica oltre 3 min, titolo in copertina 2/2 parole.
Errori segnalati, **tutti MIGLIORIE già presenti nel video di partenza e fuori dal bloccante** (non toccati, perché la regola è correggere solo il bloccante):
1. pause mute 43:29 (4,4 s) e 45:23 (4,2 s): la prima è la mappa d'insieme (voce finita, schermata ferma 4,0 s come da regola, più la dissolvenza); la seconda è la scheda della verifica finale;
2. «Prof. Giorgio Mazzotti» nel piè di pagina (128 fotogrammi);
3. scheda con fasce sopra e sotto a 45:30 (verifica finale).
Quindi **non posso scrivere «ESITO OK»**: la master deve decidere se pubblicare (sono non bloccanti, §12).
Controllo separato da un agente diverso: non eseguito.

### Consegna
- `consegna/letteratura-V-lez14/Letteratura_Lez14_Parte2_1080p_v2.mp4.parte_00..02` (90 MB) + `.sha256` (ricomporre con `cat`).
- timeline_Parte2_v2.json e scheda_pubblicazione_Parte2_v2.json (generata con `scheda_da_timeline.py` sul video finale, con `t_verifica` = 2724,3 s). La timeline è ricostruita dalla pagina (non c'era la timeline originale) e contiene i tempi della pagina: invariati.
- Soste: invariate (stessa durata e stessi tempi), nessun `soste_*.json`.
- `compiti.json`: non pertinente (compiti non toccati). `.vtt`: **non rigenerato** (il testo parlato non è cambiato; i sottotitoli precedenti restano validi, ma non li ho a disposizione).
- Parte 1: nessuna modifica.
