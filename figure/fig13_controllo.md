# Figura 13 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image13.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (554×449). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.38 | 0.75 | 1.5 | 6.5 | 0.99 | 0.55 |
| disegno → originale | 0.4 | 1.0 | 1.52 | 2.36 | 1.11 | 0.07 |

Rapporto inchiostro disegno/originale (somma della copertura, cmp.py): 0.98. A soglia 235 sul minimo dei canali (pixel con alone di sfocatura inclusi): 11 227 / 19 632 = 0.57; a soglia 215: 0.67. L'originale è una scansione sfocata: l'alone chiaro attorno ai tratti conta nella soglia, il disegno ha bordi netti.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 12.26, 12.42, 18.28, 19.0, 19.47 px)
- Plat
- Rappresentazione dei volumi
- DAVANTI
- DIETRO
- Valore della vestibilità: v.v. +6°
- (valore indicativo; la vestibilità
- va di volta in volta messa in
- relazione al tessuto scelto)

## Note a mano (Supporto A4, rifacimento 27/12)
- Linee rifatte con un tracciatore nuovo (non più `vec.py` sul nero/rosso): ogni pixel è separato in copertura nera e copertura rossa (miscela lineare nero/bianco/rosso), poi scheletro a 4×, potatura dei rametti, **ponti tra gli estremi allineati** (nero e rosso trattati ognuno col suo colore, i tratti si incrociano ma restano continui) e tratti uniti in catene, lisciati e semplificati. Il rosso resta rosso (#e6050f), il nero nero.
- **Griglia**: 9 righe orizzontali e 3 verticali sono segmenti veri e dritti, interi (anche dove attraversano il corpo), con spessore misurato su un tratto pulito (0,94–1,41 px le righe, 1,54–1,65 px le verticali), estremi a spigolo vivo: nessun angolo smussato (angolo alto destro x≈485,5, y≈46,5 controllato a 16×). Prima di tracciare, la griglia è stata sottratta dalla copertura del nero, così le curve del corpo non si agganciano ad essa.
- **Figurino**: ricostruiti tratti continui di collo e busto (lato sinistro nero), colletto e rever (bordi rossi con le due punte), pettorale nero, braccia e mani, orlo rosso intero (y≈257), linee rosse verticali di davanti e dietro. Bottoni: 6 cerchietti (anello rosato + puntino) sulle posizioni misurate dell'originale.
- **Gambe**: le due curve interne e la verticale della griglia sono tre tratti distinti; nella fascia x 415,5–424,5, y>195 lo spessore dei due contorni è limitato a 0,95 px (non c'è più la barra nera spessa).
- **Plat**: tratti con spessore misurato (mediana 1,1 px, massimo 1,6 px, prima fino a 3 px); colletto e maniche seguono la linea reale (curve, non poligoni); bottoni (7 cerchietti grigi) ricentrati a 0,1 px sull'anello originale; tacche piccole sui fianchi (4) e nodo del sellino del DIETRO ripristinati; linea grigia verticale al centro del collo (tratto chiaro, tono misurato) presente.
- Colori: titoli arancione (239,125,37); divisore centrale tortora a 1,3 px; testo scritte invariato (8 scritte vere `<text>` Figtree, non toccate).
- Difetti residui onesti:
  1. Scarti: p99 1,5 px in entrambe le direzioni (≤ 2 px); lo 0,55 % dei pixel dell'originale resta oltre 2 px (max 6,5 px), quasi tutto nel figurino (dita della mano destra, punte dei rever, doppie linee rosse vicinissime).
  2. Il nero sotto il rosso (spalla destra e collo, dove la prof ha ripassato in rosso sul nero) si vede solo dove sbuca ai lati del rosso, come nell'originale; non ho aggiunto nero che lì non si vede.
  3. Dettagli minuti non riprodotti: segnetti all'inguine e alle caviglie, dita della mano destra rese più grosse e meno numerose, due curve interne delle gambe quasi fuse con la verticale della griglia nella parte bassa (entro 1 px).
  4. Raccordi dove un tratto si divide (arco del seno a x≈400,y≈128) hanno un piccolo angolo che l'originale non ha.
  5. A soglia 235 l'inchiostro è 0,57 dell'originale (vedi sopra): tratti netti contro tratti sfocati; la somma di copertura torna a 0,98.
  6. Il controllo con agente separato NON è stato fatto da me: va fatto da un'altra sessione.
