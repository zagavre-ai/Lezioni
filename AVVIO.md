# AVVIO · Controllo finale delle videolezioni (28/12/2026)

Sei una delle tre chat del **controllo finale**. Non monti video e non correggi niente: controlli e scrivi gli esiti. Leggi il `CLAUDE.md` del ramo `main` (§2–§7, §11, §12) e parla con Sara in italiano, frasi brevi, dandole del tu. Le correzioni le fa la master: tu le scrivi.

## Divisione
- **A · Mazzotti:** Letteratura V, Storia V, Storia III, Storia dell'arte V, Psicologia, Scienze umane.
- **B · Caputi moda:** Laboratori, Ideazione, Tecnologie, Economia, Chimica.
- **C · Caputi alberghiero:** Cucina, Alimentazione.

## Cosa controlli (versione finale)
- **Pagina:** ramo `gh-pages`, `videolezioni/<tag>-pN/index.html`. Righe `var CFG=` (vimeo, dur, stops), `var QZ=`, `var CT=`. In `CFG.vimeo` c'è il video caricato.
- **Video:** è l'ultimo `_vN` sul ramo `revisione-<tag>`, in pezzi da 90 MB (unisci i pezzi con `cat`). La durata deve essere uguale a `CFG.dur`. Se non torna, il video su Vimeo è un altro: scrivilo.
- **Le lezioni che hanno ancora una riconsegna in corso**, controllale dopo le 20 sulla versione nuova. Sono Alimentazione 1–3, Laboratori 3, 4, 5 e 13, Ideazione 1, Cucina 10.

## Elenco dei controlli, lezione per lezione
1. **Tempi della pagina:** fotogramma a `stop.t` e a `stop.t + 2`.
   - Ogni sosta quiz deve cadere sulla scheda blu «Quiz» e la sosta della verifica sulla scheda della verifica, mai sul docente o su un'altra scheda.
   - La verifica (`VF`) deve fermarsi sulla sua scheda, non a fine video.
   - I compiti (`CT.ap`) devono esserci nell'ultima Parte.
2. **Risposte:** nel video non devono mai comparire le risposte del quiz o della verifica (spunte, «Risposta A», crocette).
3. **Sovrapposizioni** (dal foglio dei fotogrammi):
   - testo sotto il riquadro del docente o sotto la fascia gialla;
   - card fuori dal riquadro, scritte accavallate, titoli sotto il riquadro.
4. **Docente:**
   - tondo (Caputi) o riquadro 4:3 (Mazzotti) centrato sul viso: se il viso sta in fondo o è tagliato, è difetto;
   - mai fermo;
   - ai punti di giunzione, nessun taglio a metà frase (usa la trascrizione o i sottotitoli della consegna).
5. **Nome del docente:** mai nella voce Kore né nelle animazioni, solo nella fascia gialla. Niente numero di lezione.
6. **Struttura:**
   - sigla e copertina con il titolo esatto;
   - per ogni argomento titolo, approfondimento, mappa del docente (se c'è) e pillola;
   - glossario, verifica, sigla finale con i diritti, poi intro «Compiti» e compiti letti;
   - nessuna scheda bianca, nessuna scheda muta oltre 2,5 s.
7. **Mappe:** colori BES con la legenda, scritte di almeno 34 px, costruite ramo per ramo.
8. **Audio:** `python3 kit/tools/controllo_rapido.py VIDEO.mp4 "Titolo esatto"`. Deve dare ESITO OK (volume −16 LUFS, pause). Guarda il foglio dei fotogrammi che produce.
9. **Voci:** a campione, le prime e le ultime parole di 3 voci per lezione. Nessuna voce troncata.

**Sottotitoli: NON contarli come difetto.** Sara ha deciso di valutarli a parte: se non sono sicuri si useranno quelli di Vimeo.

## Come lavorare (consumo)
- Lavora in primo piano, una lezione dopo l'altra, con più agenti in parallelo: per esempio un agente per lezione, ognuno con il suo video.
- Non leggere interi i file grandi. Per i fotogrammi usa `ffmpeg -ss T -i video -frames:v 1`. Guarda i fogli di miniature, non i fotogrammi uno per uno.
- Cancella il video appena hai finito la lezione: lo spazio è poco.

## Esiti
Sul ramo `controlli-28-12`, un file per chat: `esiti/A.md`, `esiti/B.md` o `esiti/C.md`. Per ogni lezione scrivi:
- la riga `Materia · Lez. · Titolo · Parti · ESITO (PRONTA / MIGLIORIE / BLOCCANTE)`;
- l'elenco dei difetti con Parte, minuto e una frase.

Bloccanti e non bloccanti sono quelli del §12 del CLAUDE.md. Aggiorna e fai push dopo ogni lezione, così la master corregge mentre tu vai avanti. In cima al file scrivi cosa hai verificato e **cosa no**.

Scadenza: domani 29/12 alle 8.
