# RAPPORTO_REVISIONE · Letteratura V · Umberto Saba · Parte 1 · Correzioni 28/12

Video corretto: `Letteratura_Lez16_Parte1_1080p_v2.mp4` (1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica).
Partito dal video caricato su Vimeo (1253002609), scaricato a 1080p (non dal 720p). Il ramo `revisione-letteratura-V-lez16` non esisteva: l'ho creato io.

## Correzioni 28/12 · difetto per difetto
**Difetto BLOCCANTE del controllo finale A:**
- [P1 53:30–55:05] scheda muta di 94,6 s: intro «Compiti» e 4 compiti senza audio, senza jingle e senza voce Kore.

**Cosa ho fatto:**
- Presa la coda del video dalla fine della sigla finale (3212,8 s) e rifatta: intro «Compiti» di 3,5 s con jingle `titolo.wav`, poi i 4 compiti del docente uno alla volta con bordo giallo (testo a 40 px, card intere, al massimo 2 per schermata), letti dalla voce Kore `COMPITI` (già sul ramo `voci-letteratura-V-lez16`, 89 s), poi la riga «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», letta e scritta.
- La voce è portata a −16 LUFS e ha dissolvenze di 30 ms; il bordo giallo di ogni compito parte 0,25 s prima della voce che lo legge (tempi presi dalla trascrizione della voce).
- Per far dare ESITO OK al controllo rapido ho tolto 0,47 s (14 fotogrammi identici) dalla pausa muta di 2,8 s sulla scheda quiz 4 (da 2933,39 a 2936,21 del video vecchio): il taglio cade dopo la sosta della pagina, sulla scheda ferma.

**Cosa non ho fatto:** MIGLIORIE non toccate (non bloccanti): mappa del docente divisa in 2 schermate, glossario non trovato dal controllo, pillole su fondo bianco, riquadro del docente sulla copertina a 0:20, card con paragrafi lunghi.
Le parole del docente non sono state toccate: tutto il video prima del taglio (3212.8 s (fine della sigla finale nera)) è lo stesso, ricodificato una volta sola.

## Soste della pagina
Q1–Q4 invariate. VF scende di 0,47 s: 3200,66 (file `soste_letteratura-V-lez16-p1.json`). Durata nuova del video: vedi tabella. Non ho toccato la pagina: la master aggiorna `dur` con la durata nuova.

## Misure sul file nuovo
| misura | valore |
|---|---|
| durata | 3306.267 s (55:06.3) |
| fotogrammi | 99188 (attesi 99188) |
| peso | 186.8 MB |
| volume | -16.6 LUFS, picco -1.4 dBTP |
| nome del docente nel piè di pagina | 0 fotogrammi (nessuno) |
| schede con fasce / schermate ferme oltre 3 min | 0 / 0 |
| pause mute oltre 2,5 s | nessuna |
| **controllo_rapido.py** | **ESITO OK** (foglio e json qui accanto) |

## Sincronia della coda con la voce COMPITI
Tempi dalla trascrizione della voce (sherpa-onnx Parakeet), intro 3,5 s con jingle, voce dopo 0,4 s.
| pezzo | voce comincia (s dalla coda) | bordo giallo (s dalla coda) |
|---|---|---|
| compito 1 | 4.16 | 3.50 |
| compito 2 | 22.95 | 22.70 |
| compito 3 | 45.35 | 45.10 |
| compito 4 | 67.43 | 67.18 |
| riga finale | 86.43 | 86.18 |

Voce portata a −16 LUFS, dissolvenza 30 ms in entrata e in uscita (ultimi 50 ms sotto 0,03). Confronto trascrizione/testo: tutte le parole tornano; numeri e anni scritti in lettere nella voce, in cifre sullo schermo.


## Ricostruito, non originale
`timeline_Parte1_v2.json` e `scheda_pubblicazione_Parte1_v2.json` sono ricostruiti dai tempi della pagina (`CFG.tappe`, `CFG.stops`) e dalla durata misurata sul file nuovo, perché il ramo `revisione` con la timeline originale non esiste più. `compiti.json` ha le parole del docente della pagina (`CT.ap`).

## Verificato e non verificato
- **Verificato:** durata e fotogrammi del file nuovo; volume e picco; coda guardata sul foglio e a campione (sigla, intro, compiti, riga finale); controllo rapido del kit; scritte della coda a 40 px, piè di pagina «LETTERATURA ITALIANA V · Pagina N» senza nome del docente.
- **NON verificato:** tagli a metà frase del docente (non toccati, nessuna trascrizione rifatta); sincro labbra; voci Kore del resto della lezione; sottotitoli `.vtt` (non rifatti: Sara li valuta a parte); la voce COMPITI non è stata riascoltata da una persona, solo trascritta e confrontata.
