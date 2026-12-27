# Figura 16 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image16.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (276×690). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.24 | 0.5 | 0.79 | 1.9 | 0.05 | 0.0 |
| disegno → originale | 0.23 | 0.5 | 0.71 | 1.25 | 0.0 | 0.0 |

Rapporto inchiostro disegno/originale: 1.02.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 14.29 px)
- Mappa intera del davanti
- del cappotto a doppio petto

## Aggiunte a mano (controllo a vista, 4×)
- Due rattoppi sul ricalco automatico, ricavati dal centro della linea nell'originale: la diagonale tenue del revers (da circa 80,204 a 109,173 nel viewBox) e un tratto della curva della tasca (da 95,422 a 102,428). Prima mancavano: scarto fino a 16 px, ora max 1,9 px.
- Scritte controllate a vista a 4×: «Mappa intera del davanti» / «del cappotto a doppio petto», due righe, identiche. Nell'originale il carattere è un serif (Rockwell-like); qui Figtree, come da regola.
- Difetti residui onesti: agli incroci fitti (le due verticali vicine a sinistra e le diagonali del revers) il tracciato ha piccoli scalini e una piccola interruzione al punto d'incrocio con l'orizzontale (entro 2 px, p99 sotto 1 px). Lo spessore è 0,6–1,35 px per tratto (originale sfumato); rapporto inchiostro 1,02.
- Font nel viewBox: 14,29 px su 690 di altezza = 23 px a figura alta 1080: sopra i 22 richiesti.
