# SUPPORTO · Laboratori 4 «Pantalone»: ridisegno dei cartamodelli in vettoriale (27/12/2026)

Sei una chat di **supporto** alla chat di Laboratori 4. Non monti video. Disegni soltanto i capi che ti sono assegnati. Leggi `CLAUDE.md` sul ramo `main` (§8). Parli con Sara in italiano, frasi brevi. Scadenza: **29/12**.

## Originale
PDF della prof nella release `moda-laboratori-III-IV-lez04`, allegato `Lezione.4.-.Pantalone.NO.MAPPE.pdf` (id 713161494):
`gh api repos/zagavre-ai/Lezioni/releases/assets/713161494 -H 'Accept: application/octet-stream' > l4.pdf`

Il PDF contiene circa 14 capi (cartamodelli dei pantaloni) da ridisegnare.

**Primo passo per tutti:**
1. Fai l'elenco dei capi **nell'ordine in cui compaiono nel PDF**: numero 1, 2, 3…, con pagina e nome del capo.
2. Confrontalo con `figure/ELENCO_CAPI.md` sul ramo `supporto-lab04-capi`: se c'è già, usa quello; se non c'è, scrivilo tu e fai push.

Modello di stile: `scambio/moda-laboratori-III-IV-lez04/svg/`, sul ramo `voci-moda-laboratori-III-IV-lez04`. È lo schema delle lunghezze. Non è ancora controllato: seguilo per lo stile, non per la precisione.

## Come disegnare (ogni capo)
- SVG a mano, con `viewBox` uguale alla figura intera del PDF. Mai tagliare.
- **Linee vere**, sulla posizione dell'originale:
  - rette entro 1,5 px, curve entro 2 px;
  - spessore del tratto come l'originale.
- **Colori originali** del PDF.
- **Scritte vere** (`<text>`, Figtree), identiche a quelle della prof lettera per lettera: sigle, misure, nomi dei pezzi. Leggibili a 1080p, almeno 22 px quando la figura è a tutta altezza.
- **Controllo:**
  - fallo fare a un agente separato (strumento Agent), che non ha disegnato: confronto a 4× su tutta la figura e verifica parola per parola delle scritte;
  - correggi e ripeti il controllo.

## Consegna
- Ramo `supporto-lab04-capi`, cartella `figure/`: `capoN.svg` e `capoN_controllo.md`.
- Commit senza firma, a nome di Sara. Push dopo **ogni** capo, con `git pull --rebase` prima.
- Alla fine aggiorna `figure/STATO_<lettera>.md`.

## Capi assegnati (numerazione dell'elenco)
- **Supporto D:** capi 1–5
- **Supporto E:** capi 6–10
- **Supporto F:** capi 11–fine

Lavora in primo piano. Più agenti in parallelo dentro la tua sessione vanno bene.
