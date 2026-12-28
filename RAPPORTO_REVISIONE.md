# RAPPORTO_REVISIONE · Letteratura V · Pier Paolo Pasolini · Parte 1 · Correzioni 28/12

Video corretto: `Letteratura_Lez25_Parte1_1080p_v2.mp4` (1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica).
Partito dal video caricato su Vimeo (1253007442), scaricato a 1080p (non dal 720p). Il ramo `revisione-letteratura-V-lez25` non esisteva: l'ho creato io.

## Correzioni 28/12 · difetto per difetto
**Difetto BLOCCANTE del controllo finale A:**
- [P1 38:37–39:38] pausa muta di 60,7 s: i compiti restano sullo schermo senza voce né jingle, senza intro «Compiti».

**Cosa ho fatto:**
- Tolta la coda vecchia (nero + 6 schede dei compiti in stile vecchio, con il testo a circa 30 px). Dopo la scheda Verifica finale ho messo la sigla finale del kit con l'avviso dei diritti (mancava, era segnata come miglioria), poi l'intro «Compiti» di 3,5 s con jingle, i 4 compiti del docente uno alla volta con bordo giallo (40 px) letti dalla voce Kore `COMPITI` (già sul ramo `voci-letteratura-V-lez25`, 56 s) e la riga finale letta e scritta.

**Cosa non ho fatto:** MIGLIORIE non toccate: mappa con scritte piccole, doppia scritta a fantasma dopo i quiz.
Le parole del docente non sono state toccate: tutto il video prima del taglio (2311.1 s (inizio del nero dopo la scheda Verifica finale)) è lo stesso, ricodificato una volta sola.

## Soste della pagina
Tutte invariate. Cambia solo la durata del video. Non ho toccato la pagina: la master aggiorna `dur` con la durata nuova.

## Misure sul file nuovo
| misura | valore |
|---|---|
| durata | 2377.867 s (39:37.9) |
| fotogrammi | 71336 (attesi 71336) |
| peso | 160.1 MB |
| volume | -16.7 LUFS, picco -1.8 dBTP |
| nome del docente nel piè di pagina | 0 fotogrammi (nessuno) |
| schede con fasce / schermate ferme oltre 3 min | 0 / 0 |
| pause mute oltre 2,5 s | nessuna |
| **controllo_rapido.py** | **ESITO OK** (foglio e json qui accanto) |

## Sincronia della coda con la voce COMPITI
Tempi dalla trascrizione della voce (sherpa-onnx Parakeet), intro 3,5 s con jingle, voce dopo 0,4 s.
| pezzo | voce comincia (s dalla coda) | bordo giallo (s dalla coda) |
|---|---|---|
| compito 1 | 6.37 | 3.50 |
| compito 2 | 18.75 | 18.50 |
| compito 3 | 29.63 | 29.38 |
| compito 4 | 41.25 | 41.00 |
| riga finale | 54.82 | 54.57 |

Voce portata a −16 LUFS, dissolvenza 30 ms in entrata e in uscita (ultimi 50 ms sotto 0,03). Confronto trascrizione/testo: tutte le parole tornano; numeri e anni scritti in lettere nella voce, in cifre sullo schermo.


## Ricostruito, non originale
`timeline_Parte1_v2.json` e `scheda_pubblicazione_Parte1_v2.json` sono ricostruiti dai tempi della pagina (`CFG.tappe`, `CFG.stops`) e dalla durata misurata sul file nuovo, perché il ramo `revisione` con la timeline originale non esiste più. `compiti.json` ha le parole del docente della pagina (`CT.ap`).

## Verificato e non verificato
- **Verificato:** durata e fotogrammi del file nuovo; volume e picco; coda guardata sul foglio e a campione (sigla, intro, compiti, riga finale); controllo rapido del kit; scritte della coda a 40 px, piè di pagina «LETTERATURA ITALIANA V · Pagina N» senza nome del docente.
- **NON verificato:** tagli a metà frase del docente (non toccati, nessuna trascrizione rifatta); sincro labbra; voci Kore del resto della lezione; sottotitoli `.vtt` (non rifatti: Sara li valuta a parte); la voce COMPITI non è stata riascoltata da una persona, solo trascritta e confrontata.
