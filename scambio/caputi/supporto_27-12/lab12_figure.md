# SUPPORTO · Laboratori 12 «Cappotti»: ridisegno dei cartamodelli in vettoriale (27/12/2026)

Sei una chat di **supporto** alla chat di Laboratori 12. Non monti video. Disegni soltanto le figure che ti sono assegnate. Leggi `CLAUDE.md` sul ramo `main` (§8). Parli con Sara in italiano, frasi brevi.

## Perché
Nella consegna di Laboratori 12 i cartamodelli sono stati ricalcati in automatico (potrace). Le scritte sono illeggibili, i colori sono cambiati, alcune figure sono tagliate. Sara vuole i cartamodelli **ridisegnati a mano in vettoriale**. Scadenza: **29/12**, quindi bisogna fare in fretta e bene.

## Dove sono gli originali
- Release `moda-laboratori-III-IV-materiale`, allegato `Lezione.12-…zip` (id 918364356). Scaricalo così:
  `gh api repos/zagavre-ai/Lezioni/releases/assets/918364356 -H 'Accept: application/octet-stream' > l12.zip`
- Dentro c'è il pptx della prof. **Figura N = `ppt/media/imageN.*`** del pptx.
- Controlla la corrispondenza con le misure in `consegna/moda-laboratori-III-IV-lez12/controllo_figure.md`, sul ramo `revisione-moda-laboratori-III-IV-lez12`. Ci sono le altezze dell'originale, i difetti trovati e i colori originali. Se una figura non corrisponde, scrivilo nel rapporto.

## Come disegnare (ogni figura)
- SVG a mano, con `viewBox` uguale alle **dimensioni intere** dell'originale. **Mai tagliare:** se sotto la figura c'è un elenco o una didascalia, va dentro anche quello.
- **Linee vere**, sulla posizione dell'originale:
  - rette entro 1,5 px, curve entro 2 px;
  - spessore del tratto uguale all'originale, non più grosso.
- **Colori originali:**
  - nero;
  - tratteggio **rosso**;
  - verde;
  - azzurro (10,185,237);
  - rosa (235,109,164);
  - arancione dei titoli.
- **Scritte vere** (`<text>`, carattere Figtree), **identiche** a quelle della prof, lettera per lettera (CP1, «v.v. +6°», DF, Paramontura, PLAT, DAVANTI, DIETRO…). Mai scritte tracciate.
- Le scritte devono essere leggibili a 1080p: almeno 22 px quando la figura è mostrata a tutta altezza.
- **Controllo:**
  - fallo fare a un agente separato (strumento Agent), che non ha disegnato: confronto a 4× su tutta la figura e verifica parola per parola delle scritte;
  - correggi i difetti trovati e ripeti il controllo.

## Consegna
- Ramo `supporto-lab12-figure`, cartella `figure/`: `figN.svg` e `figN_controllo.md`, con scarti misurati e scritte verificate.
- Commit senza firma, a nome di Sara. Fai push dopo **ogni** figura, così la chat di Laboratori 12 può cominciare a montarle.
- Alla fine aggiorna `figure/STATO_<lettera>.md` con le figure fatte e quelle che restano.

## Figure assegnate
- **Supporto A:** 4, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16
- **Supporto B:** 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 28
- **Supporto C:** 29, 30, 31, 32, 33, 34, 35, 37, 38, 39, 40, 41, 42, 43

Figure 5, 14, 26 e 36 escluse: sono foto e figurini.

Lavora in primo piano, non in background. Più agenti in parallelo dentro la tua sessione vanno bene.
