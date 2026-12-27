# Figura 12 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image12.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (777×624). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.19 | 0.35 | 0.5 | 45.48 | 0.34 | 0.33 |
| disegno → originale | 0.14 | 0.35 | 0.5 | 0.75 | 0.0 | 0.0 |

Rapporto inchiostro disegno/originale: 1.00.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 14.81, 14.93 px)
- SAGOME DEL MONTGOMERY
- Si ricopia sia la parte destra che la sinistra della sagoma del dietro per inserire in modo differenziato lo spacco.
- Si ricopia in doppio o a specchio la sagoma della paramontura del dietro.
- Si ricopiano le sagome del davanti, della paramontura davanti, della tasca, del listino sopratasca, del cappuccio.
- Si inseriscono i relativi diritto filo.
- Si aggiunge 1 cm di cucitura ai girocolli, alle spalle e allo spacco della parte sinistra del dietro.
- Si aggiunge 1,2 cm di cucitura alla profilatura dei fianchi e dei centri dietro.
- Si aggiunge 1 cm di cucitura lungo tutto il perimetro della paramontura dietro, del davanti e della paramontura da-
- vanti (ad eccezione della profilatura del fianco della sagoma del davanti al quale si aggiunge 1,2 cm), della tasca, del
- listino sopratasca e del cappuccio.
- Si aggiungono 5 cm per l’orlo alle due parti del dietro, al davanti e alla paramontura davanti.
- Per quanto riguarda la profilatura del giromanica, rimane a discrezione di chi produce il capo.
- Si riportano le tacche come mostrato in figura.
- Si predispongono i relativi fori per la posizione della tasca e della fine ripresa (sia del davanti, sia del cappuccio) se il
- tessuto lo permette o, in alternativa, si predispongono le relative mascherine.

## Note a mano (Supporto A3)
- viewBox 777×624 intero (la versione precedente era tagliata a 400): dentro anche l'elenco di 11 punti sotto le sagome (14 righe, «da-/vanti» a capo come l'originale).
- Sagome: silhouette e parte celeste (160,217,247) ricavate dai pixel e poligonizzate (tolleranza 0,45 px), banda azzurra (0,159,228) e filetto grigio scuro (86,88,90) sul bordo; fasce d'orlo e cuneo azzurro pieno come l'originale.
- Scarti a 4× (cmp.py): originale→SVG p99 0,5 px, SVG→originale p99 0,5 px (max 0,75); inchiostro 1,00. Il «max 45» dell'altro verso è nelle scritte (carattere diverso, non nelle linee).
- Scritte vere Figtree, controllate riga per riga con l'originale: titolo «SAGOME DEL MONTGOMERY» e gli 11 punti, identici lettera per lettera. Punti elenco = 11 cerchi arancio. Corpo 14,9 px su viewBox alto 624 = 25,8 px a 1080 p.
- Difetti residui: il bordo ha lievi scalini (derivano dal bitmap originale); il filetto grigio è un po' più marcato dell'originale (pixel scuri 4068 → 6574); le tacche piccole e i punti interni sono resi come tratti/puntini (grigio, 0,3–1,5 px). Controllo con agente separato NON fatto.
