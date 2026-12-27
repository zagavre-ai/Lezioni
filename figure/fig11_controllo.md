# Figura 11 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image11.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (736×327). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure dopo la correzione (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.35 | 0.75 | 1.25 | 2.75 | 0.51 | 0.15 |
| disegno → originale | 0.33 | 0.75 | 1.0 | 1.75 | 0.02 | 0.0 |

Rapporto inchiostro disegno/originale: 0.97 (prima 1.07). Pixel scuri (<130): 4912 contro 4713 dell'originale (+4%).

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 12.0, 14.29, 14.98 px)
- PLAT
- DAVANTI
- DIETRO
- Eventuale mascherina per la posizione della tasca che
- permette una corretta posizione in allineamento con il
- centro davanti.

## Correzioni dopo il controllo separato
1. Tratti neri più sottili: spessori ridotti al 95% e linee ritracciate con meno semplificazione; i due cappotti ora hanno lo stesso inchiostro dell'originale.
2. Alone grigio tolto: il riempimento grigio ora esiste solo nella sagoma di destra (prima i pixel sfumati dei tratti venivano letti come grigio).
3. Alamari (4 coppie): ora contorni ovali sottili (0,6 px) con la linea interna; il perno al centro resta tratto pieno.
4. Cucitura sul centro davanti: tratteggio regolare vero (`stroke-dasharray`, grigio, da y≈96 a y≈285) che segue la linea; tolti i trattini sporchi che si erano formati a y≈230–245.
5. Sagoma grigia: bordo grigio scuro (#6a6a6a, 0,55 px) continuo, come nell'originale; prima era nero e interrotto.

## Note a mano (Supporto A3)
- Scritte vere Figtree, identiche all'originale (che ha un carattere con grazie; Figtree no, richiesto). Il divisore verticale grigio è una `<line>` a x=358,5.
- Controllo a occhio con ritagli 4×–12× affiancati: cappotti, alamari, cucitura, sagoma.
- Residui onesti: (a) gli alamari sono semplificati: l'originale ha dettagli interni minimi e grigi, qui restano ovali + linea interna, e alcuni tratti del perno centrale sono un po' diversi; (b) la linea del centro davanti nell'originale è grigia (~115) e larga ~1,6 px, qui è nera più sottile (stesso inchiostro); (c) tratteggio degli orli delle tasche e dei polsi non riprodotto come punti: resa con tratto continuo; (d) il tratteggio della cucitura del dietro è reso come linea sottile continua; (e) 0,15% dei pixel oltre 2 px (bordo della sagoma grigia, max 2,75 px). Nuovo controllo con agente separato NON ancora fatto.
