# AVVIO · chat CORREZIONI: nome del docente nella voce Kore (27/12/2026)

Sei una chat di produzione del Centro Studi Telesio. Leggi `CLAUDE.md` sul ramo `main`: vale come sempre. Parla con Sara in italiano, frasi brevi. Per domande alla master usa `stato.py correzioni-27-12 --serve_master "..." --invia`, oppure scrivilo nel rapporto.

## Il difetto (bloccante, regola §3.9)
In tre video la voce Kore della copertina dice «Il professor Giorgio Mazzotti ci guida attraverso…». Nelle animazioni il nome del docente non si dice mai.

| Video | Vimeo | Tratto da sostituire (dai sottotitoli) | Voce nuova |
|---|---|---|---|
| Letteratura V lez09 Parte 1 «Giovanni Pascoli» | 1252960864 | 24,75–36,54 s: «Il professor Giorgio Mazzotti ci guida attraverso quattro argomenti: … Canti di Castelvecchio.» | `LETT09_INTRO_ARG` (11,1 s) |
| Letteratura V lez17 «Giuseppe Ungaretti e l'Ermetismo» | 1252987733 | da 22,69 s a prima di «Ungaretti e L'allegria»: «Il professor Giorgio Mazzotti ci guida attraverso sei argomenti: la vita di» | `LETT17_INTRO_ARG` (4,0 s) |
| Storia V lez06 «Il primo dopoguerra (1919-1925)» | 1253099665 | 21,95–27,09 s: «Il professor Giorgio Mazzotti ci guida attraverso otto argomenti:» | `STV06_INTRO_ARG` (2,8 s) |

Le voci nuove sono pronte sul ramo `voci-correzioni-27-12`, in `scambio/correzioni-27-12/vox/`.

## Cosa fare, per ogni video
1. Scarica il video da Vimeo (link di download dell'account, risoluzione massima). I rami delle consegne non ci sono più.
2. Con la trascrizione a parole (`kit/tools/trascrivi.py`) trova inizio e fine esatti della frase da togliere.
3. Sostituisci **solo l'audio di quel tratto**:
   - voce nuova al posto della vecchia;
   - se la voce nuova è più corta, metti silenzio dopo di lei (pausa massima 1 s), oppure accorcia il tratto della copertina **senza toccare le immagini del docente**;
   - dissolvenze audio di 20–40 ms ai bordi.
4. Non cambiare niente altro. Una sola codifica: x264 veryfast, CRF 19, AAC 192k a 48 kHz, 30 fps.
5. Correggi il `.vtt`: frase nuova al posto della vecchia; se hai accorciato, sposta i tempi successivi.
6. Controlla:
   - `controllo_rapido.py` deve dare ESITO OK;
   - trascrizione dei primi 60 s;
   - fotogrammi = durata × 30.
7. Consegna sul ramo `revisione-correzioni-27-12`, in una cartella per video:
   - video a pezzi da 90 MB con sha256;
   - `.vtt`;
   - nel `RAPPORTO_REVISIONE.md`, lo spostamento in secondi, se c'è.

## Poi, quarto video: Storia dell'arte V lez05 Parte 2
Secondo il rapporto della chat (ramo `revisione-storia-arte-V-lez05`), a 13:25 della Parte 2 c'è ancora una voce provvisoria del computer, non Kore.
- Trova quale voce è e il suo testo.
- Scrivilo in `scambio/correzioni-27-12/testi_voci.json` sul ramo `voci-correzioni-27-12`, con il nome `ARTE05_<nome>`, e avvisa la master.
- Quando la voce arriva, sostituiscila allo stesso modo e consegna.

Lavora in primo piano, non in background. Scadenza: **29/12**.
