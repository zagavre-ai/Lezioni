# RAPPORTO_REVISIONE · Letteratura V · Carlo Emilio Gadda · Parte 1 · Correzioni 28/12

Video corretto: `Letteratura_Lez20_Parte1_1080p_v2.mp4` (1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica).
Partito dal video caricato su Vimeo (1253005319), scaricato a 1080p (non dal 720p). Il ramo `revisione-letteratura-V-lez20` non esisteva: l'ho creato io.

## Correzioni 28/12 · difetto per difetto
**Difetto BLOCCANTE del controllo finale A:**
- [P1 47:38–47:46] i compiti non sono nel video: dopo la sigla finale due schede senza testi né voce; manca la riga finale.

**Cosa ho fatto:**
- Presa la coda dalla fine della sigla finale (2853,2 s) e rifatta: intro «Compiti» di 3,5 s con jingle, 4 compiti del docente uno alla volta con bordo giallo (40 px), voce Kore `COMPITI` (57 s), riga finale letta e scritta. Nel piè di pagina delle schede nuove non c'è il nome del docente.

**Cosa non ho fatto:** MIGLIORIE non toccate: «Prof. Giorgio Mazzotti» nel piè di pagina delle schede vecchie (183 fotogrammi: è l'unico errore del controllo rapido, non bloccante §12; la coda nuova non lo ha), scheda bianca di 6 s dopo il quiz 6, card troppo alte negli approfondimenti, tratti di schermo fermo a 13:04–16:52.
Le parole del docente non sono state toccate: tutto il video prima del taglio (2853.2 s (fine della sigla finale nera)) è lo stesso, ricodificato una volta sola.

## Soste della pagina
Tutte invariate. Cambia solo la durata del video. Non ho toccato la pagina: la master aggiorna `dur` con la durata nuova.

## Misure sul file nuovo
| misura | valore |
|---|---|
| durata | 2915.567 s (48:35.6) |
| fotogrammi | 87467 (attesi 87467) |
| peso | 186.4 MB |
| volume | -16.8 LUFS, picco -2.5 dBTP |
| nome del docente nel piè di pagina | 20 fotogrammi (schede vecchie, non toccate) |
| schede con fasce / schermate ferme oltre 3 min | 0 / 0 |
| pause mute oltre 2,5 s | nessuna |
| **controllo_rapido.py** | **ESITO DA CORREGGERE** (foglio e json qui accanto) |

## Sincronia della coda con la voce COMPITI
Tempi dalla trascrizione della voce (sherpa-onnx Parakeet), intro 3,5 s con jingle, voce dopo 0,4 s.
| pezzo | voce comincia (s dalla coda) | bordo giallo (s dalla coda) |
|---|---|---|
| compito 1 | 5.83 | 3.50 |
| compito 2 | 17.79 | 17.54 |
| compito 3 | 29.99 | 29.74 |
| compito 4 | 42.71 | 42.46 |
| riga finale | 55.14 | 54.89 |

Voce portata a −16 LUFS, dissolvenza 30 ms in entrata e in uscita (ultimi 50 ms sotto 0,03). Confronto trascrizione/testo: tutte le parole tornano; numeri e anni scritti in lettere nella voce, in cifre sullo schermo.


## Ricostruito, non originale
`timeline_Parte1_v2.json` e `scheda_pubblicazione_Parte1_v2.json` sono ricostruiti dai tempi della pagina (`CFG.tappe`, `CFG.stops`) e dalla durata misurata sul file nuovo, perché il ramo `revisione` con la timeline originale non esiste più. `compiti.json` ha le parole del docente della pagina (`CT.ap`).

## Verificato e non verificato
- **Verificato:** durata e fotogrammi del file nuovo; volume e picco; coda guardata sul foglio e a campione (sigla, intro, compiti, riga finale); controllo rapido del kit; scritte della coda a 40 px, piè di pagina «LETTERATURA ITALIANA V · Pagina N» senza nome del docente.
- **NON verificato:** tagli a metà frase del docente (non toccati, nessuna trascrizione rifatta); sincro labbra; voci Kore del resto della lezione; sottotitoli `.vtt` (non rifatti: Sara li valuta a parte); la voce COMPITI non è stata riascoltata da una persona, solo trascritta e confrontata.
