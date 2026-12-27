# Controllo capo10 — giro 2 (Pantaloni alla capri, pag. 37)
Metodo: cmp/capo10*_render/overlay (confronta.py) + ctrl2/d10.py (distanza orig→SVG a soglia 2,5 px vb) + ritagli ctrl2/*.png. Pink nell'overlay = solo originale, ciano = solo SVG. viewBox: tutta la figura dentro, nulla tagliato (OK, entrambe).

## DAVANTI
Difetti residui
1. DF (filo) ancora mancante in alto: nel vano della pince, x≈734–742, y≈13→58 vb (~45 px di linea assente, scarto 9,6 px). NON corretto. [ctrl2/f_top.png]
2. Punta della pince: l'originale scende ~3 px vb più giù (piccolo triangolino rosa) — ≤3 px, marginale.
3. Tratteggio orizzontale A–C (y≈692–715 vb) e orizzontale in basso (y≈1042–1057): fase dei trattini sfasata 3–5 px vb in alcuni trattini (x 719–778, 801–843, 458–550). Numero dei trattini = originale (22/19–20/20 verticali, 10 orizzontali). Sopra 2 px ma solo fase.
4. Tratto lato sx vicino A: 293–302, y 658–673: 3,3 px vb (un solo punto).
OK: pince non più spezzata; contorni lisci ai lati e agli angoli A, C (nessuno scarto >2,5 px); angoli in basso dei tratteggi ora retti (niente trattini diagonali); colore rosa (mediana rgb 239,136,144 vs orig sfocato 241,132,139: uguale); spessore ora comparabile; filo centrale, A1–C1, D–E coincidono.

Scritte (originale | SVG | ok)
| A | A | ok |
| A1 | A1 | ok |
| B | B | ok |
| B1 | B1 | ok |
| C | C | ok |
| C1 | C1 | ok |
| D | D | ok |
| E | E | ok |
| DF (ruotato −90°, bianco) | DF rotate(-90) bianco | ok |
| Pantalone 1i | Pantalone 1i | ok |
| davanti (sotto, bianco) | davanti | ok |
| Sagoma del davanti | 3 <text>: Sagoma / del / davanti | ok (frammentata; font sans vs slab, scarti 4–7 px sulle lettere) |
| Mappa / di trasformazione | 3 <text>: Mappa / di / trasformazione | ok (idem) |
Tutte <text>, nessuna mancante o in più.

PASSA? NO (DF in alto mancante).

## DIETRO
Difetti residui
1. Tratteggi orizzontali: fase dei trattini sfasata fino a 5,5 px vb (x 713–926, y 700–731; y 937–997 x 376–631). Numero trattini uguale (18/16–17/15). Solo fase.
2. Pince, parete destra: 266–272, y 119–131: 2,9 px vb (marginale).
OK: contorni (inforcatura, fianco dx vicino a C, giro vita sx) senza facce né scalini oltre 2,5 px; punta della pince ora pulita (scarto ≤2 px); angoli in basso dei tratteggi retti; DF parte alla quota dell'originale (nessuno scarto); colore rosa uguale.

Scritte (originale | SVG | ok)
| A | A | ok |
| A1 | A1 | ok |
| B | B | ok |
| B1 | B1 | ok |
| C | C | ok |
| C1 | C1 | ok |
| D | D | ok |
| E | E | ok |
| DF (ruotato −90°) | DF rotate(-90) | ok |
| Pantalone 1i | Pantalone 1i | ok |
| dietro | dietro | ok |
| Sagoma del dietro | 3 <text> | ok (frammentata, font diverso) |
| Mappa / di trasformazione | 3 <text> (Mappa / di / trasformazione) | ok |

PASSA? SÌ, con sola fase dei trattini (>2 px, non strutturale).
