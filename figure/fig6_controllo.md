# Figura 6 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image6.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (454×535). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.29 | 0.71 | 1.06 | 7.5 | 0.67 | 0.55 |
| disegno → originale | 0.29 | 0.75 | 0.79 | 25.3 | 0.14 | 0.11 |

Rapporto inchiostro disegno/originale: 1.00.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 10.88, 11.0, 11.18, 14.13, 15.28 px)
- F
- I
- E
- A
- L1
- L
- A1
- M2
- M1
- M
- B1
- B
- G
- H
- N1
- C1
- N
- C
- O2
- O
- D2
- D
- O3
- O1
- D3
- D1
- Tracciato del dietro
- Sagoma del dietro
- CP1
- v.v. +6°
- Dietro
- DF

## Verifica a vista (aggiunta a mano)
- Affiancato a 2× e dettagli a 3–4× guardati per intero (parte alta, centro, basso, sagoma azzurra). Tutte le scritte presenti e identiche all'originale lettera per lettera: F, I, E, A, L1, L, A1, M2, M1, M, B1, B, G, H, N1, C1, N, C, O2, O, D2, D, O3, O1, D3, D1 (blu o grigio come nell'originale), «Tracciato del dietro», «Sagoma del dietro», e in bianco sull'azzurro «CP1», «v.v. +6°», «Dietro», «DF» (ruotata, a fianco della linea del filo).
- Dimensione scritte: le sigle sono a 11 px nel viewBox alto 535 px → ≈22,2 px a figura alta 1080. Nell'originale le sigle erano più piccole (altezza maiuscole ≈ 7 px, equivalente a ≈ 20 px a 1080): le ho ingrandite del 10% per arrivare a 22 px, restando accanto ai punti. Titoli e scritte nell'azzurro (≈ 22–31 px a 1080) già sopra soglia.
- Tratteggio rosso: nell'originale è sbiadito (rosa) perché la figura è piccola. Ridisegnato come tratteggio vero rosso (#eb404c), 3 px tratto / 1 px vuoto, spessore 0,65: orizzontali a y ≈ 25,5 / 133 / 208 / 288,1 / 486,1; verticali a x ≈ 48 / 74,3→75,2 (leggermente inclinata come nell'originale) / 161,5→161,1; arco G–M1 a puntini. Le posizioni sono state misurate col baricentro del rosso nell'originale.
- Le due linee guida celesti M2 e M ridisegnate come segmenti (spessore 0,6). Punti neri (cerchi) conservati.
- Il conteggio dei pixel «rosso» del confronto (619 contro 111) non è confrontabile: nell'originale il rosso è pallido/sfocato e quasi non supera la soglia; il tratteggio c'è, tutto, nello stesso punto.

## Difetti residui (onesti)
- Il carattere delle sigle e dei titoli è Figtree (sans), l'originale usa un carattere con grazie: forma delle lettere diversa, posizione e dimensione coerenti.
- Grigi: le linee grigie sono `#6f6f6e` con spessori misurati (0,3–1,35); sullo schermo risultano un po' più scure/nitide dell'originale, che è sfocato (non più chiare).
- Una piccola irregolarità del tracciato grigio (≈ 1 px) lungo il lato sinistro tra N1 e O2.
- «max» 7,5 px / 25 px nelle tabelle: pochi pixel vicino ai bordi delle scritte (box esclusi dal confronto con margine di 2 px) e a una scritta; p99 ≤ 1,1 px.
- Il controllo con agente separato NON è stato fatto da me: solo misure automatiche e controllo a vista mio.
