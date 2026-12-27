# Figura 13 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image13.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (554×449). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.42 | 1.0 | 1.9 | 8.75 | 1.65 | 0.82 |
| disegno → originale | 0.4 | 1.0 | 1.5 | 2.5 | 0.67 | 0.05 |

Rapporto inchiostro disegno/originale: 0.93.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 12.26, 12.42, 18.28, 19.0, 19.47 px)
- Plat
- Rappresentazione dei volumi
- DAVANTI
- DIETRO
- Valore della vestibilità: v.v. +6°
- (valore indicativo; la vestibilità
- va di volta in volta messa in
- relazione al tessuto scelto)

## Note a mano (Supporto A3)
- Scarti misurati con cmp.py a 4×: originale→SVG p99 1,9 px (p95 1,0), SVG→originale p99 1,5 px (max 2,5); rapporto inchiostro 0,93; rosso 702→831 px di conteggio, scuri 7643→7853.
- Colori: figurino rosso resta rosso (#e6050f), linee nere nere; titoli arancione (239,125,37); divisore centrale tortora a 1,3 px.
- Scritte vere `<text>` Figtree, verificate a occhio una per una: «Plat», «Rappresentazione dei volumi», «DAVANTI», «DIETRO», «Valore della vestibilità: v.v. +6°», «(valore indicativo; la vestibilità», «va di volta in volta messa in», «relazione al tessuto scelto)». Identiche all'originale. Corpo ≥ 12 px nel viewBox (alto 449) = ≥ 29 px a 1080 p. L'originale è un carattere con grazie; Figtree è senza grazie (richiesto).
- I 7 bottoni (cerchietti grigi con puntino) sono disegnati a mano come `<circle>` sulle posizioni misurate dell'originale.
- Difetti residui onesti: il figurino a destra (tratto sottile nero e rosso) è spezzato in più tratti dove nero e rosso si incrociano; le righe orizzontali della griglia hanno piccoli vuoti dove attraversano il corpo; il doppio tratto delle gambe è reso come un tratto più spesso; 0,8% dei pixel oltre 2 px (max 8,75 px, su tratti sottili del figurino). Il controllo con agente separato NON è stato fatto.
