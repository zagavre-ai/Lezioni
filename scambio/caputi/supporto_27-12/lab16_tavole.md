# SUPPORTO · Laboratori 16: ridisegno a mano delle tavole in vettoriale (27/12/2026)

Sei una chat di **supporto** alla chat di Laboratori 16. Non monti video: ridisegni soltanto le tavole assegnate. Leggi `CLAUDE.md` sul ramo `main` (§8). Parli con Sara in italiano, frasi brevi. Le tavole servono **entro la notte del 27/12**.

## Decisione di Sara (27/12)
**Tutte e 30 le tavole si rifanno a mano**, divise fra 5 chat di supporto.
- Niente tracciato automatico, niente OCR: sulla sorgente a 828 px escono parole sbagliate.
- Ogni scritta si **trascrive a mano**, leggendo la tavola ingrandita.
- I **refusi della tavola si correggono** (es. «cooltura» → «coltura») e si elencano in `tavN_controllo.md`.
- **Numeri e misure non si toccano.** Se un numero non si legge, scrivilo nel controllo; non inventarlo.

## Elenco e originale
- L'elenco delle 30 tavole, in ordine, è in `figure/ELENCO_TAVOLE.md` sul ramo `supporto-lab16-tavole`. Lo scrive la chat di Laboratori 16: posizione, pagina del PDF, nome.
- Il materiale della prof è nella release `moda-laboratori-III-IV-materiale`, allegato `Lezione.16-…zip` (id 918445203, 414 MB): `gh api repos/zagavre-ai/Lezioni/releases/assets/918445203 -H 'Accept: application/octet-stream' > l16.zip`. Usa il file indicato nell'elenco, alla massima risoluzione.

## Come disegnare (ogni tavola)
- SVG a mano, con `viewBox` della pagina intera. Mai tagliare.
- Schizzi:
  - **linee vere** sulla posizione dell'originale: rette entro 1,5 px, curve entro 2 px, alla risoluzione della sorgente;
  - **colori originali**, linee punteggiate e tratteggiate comprese.
- Testo: `<text>` in Figtree, blu notte, ben leggibile, stessa posizione e stesse righe della tavola.
- **Controllo:**
  - fallo fare a un agente separato (strumento Agent), che non ha disegnato: confronto a 4× su tutta la tavola e testo parola per parola;
  - correggi e ripeti il controllo;
  - nel controllo scrivi difetti trovati, corretti e residui.

## Consegna
- Ramo `supporto-lab16-tavole`, cartella `figure/`: `tavN.svg` e `tavN_controllo.md`, dove N è la **posizione nell'elenco**.
- Commit senza firma, a nome di Sara. Push dopo **ogni** tavola, con `git pull --rebase` prima.
- Alla fine aggiorna `figure/STATO_<lettera>.md`.

## Tavole assegnate (posizione nell'elenco)
- **Supporto G:** 1–6
- **Supporto H:** 7–12
- **Supporto I:** 13–18
- **Supporto J:** 19–24
- **Supporto K:** 25–30

Lavora in primo piano. Usa più agenti in parallelo dentro la tua sessione: per esempio un agente per tavola e un altro agente per il controllo.
