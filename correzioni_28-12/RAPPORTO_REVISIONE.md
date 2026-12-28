# RAPPORTO_REVISIONE · Letteratura V · Eugenio Montale · Parte 1 · Correzioni 28/12

Video corretto: `Letteratura_Lez18_Parte1_1080p_v2.mp4` (1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica).
Partito dal video caricato su Vimeo (1253003880), scaricato a 1080p (non dal 720p). Il ramo `revisione-letteratura-V-lez18` non esisteva: l'ho creato io.

## Correzioni 28/12 · difetto per difetto
**Difetto BLOCCANTE del controllo finale A:**
- [P1 49:49–49:58] i compiti non sono nel video: dopo la sigla finale solo due schede senza testi e senza voce; manca la riga finale.

**Cosa ho fatto:**
- Presa la coda dalla fine della sigla finale (2987,8 s) e rifatta: intro «Compiti» di 3,5 s con jingle, 4 compiti del docente con le sue parole, uno alla volta con bordo giallo (40 px), letti dalla voce Kore `COMPITI` (generata dalla master il 28/12, 77 s), riga finale letta e scritta.

**Cosa non ho fatto:** MIGLIORIE non toccate: mappa divisa in 3 schermate, dissolvenze con doppia scritta, titolo a 40:35 su una riga.
Le parole del docente non sono state toccate: tutto il video prima del taglio (2987.8 s (fine della sigla finale nera)) è lo stesso, ricodificato una volta sola.

## Soste della pagina
Tutte invariate (la parte rifatta viene dopo la verifica). Cambia solo la durata del video. Non ho toccato la pagina: la master aggiorna `dur` con la durata nuova.

## Misure sul file nuovo
| misura | valore |
|---|---|
| durata | 3070.467 s (51:10.5) |
| fotogrammi | 92114 (attesi 92114) |
| peso | 201.0 MB |
| volume | -16.2 LUFS, picco -2.7 dBTP |
| nome del docente nel piè di pagina | 0 fotogrammi (nessuno) |
| schede con fasce / schermate ferme oltre 3 min | 0 / 0 |
| pause mute oltre 2,5 s | nessuna |
| **controllo_rapido.py** | **ESITO OK** (foglio e json qui accanto) |

## Sincronia della coda con la voce COMPITI
Tempi dalla trascrizione della voce (sherpa-onnx Parakeet), intro 3,5 s con jingle, voce dopo 0,4 s.
| pezzo | voce comincia (s dalla coda) | bordo giallo (s dalla coda) |
|---|---|---|
| compito 1 | 6.11 | 3.50 |
| compito 2 | 23.55 | 23.30 |
| compito 3 | 44.74 | 44.49 |
| compito 4 | 60.56 | 60.31 |
| riga finale | 75.75 | 75.50 |

Voce portata a −16 LUFS, dissolvenza 30 ms in entrata e in uscita (ultimi 50 ms sotto 0,03). Confronto trascrizione/testo: tutte le parole tornano; numeri e anni scritti in lettere nella voce, in cifre sullo schermo.


## Ricostruito, non originale
`timeline_Parte1_v2.json` e `scheda_pubblicazione_Parte1_v2.json` sono ricostruiti dai tempi della pagina (`CFG.tappe`, `CFG.stops`) e dalla durata misurata sul file nuovo, perché il ramo `revisione` con la timeline originale non esiste più. `compiti.json` ha le parole del docente della pagina (`CT.ap`).

## Verificato e non verificato
- **Verificato:** durata e fotogrammi del file nuovo; volume e picco; coda guardata sul foglio e a campione (sigla, intro, compiti, riga finale); controllo rapido del kit; scritte della coda a 40 px, piè di pagina «LETTERATURA ITALIANA V · Pagina N» senza nome del docente.
- **NON verificato:** tagli a metà frase del docente (non toccati, nessuna trascrizione rifatta); sincro labbra; voci Kore del resto della lezione; sottotitoli `.vtt` (non rifatti: Sara li valuta a parte); la voce COMPITI non è stata riascoltata da una persona, solo trascritta e confrontata.
