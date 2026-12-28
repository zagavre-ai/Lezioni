# RAPPORTO_REVISIONE · Letteratura V · Primo Levi · Parte 1 · Correzioni 28/12

Video corretto: `Letteratura_Lez23_Parte1_1080p_v2.mp4` (1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica).
Partito dal video caricato su Vimeo (1253006645), scaricato a 1080p (non dal 720p). Il ramo `revisione-letteratura-V-lez23` non esisteva: l'ho creato io.

## Correzioni 28/12 · difetto per difetto
**Difetto BLOCCANTE del controllo finale A:**
- [P1 45:52, 46:36, 47:16, 48:05] le 4 mappe hanno una pausa muta di 6,0 / 6,0 / 5,4 / 5,3 s (oltre 5 s).

**Cosa ho fatto:**
- Le 4 pause sono portate a 4,0 s: tolti 1,73 / 2,00 / 1,43 / 1,30 s (52 / 60 / 43 / 39 fotogrammi) dalla parte in cui la mappa intera è ferma (verificata con il rilevatore di fermo immagine). Video e audio tagliati insieme; la voce non è toccata.
- **In più, stessa scena finale (la stessa del bloccante «compiti»):** nel video vecchio i compiti erano una scheda con fasce blu e carattere da macchina da scrivere, senza i testi e senza voce. Li ho rifatti come nelle altre lezioni: intro «Compiti» con jingle, 4 compiti del docente con bordo giallo letti dalla voce Kore `COMPITI` (59 s, generata dalla master), riga finale. La sigla finale vecchia non aveva l'avviso dei diritti (§11): l'ho sostituita con la sigla finale del kit con l'avviso. Il controllo A dava i compiti solo come miglioria: se non vuoi questa parte basta tenere il video precedente con solo le mappe accorciate.

**Cosa non ho fatto:** MIGLIORIE non toccate: pausa 2,7 s tra quiz 4 e mappa, pause mute 3,5–4,6 s sul finale (Fine lezione/Verifica), schede quiz con fasce e DM Mono, nome del docente nel piè di pagina delle schede vecchie, mappe tutte in fila dopo l'ultimo quiz, scritte delle mappe sotto i 34 px.
Le parole del docente non sono state toccate: tutto il video prima del taglio (2997.5 s (inizio della sigla finale vecchia, tempi del video vecchio)) è lo stesso, ricodificato una volta sola.

## Soste della pagina
Q1–Q4 invariate. **VF scende di 6,47 s: 2986,03** (file `soste_letteratura-V-lez23-p1.json`). Durata nuova del video: vedi tabella (la pagina ha `dur` 3015,3). Non ho toccato la pagina: la master aggiorna `dur` con la durata nuova.

## Misure sul file nuovo
| misura | valore |
|---|---|
| durata | 3060.767 s (51:00.8) |
| fotogrammi | 91823 (attesi 91823) |
| peso | 163.3 MB |
| volume | -16.7 LUFS, picco -3.2 dBTP |
| nome del docente nel piè di pagina | 20 fotogrammi (schede vecchie, non toccate) |
| schede con fasce / schermate ferme oltre 3 min | 0 / 0 |
| pause mute oltre 2,5 s | 45:07 (2.7 s), 45:51 (4.3 s), 46:33 (4.0 s), 47:13 (4.0 s), 48:00 (4.0 s), 49:41 (3.6 s), 49:46 (4.9 s) |
| **controllo_rapido.py** | **ESITO DA CORREGGERE** (foglio e json qui accanto) |

## Sincronia della coda con la voce COMPITI
Tempi dalla trascrizione della voce (sherpa-onnx Parakeet), intro 3,5 s con jingle, voce dopo 0,4 s.
| pezzo | voce comincia (s dalla coda) | bordo giallo (s dalla coda) |
|---|---|---|
| compito 1 | 5.92 | 3.50 |
| compito 2 | 18.31 | 18.06 |
| compito 3 | 32.00 | 31.75 |
| compito 4 | 44.03 | 43.78 |
| riga finale | 57.73 | 57.48 |

Voce portata a −16 LUFS, dissolvenza 30 ms in entrata e in uscita (ultimi 50 ms sotto 0,03). Confronto trascrizione/testo: tutte le parole tornano; numeri e anni scritti in lettere nella voce, in cifre sullo schermo.
Il controllo rapido segnala come errori le pause di 4,0–4,3 s sulle mappe (è la regola «mappa ferma 4 s») e il nome del docente nel piè di pagina delle schede vecchie (non bloccante, §12).

## Ricostruito, non originale
`timeline_Parte1_v2.json` e `scheda_pubblicazione_Parte1_v2.json` sono ricostruiti dai tempi della pagina (`CFG.tappe`, `CFG.stops`) e dalla durata misurata sul file nuovo, perché il ramo `revisione` con la timeline originale non esiste più. `compiti.json` ha le parole del docente della pagina (`CT.ap`).

## Verificato e non verificato
- **Verificato:** durata e fotogrammi del file nuovo; volume e picco; coda guardata sul foglio e a campione (sigla, intro, compiti, riga finale); controllo rapido del kit; scritte della coda a 40 px, piè di pagina «LETTERATURA ITALIANA V · Pagina N» senza nome del docente.
- **NON verificato:** tagli a metà frase del docente (non toccati, nessuna trascrizione rifatta); sincro labbra; voci Kore del resto della lezione; sottotitoli `.vtt` (non rifatti: Sara li valuta a parte); la voce COMPITI non è stata riascoltata da una persona, solo trascritta e confrontata.
