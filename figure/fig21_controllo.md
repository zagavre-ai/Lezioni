# Figura 21 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image21.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (144×619). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.39 | 0.75 | 1.0 | 2.26 | 0.05 | 0.02 |
| disegno → originale | 0.51 | 0.75 | 7.29 | 13.0 | 1.39 | 1.38 |

Rapporto inchiostro disegno/originale: 1.01.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 10.0, 11.27 px)
- PLAT
- DAVANTI
- DIETRO
