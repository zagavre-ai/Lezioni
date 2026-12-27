# fig32 · controllo (quarto giro)

## Metodo
cfg/figlib.py a 4×: sagoma da maschera di luminanza; bordo esterno con vertici veri, rette ai minimi quadrati, polilinee e Bézier solo sulle curve; bordo interno per offset + maschera chiara; tacche come tagli; diritto filo (fig32 a mano da misure sui pixel, fig33 da scheletro). Testi veri `<text>` Figtree, nessun `<image>`; viewBox = originale intera.

## Misure compare.py (a 4×)
{'mean': 0.36, 'p95': 1.0, 'p99': 1.25, 'max': 1.75, 'gt15': 0.02, 'gt2': 0.0, 'ink': 0.98}

## Etichette (testo, peso, px)
| testo | peso | px |
|---|---|---|
| SAGOME DEL CAPPOTTINO A TRAPEZIO | 800 | 14.04 |
| Si ricopiano le sagome del dietro, del carré, del davanti, del fianchetto, della paramontura davanti. | 400 | 11.23 |
| Si inseriscono i relativi diritto filo. | 400 | 9.52 |
| Si aggiunge 1 cm di cucitura lungo tutti i perimetri delle sagome, ad eccezione del fondo davanti (compreso il fian- | 400 | 10.29 |
| chetto e la paramontura) e del fondo dietro ai quali si aggiungono 5 cm per l’orlo. | 400 | 10.29 |
| Si riportano le tacche come mostrato in figura. | 400 | 10.96 |

## Difetti trovati / corretti / residui
- Contorni: cambiato metodo. Lati dritti = segmenti L tra vertici veri (rette ai minimi quadrati sui pixel del contorno, vertici = intersezione delle rette, ≤1,2 px); lati leggermente spezzati = polilinea di 2–3 segmenti (come l'originale); curve vere (giromanica, scollo) = Bézier con levigatura gaussiana σ≈1,75 px. Rimosse le onde dei lati lunghi (verificato a vista a 3,6–4,5× su tutti i pezzi).
- Banda blu: bordo interno = offset del bordo esterno (distance transform) con ring 5,0 px, oltre alla maschera a pixel solo sulla zona dell'orlo; area azzurra 1,00 dell'originale (13027 vs 13022 px, conteggio a 1×).
- Tratto scuro: stroke 0,8 px (prima 0,95). Pixel scuri <95: 0,84; <140: 1,04 dell'originale. Il rapporto 1,55 indicato dal controllo non lo riproduco con la mia soglia; ho scelto lo stroke che tiene entrambe le soglie vicine a 1.
- Angoli interni vivi (fondo dei pezzi, carré, alto pezzo 1); fondo dei pezzi 4–6 ora a tratti dritti (polilinea) come l'originale.
- Diritto filo, pince, tacche come al giro precedente.
- RESIDUI: scollo dei pezzi 5 e 6 reso come arco morbido senza l'angolo vivo con tacca a (170,66)/(277,66) (si vede un angolo, ma meno netto); pince del pezzo 6 ancora un triangolo azzurro pieno sottile e non una V a due tratti; lato sinistro del pezzo 2 con lieve rigonfiamento (c'è anche nell'originale ma ridotto); banda del carré quasi uniforme ma con piccole variazioni sul fondo; dentino del pezzo 2 (174,102) e tacche piccole (pezzo 1 y≈210, fondo pezzo 6) non perfette.

## Controlli separati (4 giri, agenti diversi da chi ha disegnato) — ESITO: NON APPROVATA, da rifinire
Corretti nei giri: diritto filo mancanti, tacche, angoli, banda azzurra (area 0,996 dell'originale, spessore costante entro ~1 px), contorni a rette vere, fondo dei pezzi dritto, titolo ed elenco identici parola per parola.
Difetti BLOCCANTI ancora presenti (ultimo controllo): (1) scollo del pezzo 2 (davanti), vb ≈ x147–180, y47–60: profilo spigoloso (diagonale + angolo + orizzontale) invece di curva morbida; (2) lato destro del pezzo 2 gonfio a y≈25–100 e di nuovo ~y190, e lato interno con pancia: l'originale è quasi verticale poi curva morbida.
Medi: banda più larga dell'originale sul lato destro dei pezzi 2, 4 (carré) e 5 (1–2 px); piega a gancio sul bordo interno del pezzo 5 (vb x482–495, y195–225); angoli interni arrotondati nel carré.
Non bloccanti: pince del pezzo 6 è un triangolo pieno sottile (originale: due lati sottili); scollo pezzo 5 meno netto; tacche piccole (pezzo 1 y≈210, fondo pezzo 6) approssimate; pixel scuri +37% (contorno più marcato).
Misure compare: p99 1,25 px, 0,00% oltre 2 px (non vede le linee interne: il giudizio vale la verifica a vista).
