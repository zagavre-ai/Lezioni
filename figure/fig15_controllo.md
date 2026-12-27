# Figura 15 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image15.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (607×664). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.19 | 0.5 | 0.56 | 1.25 | 0.0 | 0.0 |
| disegno → originale | 0.19 | 0.5 | 0.5 | 1.0 | 0.0 | 0.0 |

Rapporto inchiostro disegno/originale: 1.00.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 10.99, 11.0, 11.14, 11.18, 11.31, 11.61, 14.13, 14.29 px)
- CP1a
- v.v. +6°
- Dietro
- DF
- CP1a
- v.v. +6°
- Carré sovrapposto
- DF
- Mappa del dietro del cappotto a doppio petto.
- Sagome del dietro e del carré sovrapposto

## Controllo a vista (4×)
- Scritte controllate una per una: «CP1a», «v.v. +6°», «Dietro», «DF» (ruotato, nel dietro), «CP1a», «v.v. +6°», «Carré sovrapposto», «DF» (ruotato, nel carré), didascalie «Mappa del dietro del cappotto a doppio petto.» e «Sagome del dietro e del carré sovrapposto». Tutte identiche all'originale, lettera per lettera, anche accento di «carré» e il punto finale della prima didascalia.
- Colori: azzurro (10,186,238) come l'originale; tratteggio rosso e linee grigie (111,111,110). Il tratteggio rosso è al posto giusto (±1 px) ma i trattini sono un po' irregolari di forma.
- Nell'originale il carattere delle scritte è un serif; qui Figtree, come da regola. Le scritte bianche sono piccole come nell'originale (font 11 px nel viewBox alto 664; a figura alta 1080 px sono ≈ 18 px, sotto i 22 richiesti): è la dimensione dell’originale, dichiarato.
- Residui: il contorno dei pezzi azzurri ha un filetto grigio sottile; i tre tratteggi rossi sono 113 px di inchiostro totale, contro 57 (conteggio a pixel puri) dell'originale che ha rosso più sfumato.
