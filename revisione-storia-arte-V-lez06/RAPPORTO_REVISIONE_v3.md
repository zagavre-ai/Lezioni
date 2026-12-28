# RAPPORTO · Storia dell'arte V · «Simbolismo e Art Nouveau» · Parte 1 · v3 (Correzioni 28/12)

File: `Storia_arte_V_Lez6_Parte1_1080p_v3.mp4` (5 pezzi da 90 MB, sha256 nel file `.sha256`; 1920×1080, 30 fps, 3503,13 s, 359 MiB). Rifatte SOLO le scene M1 e M2 (le due mappe); tutto il resto è copiato dal v2 senza ricodificare (taglio sui fotogrammi chiave 3088,7 s e 3391,3 s).

## Correzioni 28/12
1. **Durata Vimeo 3505,6 s ≠ pagina 3332,5 s (BLOCCANTE).** VERIFICATO: il file del ramo (`_v2`, sha256 ceeda88b…) dura 3505,5 s = come Vimeo. Quindi il video su Vimeo è giusto (era il v2) e **la pagina gh-pages è rimasta alla versione vecchia (3332,5 s)**. Non ho toccato la pagina: **la master deve aggiornare la pagina** (durata e soste) col video v3 (3503,13 s) e i tempi di `soste_storia-arte-V-lez06-p1.json`.
2. **Soste Q1–Q5 e VF su schede sbagliate (BLOCCANTE).** Stessa causa (pagina vecchia). Tempi giusti sul v3, ognuno verificato con un fotogramma (scheda blu «Quiz N» / «Verifica finale – Verifica di sbarramento»): `{"Q1":679.5,"Q2":1258.0,"Q3":1924.6,"Q4":2524.5,"Q5":2941.5,"VF":3390.7}` (inizio scheda + 1,8). Q1–Q5 valgono anche per il v2; solo VF cambia (v2: 3393,1) perché le mappe ora sono 2,4 s più corte.
3. **Mappe illeggibili/tagliate (BLOCCANTE).** Rifatta la camera delle due mappe (stesse mappe vettoriali, stesse parole, colori BES con legenda, ramo per ramo con la stessa voce Kore M1_MAPPA/M2_MAPPA, riquadro in corso giallo): per ogni passo la camera cerca l'inquadratura che tiene intero il riquadro letto (con 50 px di margine), scala tra 0,95 e 1,3 (testo ≥ 34 px) e riduce al minimo i riquadri già comparsi tagliati dal bordo. Tempi dei riquadri ricalcolati sulla voce vera (trascrizione + allineamento). Immagini delle mappe riprese dai PDF delle mappe v2 (≤1400 px).
   - **NON risolto del tutto:** durante lo zoom-out finale e nella mappa intera (4,0 s, concessa dalla master il 22/11) le scritte restano piccole (la mappa M1 è larga 5150 px, M2 3800 px: a schermo intero stanno a circa 0,35–0,5×). Nei passi intermedi qualche riquadro già mostrato resta comunque tagliato dal bordo dello schermo come contesto. Per avere la mappa intera a ≥34 px bisognerebbe cambiarne la struttura (non fatto, «stessa struttura del docente»).
   - Verificato a vista su fotogrammi a metà passo (M1: 8 passi campione; M2 non guardato passo per passo oltre ai fotogrammi di giunta).
4. **Pause mute sulle mappe (miglioria).** La mappa intera ora compare mentre la voce finisce e dura 4,0 s in tutto, di cui solo 2,4 s muti (<2,5 s). Durate: M1 176,64 s (prima 177,83), M2 123,56 s (prima 124,77).

## Misure / non verificato
- Codifica scene nuove: x264 veryfast, CRF 28 (come nel v2 per le mappe), AAC 192k 48 kHz; resto invariato. Peso totale 375 MB < 400.
- Fotogrammi e durata: 105093 fotogrammi / 3503,132 s.
- `controllo_rapido.py` sul v3: **NON arrivato in fondo** (macchina molto carica, OCR lento, oltre 2 ore). Nessun esito dichiarato; foglio e json non consegnati. Sul v2 l’unico difetto era le 2 pause mute sulle mappe, ora <2,5 s.
- NON verificato: audio/LUFS del v3 (fuori dalle scene M1/M2 identico al v2: −16,4 LUFS); nessuna ricodifica delle parti del docente; sottotitoli `Storia_arte_V_Lez6_Parte1_v3.vtt`: cue dopo le mappe spostati di −2,4 s; dentro M1/M2 la voce è risincronizzata sulla nuova durata ma non ricontrollata (ASR non rilanciato sul v3).
- timeline e scheda v3: `timeline_Parte1_v3.json`, `scheda_pubblicazione_Parte1_v3.json`; `compiti_v3.json` = v2 invariato.
- Sorgenti modificati delle mappe: `sorgenti_mappe_v3/` (tpl.html, build_maps.py).
