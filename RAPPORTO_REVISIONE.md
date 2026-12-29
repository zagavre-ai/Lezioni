# Storia III · Mondi in trasformazione · Parte 1 · v2

## Correzioni 28/12

### BLOCCANTE · verifica di sbarramento con le risposte segnate nel video (P1 59:37–62:44)
- **Verificato sul file 1080p** (Vimeo 1253574685, rendition 1080p): dopo la sosta VF le domande 1–10 comparivano in sequenza (circa 18 s l'una) e **tutte e 10** mostravano la risposta corretta («✓ giusta», le altre opzioni attenuate). La 10 compariva prima senza segno (62:26) e poi con la soluzione (62:38). Difetto confermato per tutte le domande.
- **Fatto:** tolto dal video tutto il tratto delle domande con le soluzioni: da 59:39,6 a 62:39,5 del video vecchio (180 s). Resta la scheda blu «Verifica di sbarramento · Quiz» («servono almeno 8 risposte giuste su 10») con il suo jingle; la sosta VF resta a 3577,13 s (inizio scheda 3575,33 + 1,8, verificato con fotogramma: titolo e testo della scheda visibili). Le domande della verifica restano solo nella pagina, senza risposte.
- Il taglio cade dentro la scheda blu, non in una frase del docente (nel tratto non c'è voce del docente né Kore: solo il tic-tac e la scheda). Sfumatura incrociata di 0,3 s su video e audio. Dopo il taglio: «Fine della lezione», sigla finale con avviso dei diritti, intro «Compiti», 4 compiti con voce Kore e riga finale: invariati.
- Tecnica: copia senza ricodifica di 0–3576,37 s e dal 3762,43 s in poi; ricodificati solo 5,9 s attorno al taglio (x264 veryfast CRF 19, 1080p30). Audio rifatto in un solo passaggio AAC 192k 48 kHz (necessario per tagliare e sfumare senza click).
- Nuova durata: **3674,52 s (61,24 min)**, 110235 fotogrammi (= 3674,5 × 30). Prima 3854,71 s. **La pagina deve aggiornare `dur` a 3674,52.** Le soste Q1–Q6 e VF non cambiano (sono tutte prima del taglio): `soste_storia-III-lez04-p1.json`.

### Non toccato (migliorie)
Scheda blu vuota prima del quiz 3 (25:25), card che sfiora il piè di pagina (12:02), schermata ferma 28:06–30:47: non bloccanti, non corretti.

## Misure (controllo_rapido.py): ESITO OK
1920×1080 30 fps, 345 MB, −16,0 LUFS, picco −1,4 dBTP, nessuna pausa muta oltre 2,5 s, nessuna scheda con fasce, nessun nome del docente nel piè di pagina, nessuna schermata ferma oltre 3 min, titolo copertina 2/2 parole. Foglio dei fotogrammi guardato: schede blu a tutto schermo, piè di pagina solo «STORIA III · Pagina N», riquadro 4:3 con fascia gialla. Decodifica integrale del file senza errori.

## Cosa non è stato fatto / non verificato
- **`timeline_Parte1.json` originale non esiste su nessun ramo**: `timeline_Parte1_v2.json` è ricostruita da `CFG` della pagina (inizio argomenti, schede quiz = sosta − 1,8, VF) più «Fine della lezione» (3582,3) e sigla finale (3591,5) misurate sul video nuovo; non contiene gli altri pezzi. `scheda_pubblicazione_Parte1_v2.json` è generata da questa con la durata misurata; i titoli dei quiz sono quelli delle tappe.
- **Sottotitoli `.vtt`**: non c'era un .vtt su nessun ramo, quindi non rigenerati. I tempi dopo 3579,3 s del vecchio video vanno spostati di −180,2 s (solo «Fine della lezione», sigla e compiti).
- Non rivisti: tagli a metà frase, sincrono, timbro, voci, mappe (fuori dal perimetro del bloccante). Il materiale prima del taglio è identico al video vecchio (copia senza ricodifica, 0–3576,37 s).
- Rilevato: nel video non ci sono mappe prima di 59 min, a parte quella dell'argomento 5 «Che cosa è la Reconquista?» (59:20): non toccata.

## File
`consegna/storia-III-lez04/`: video in 4 pezzi da 90 MB (`cat … > Storia_III_Lez4_Parte1_1080p_v2.mp4`) con sha256 (pezzi e file intero), timeline, scheda, `compiti.json` (4 compiti dal `CT.ap` della pagina), soste, foglio fotogrammi e json del controllo rapido.
