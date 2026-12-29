# Storia III · Lez. 9 · Monarchie tra XIV e XV secolo · Parte 2 — rapporto di revisione

Video: `Storia_III_Lez9_Parte2_1080p_v2.mp4` (3 pezzi da 90 MB + sha256). Partenza: Vimeo 1254666603, rendition 1080p (file originale _v1 della pagina; il ramo `revisione-storia-III-lez09` non esisteva).

## Correzioni 28/12

### 1. Verifica di sbarramento: il video mostra le risposte — FATTO
Verificato sul 1080p: dopo la scheda «Quiz» (1628,1–1632,3 s, sosta VF a 1629,91 s) il video riproduceva le 10 domande a schermo, ognuna di 18 s, **tutte** con la risposta giusta evidenziata («✓ giusta») negli ultimi secondi (domande 1–10, da 1632,3 a 1812,3 s; la domanda 4 con «Giovanna d'Arco ✓ giusta», come segnalato; le domande 9 e 10 nel file avevano anch'esse la risposta). Le domande vere sono nella pagina (VF = 10 domande, soglia 80%).
Correzione: tolto l'intero tratto 1632,33 → 1812,65 s (180,3 s), tagli sulle schede (fine scheda «Quiz» / scheda vuota di transizione prima di «Fine della lezione»), nessuna voce del docente nel tratto (solo schede mute con suono di fondo a −41 dB). Dissolvenza di 0,4 s in video e audio sul punto di giunzione. Ricodificato solo il tratto di giunzione e la coda (da 1629,1 s alla fine); la testa (0–1629,1 s) è copiata senza ricodificare.
Effetto collaterale dichiarato: il suono `quiz.wav` della scheda «Quiz» (partito a 1629,9 s, lungo 3,3 s) ora si chiude con la dissolvenza di 0,4 s a 1632,3 s invece di terminare naturalmente (~1633,2 s): coda persa ≈ 0,9 s di un jingle, nessuna voce toccata.

### 2. Scheda vuota ≥15 s e sigla finale/intro «Compiti» mancanti — NON CONFERMATO, nulla da toccare
Sul file originale (1080p, misurati fotogrammi e audio):
- dopo la domanda 10 c'è: scheda di transizione ~2,7 s (con trans), «Fine della lezione» (~5 s, con audio), **sigla finale del kit** (identica a `kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4`: «GRAZIE PER L'ATTENZIONE», logo, avviso dei diritti, con il suo audio) a 1820,1–1828,5 s, poi scheda «Compiti» con jingle (1829–1834 s), poi i 4 compiti letti uno alla volta con bordo giallo e la riga finale «Svolgi i compiti qui sotto e premi Consegna…».
- Non esiste nessuna scheda blu completamente vuota di 15 s: le schede vuote sono transizioni di 0,5–2,7 s; silencedetect −45 dB/2,5 s sull'intero tratto: nessuna pausa muta oltre 2,5 s dopo il taglio (0 risultati).
- I tempi della segnalazione (30:03–30:43) non coincidono con il file (compito 1 a 30:35 nel _v1); probabile campionamento approssimato. La sigla del kit è già presente e coincide con la sigla del kit, quindi non l'ho aggiunta due volte.

## Soste e durata (per le pagine)
`soste_storia-III-lez09-p2.json` = {"Q3": 1007.38, "Q4": 1437.35, "VF": 1629.91}: invariate, tutte prima del taglio (VF verificata su fotogramma: scheda «Quiz» visibile a 1629,8 s). Durata nuova: 1717,83 s (era 1898,43). La pagina va aggiornata dalla master: `dur` e `CUES` (sottotitoli) sono nel `.vtt` consegnato, già spostati di −180,72 s dopo il taglio.
Nessun'altra sosta cade nel tratto tagliato.

## Timeline / scheda
`timeline_Parte2_v2.json` e `scheda_pubblicazione_Parte2_v2.json` rigenerati con la durata misurata sul file finale. **Limite:** la timeline originale (_v1) non era sul repository: l'ho ricostruita dalle soste/tappe della pagina (T3, Q3, T4, Q4, VF, FINE, COMPITI), non pezzo per pezzo.

## Sottotitoli
`.vtt` ricavato dai CUES della pagina, con i tempi dopo il taglio spostati di −180,72 s. Corretto «Capito» → «Compito». Restano alcune trascrizioni automatiche imperfette (es. «il lo scismo ad occidente», «i premi Consegna»): non bloccanti, non corretti.

## Compiti
`compiti.json`: 4 compiti presi da `compiti_lezioni.json` di gh-pages (già nel video letti con la voce Kore, invariati).

## Non verificato / residui
- Controllo da agente separato: non eseguito. Controllo rapido sul v2: ESITO OK (LUFS −16,0, picco −1,7, nessuna pausa muta, 1920×1080 30 fps, 185 MB); foglio dei fotogrammi guardato.
- Parti non toccate (Parte 1, 0–1629 s della Parte 2): nessun controllo nuovo.
- Jingle `quiz.wav` accorciato sulla giunzione: vedi punto 1.
