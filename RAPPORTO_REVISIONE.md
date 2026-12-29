# Storia III · Lez. 20 · L'assolutismo in Europa · Parte 2 · v2

## Correzioni 28/12
**Difetto BLOCCANTE** [P2 28:46] verifica di sbarramento con la risposta esatta evidenziata («giusta»).

- **Verificato sul file 1080p (Vimeo 1254664171):** la risposta esatta compariva evidenziata in verde con spunta e «giusta» in **tutte e 10** le domande (da 28:18 a 30:50), non solo nella 2. Ogni domanda restava prima senza soluzione e dopo circa 8 s mostrava la risposta. → **FATTO.**
- **Correzione:** tolto dal video tutto il tratto delle 10 domande con soluzione (da 28:29,0 a 30:50,5 del video v1, cioè 141 s). Resta la sola scheda «Verifica di sbarramento · Domanda 1 di 10» **senza risposta** (da 1699,9 s a 1709,0 s), che serve da sosta VF. Dissolvenza incrociata di 0,5 s verso il logo e la sigla finale. Il taglio cade su musica di sottofondo, mai su voce del docente o voce narrante (in quel tratto non c'è voce). Sigla finale con avviso diritti, intro «Compiti» e i 4 compiti sono rimasti identici, non toccati.
- **Soste:** `soste_storia-III-lez20-p2.json` = {"Q5": 774.06, "Q6": 1523.7, "VF": 1701.69}. Q5 e Q6 invariate (prima del taglio). VF = inizio scheda 1699,9 + 1,8, verificata con fotogramma (a 1701,69 la scheda mostra la domanda 1 senza risposta evidenziata).
- Durata v1 1926,79 s → v2 **1784,74 s** (53542 fotogrammi = 1784,741 × 30). Le pagine vanno aggiornate dalla master (durata e VF).

## Misure (controllo_rapido.py, ESITO OK)
1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, un solo file da 258 MB (pezzi da 90 MB + sha256). Picco −1,2 dBTP, nessuna pausa muta, nessuna schermata ferma oltre 3 min, nessun nome del docente nel piè di pagina. Foglio fotogrammi e json accanto al video.

## Cosa è stato verificato e cosa no
- Verificato: assenza di risposte evidenziate in tutto il tratto restante dopo il taglio (la scheda rimasta è la domanda 1 senza soluzione; fotogrammi a 1701,69 / 1707 / 1708,6); fine/inizio del taglio su fotogrammi a 0,1 s; conteggio fotogrammi.
- **Non verificato:** i quiz per argomento Q5 e Q6 (schede e domande) non sono stati riesaminati per eventuali spunte; LUFS non rimisurato (solo picco; il contenuto audio è invariato rispetto alla v1 −16,0); il resto della lezione non è stato toccato.
- **Sorgente:** il ramo `revisione-storia-III-lez20` non esisteva e non ci sono i file di montaggio: la v2 parte dal 1080p di Vimeo (transcodifica Vimeo del file consegnato), ricodificata una sola volta. Se la master preferisce partire dal master originale, serve quel file.
- **timeline_Parte2_v2.json / scheda_pubblicazione_Parte2_v2.json:** i tempi T5, T6 (78,95 e 839,89 s) sono quelli delle tappe della pagina; Q5, Q6, VF, COMPITI misurati sul video v2 con fotogrammi. La scheda non contiene le domande dei quiz (non ho il file `quiz_argomenti.json` della v1). La durata «VF» della timeline comprende la sigla finale (1710,9–1715,8 s).
- `compiti.json`: testi presi da `compiti_lezioni.json` della pagina (4 compiti).

## Residui (non bloccanti, non toccati)
Migliorie di A.md per Lez. 20 non toccate (carta piccola, compiti a ~26–28 px, ecc.). Il testo dei compiti sullo schermo non è stato ricomposto.
