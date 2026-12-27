# Figura 4 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image4.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (554×373). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.37 | 0.75 | 1.25 | 4.81 | 0.62 | 0.29 |
| disegno → originale | 0.41 | 1.0 | 1.58 | 2.57 | 1.1 | 0.38 |

Rapporto inchiostro disegno/originale: 1.01.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 12.26, 12.42, 16.13, 19.0, 19.47 px)
- Plat
- Rappresentazione dei volumi
- DAVANTI
- DIETRO
- Valore della vestibilità: v.v. +6°
- (valore indicativo; la vestibilità
- va di volta in volta messa in
- relazione al tessuto scelto)

## Verifica a vista (aggiunta a mano)
- Affiancato e overlay a 4× guardati per intero. Scritte controllate una per una contro l'originale: «Plat», «Rappresentazione dei volumi» (titolo arancione, larghezza adattata all'originale con textLength), «DAVANTI», «DIETRO», «Valore della vestibilità: v.v. +6°», «(valore indicativo; la vestibilità», «va di volta in volta messa in», «relazione al tessuto scelto)»: identiche lettera per lettera. Il paragrafo è a 19 px nel viewBox alto 373 px: a figura alta 1080 px diventa ≈55 px; le etichette DAVANTI/DIETRO sono ≈12,3 px → ≈36 px a 1080. Tutte sopra 22 px.
- Colori: nero (con le linee scure), rosso della sagoma sul corpo, divisore beige verticale tra le due metà (aggiunto: prima mancava), alamari in salmone chiaro ridisegnati a mano (4 coppie di ellissi) perché nell'originale sono sbiaditi.
- Il rosso dell'originale è anche mescolato al nero (linea centrale, spalle): rosso e nero tracciati separatamente, il nero ha la precedenza dove i due si sovrappongono.

## Difetti residui (onesti)
- Il corpo della figura nel riquadro a griglia è nell'originale un JPEG sfocato con rosso e nero sovrapposti: il tracciato lì ha qualche tratto spezzato (cappuccio rosso a tratti, qualche trattino nero sul busto e sulle mani) e il rosso del cappuccio ha un tratto più spesso a sinistra. Gli scarti restano sotto 2 px ma l'aspetto è meno pulito che nei due cappotti a sinistra.
- Griglia e linee scure sono nere piene; nell'originale sono grigio scuro (~72) per l'antialiasing: spessore equivalente, colore leggermente più scuro.
- Gli alamari (toggle) sono ellissi mie in posizione stimata sull'originale (±1 px), non tracciati.
- Il controllo con agente separato NON è stato eseguito da me: solo controllo numerico + vista mia.
