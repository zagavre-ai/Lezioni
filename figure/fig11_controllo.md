# Figura 11 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image11.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (736×327). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.16 | 0.5 | 1.99 | 3.54 | 1.67 | 0.93 |
| disegno → originale | 0.1 | 0.25 | 0.5 | 1.0 | 0.0 | 0.0 |

Rapporto inchiostro disegno/originale: 1.07.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 12.0, 14.29, 14.98 px)
- PLAT
- DAVANTI
- DIETRO
- Eventuale mascherina per la posizione della tasca che
- permette una corretta posizione in allineamento con il
- centro davanti.

## Note a mano (Supporto A3)
- Scarti a 4× (cmp.py): originale→SVG p99 1,99 px (max 3,5), SVG→originale p99 0,5 px; inchiostro 1,07; fondo grigio (189,189,189) piatto come l'originale; nessun rosso/verde.
- Il divisore verticale grigio (107) è una `<line>` a x=358,5.
- Scritte vere Figtree: «PLAT», «DAVANTI», «DIETRO», «Eventuale mascherina per la posizione della tasca che / permette una corretta posizione in allineamento con il / centro davanti.» — controllate a occhio con l'originale, identiche. L'originale ha un carattere con grazie, Figtree no (richiesto).
- Residui: piccoli passanti e il tratteggio dell'orlo sono resi con tratti un po' più marcati; 0,9% dei pixel oltre 2 px. Controllo con agente separato NON fatto.
