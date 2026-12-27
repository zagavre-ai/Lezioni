# fig33 · controllo (quarto giro)

## Metodo
cfg/figlib.py a 4×: sagoma da maschera di luminanza; bordo esterno con vertici veri, rette ai minimi quadrati, polilinee e Bézier solo sulle curve; bordo interno per offset + maschera chiara; tacche come tagli; diritto filo (fig32 a mano da misure sui pixel, fig33 da scheletro). Testi veri `<text>` Figtree, nessun `<image>`; viewBox = originale intera.

## Misure compare.py (a 4×)
{'mean': 0.4, 'p95': 0.75, 'p99': 1.75, 'max': 74.19, 'gt15': 1.12, 'gt2': 0.85, 'ink': 0.97}

## Etichette (testo, peso, px)
| testo | peso | px |
|---|---|---|
| SAGOME DELLE MANICHE DEL CAPPOTTINO A TRAPEZIO | 800 | 14.04 |
| Si ricopiano le sagome delle due parti della manica e delle due paramonture. | 400 | 11.23 |
| Si inseriscono i relativi diritto filo. | 400 | 9.52 |
| Si aggiunge 1 cm di cucitura lungo tutti i perimetri delle sagome. | 400 | 11.23 |
| Si riportano le tacche come mostrato in figura. | 400 | 10.96 |

## Difetti trovati / corretti / residui
- Contorni: stesso metodo di fig32 (segmenti tra vertici veri, polilinee a 2–3 segmenti, Bézier con levigatura forte solo su curve vere).
- Banda: inner edge sulla maschera chiara con spostamento di ~1,5 px verso la banda (la linea scura sta nella banda, non sulla luce) + limite di offset (ring 7,0); area azzurra 1,01 dell'originale (8297 vs 8218 px a 1×; prima 1,52). Stroke 1,3 px: pixel scuri <95: 1,11, <140: 0,97 dell'originale.
- Segno '^' alla punta alta del pezzo 2 rimosso; J del diritto filo con gancio corto a sinistra.
- RESIDUI: p99 1,75 e %>2 0,85 (soglia 0,5 non raggiunta; causa non isolata: alone JPEG di tacche/diritto filo non spiega tutto); il ring non limita ovunque (il bordo interno segue ancora la maschera a pixel dove la banda è più larga), quindi lo spessore non è perfettamente costante; alla punta della manica 2 (311,45–60) la banda riempie ancora la punta; punta sinistra manica 1 meno netta; bordo interno delle paramonture lievemente ondulato; 'J' delle paramonture con gancio curvo e non ad angolo; tacche doppie della manica 1 ancora un po' grandi.

## Controlli separati (4 giri, agenti diversi da chi ha disegnato) — ESITO: NON APPROVATA, da rifinire
Corretti nei giri: macchie azzurre spurie, «^» alla punta del pezzo 2, bordo inferiore manica sinistra a curva convessa, tacche, banda azzurra (area 0,997 dell'originale, spessore ~1 px sopra l'originale), titolo ed elenco identici parola per parola; maniche 1 e 2: contorno, tacche e diritto filo coincidono.
Difetto da correggere (visibile a 1×): bordi delle due paramonture ondulati: paramontura 1, bordo superiore a S con banda variabile (circa 4,5–7,5 px a 1× contro ~4 originale); paramontura 2, angolatura a vb ≈ (662,281) dove l'originale ha un arco dolce.
Non bloccanti: punta della manica 2 (vb ≈ 311–313, 45–50) con gradino interno riempito; pixel scuri +22%.
Misure compare: p99 1,75 px, 0,85% oltre 2 px (obiettivo <0,5% non raggiunto; il max 74 px è alone JPEG attorno a tacche e diritto filo).
