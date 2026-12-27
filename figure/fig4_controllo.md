# Figura 4 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image4.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (554×373). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.4 | 0.79 | 1.75 | 4.12 | 1.44 | 0.47 |
| disegno → originale | 0.41 | 0.9 | 1.58 | 2.46 | 1.13 | 0.18 |

Rapporto inchiostro disegno/originale: 0.91 (prima 1.01: tolti i tratti spessi e i trattini spuri; il riquadro ora è sottile come l'originale).

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 12.26, 12.42, 16.13, 19.0, 19.47 px)
- Plat
- Rappresentazione dei volumi
- DAVANTI
- DIETRO
- Valore della vestibilità: v.v. +6°
- (valore indicativo; la vestibilità
- va di volta in volta messa in
- relazione al tessuto scelto)

## Verifica a vista (aggiunta a mano)
- Affiancato e overlay a 4× guardati per intero. Scritte controllate una per una contro l'originale: «Plat», «Rappresentazione dei volumi» (titolo arancione, larghezza adattata all'originale con textLength), «DAVANTI», «DIETRO», «Valore della vestibilità: v.v. +6°», «(valore indicativo; la vestibilità», «va di volta in volta messa in», «relazione al tessuto scelto)»: identiche lettera per lettera. Il paragrafo è a 19 px nel viewBox alto 373 px: a figura alta 1080 px diventa ≈55 px; le etichette DAVANTI/DIETRO sono ≈12,3 px → ≈36 px a 1080. Tutte sopra 22 px.
- Colori: nero (con le linee scure), rosso della sagoma sul corpo, divisore beige verticale tra le due metà (aggiunto: prima mancava), alamari in salmone chiaro ridisegnati a mano (4 coppie di ellissi) perché nell'originale sono sbiaditi.
- Il rosso dell'originale è anche mescolato al nero (linea centrale, spalle): rosso e nero tracciati separatamente, il nero ha la precedenza dove i due si sovrappongono.

## Correzione (riquadro «Rappresentazione dei volumi»)
- Griglia: 9 orizzontali e 2 verticali **dritte**, 1,1 px, grigio scuro #333 (misurato sull'originale: inchiostro ≈1 px, picco grigio 55–90). Angoli vivi, niente tremolio. Posizioni misurate al centro dell'inchiostro (y 45,49 · 73,9 · 103,0 · 131,7 · 160,74 · 190,7 · 218,74 · 247,8 · 277,78; x 366,95 e 468,0).
- Rosso: tracciati continui e lisci (scheletro con colmatura dei vuoti, curve di Bézier). Cappuccio esterno e interno chiusi, senza ciuffi; bordo sinistro e fianco destro (x≈455–460, y 110–140) continui; tasca sinistra legata al bordo. Linea centrale rossa dritta da y 92 a y 212 sopra il nero.
- Nero della figura: 0,95 px #3a3a3a, tratti continui (spalle, braccia, fianchi, gambe); linea centrale nera continua; doppia linea interna delle gambe. Braccio sinistro (bordo esterno e interno) ritracciato seguendo il centro dell'inchiostro. Mani: pugno sinistro e dita della destra rifatti come tratti continui.
- Alamari: 4 coppie di occhielli salmone con il nodo centrale, posizionati sull'inchiostro (centri x 411,8 e 423,8; y 89,5 · 112,0 · 134,0 · 156,4); sparito il ciuffo rosso sopra il primo.
- Titolo arancione: Figtree 700 a 19,47 px (come «Plat»), senza textLength: la larghezza naturale (257 px) combacia con l'originale (258 px), lettere non spaziate.
- Tolti i 3 trattini isolati a sinistra di x≈71 (y 244 e 252–254).

## Difetti residui (onesti)
- Il corpo nell'originale è un JPEG sfocato con rosso e nero sovrapposti e in parte illeggibili: il tracciato del nero resta un'approssimazione. Mani (soprattutto le dita della destra) e piedi sono schematici; mancano le sottili linee rosa a ventaglio sul colletto e il bordo inferiore dei piedi è solo in parte tracciato.
- Il rosso copre in qualche punto il nero (come nell'originale); dove si incrociano i due non sono separabili con certezza.
- Scarto a 4×: p99 1,75 px (originale→disegno), % oltre 2 px 0,47: concentrato su mani e dita.
- Il controllo con agente separato NON è stato eseguito da me: solo misure numeriche e vista affiancata a 4×–16× mia.
