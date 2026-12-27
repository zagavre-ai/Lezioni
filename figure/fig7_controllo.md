# Figura 7 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image7.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (586×562). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.27 | 0.56 | 0.79 | 8.28 | 0.37 | 0.28 |
| disegno → originale | 0.34 | 0.75 | 1.0 | 43.29 | 0.37 | 0.34 |

Rapporto inchiostro disegno/originale: 1.01.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 11.5, 14.13, 15.07 px)
- A1
- A
- E
- X
- X1
- F
- I
- L
- L1
- M1
- M
- G2
- H
- G1
- G
- H2
- H3
- H1
- H4
- N1
- N
- B
- C
- D
- H5
- D1
- D2
- O1
- O
- A
- M1
- B
- C
- D
- D1
- Tracciato del dietro e del davanti affiancati
- Sagoma del davanti
- CP1
- v.v. +6°
- Davanti
- centro davanti DF

## Verifica a vista (aggiunta a mano)
- Affiancato originale/disegno a 3–6× guardato a pezzi: angolo in alto a sinistra (A1, A, E, X, X1, F, I, L, L1, M1, M, G2), parte centrale (H, G1, G, H2, H3, H1, H4, N1, N, H5, O), basso (D1, D2, O1, D1 a destra), pattern di destra (A, M1, B, C, D, D1) e sagoma azzurra. Tutte le sigle sono presenti, identiche e col colore dell'originale (azzurro/grigio). Nell'azzurro: «centro davanti DF» (ruotata, dal basso verso l'alto), «CP1», «v.v. +6°», «Davanti», in bianco, leggibili. Titoli: «Tracciato del dietro e del davanti affiancati» e «Sagoma del davanti».
- Dimensione scritte: le sigle sono a 11,5 px nel viewBox alto 562 px → ≈22,1 px a figura alta 1080. Nell'originale le sigle sono più piccole (maiuscole ≈ 7–8 px → ≈ 14–15 px a 1080): le ho ingrandite per arrivare a 22 px. Anche le scritte nell'azzurro sono a 11,5 px (≈ 22 px a 1080); i titoli sono a ≈ 28 px.
- Tratteggio rosso: nell'originale è rosso pieno (3 px tratto / 1 px vuoto, spessore ≈ 1 px). Ridisegnato come tratteggio vero (#eb404c, stessa cadenza, spessore 0,85) sulle rette misurate col baricentro del rosso dell'originale (le rette sono leggermente inclinate: seguite con spezzate): 6 orizzontali (A1 e A a y≈24,5 e 30; B 137,5; C 212,5; D 292,9; D1 491,5), le 6 verticali, le due diagonali E–F e X–X1, l'arco del pattern di destra (M1→B), i tratti brevi vicino a L1, F e D1. Il tratteggio rosso non è più perso.
- Le linee guida celesti H2 e H3 sono segmenti veri (celeste #00a0e5, spessore ≈ 0,6).

## Difetti residui (onesti)
- Il carattere delle sigle è Figtree (sans), l'originale usa un carattere con grazie: forma delle lettere diversa, posizione coerente (±1 px).
- Tratteggio rosso: il conteggio «rosso» del confronto automatico (2320 contro 475) non è confrontabile perché nell'originale il rosso sfocato supera di rado la soglia; posizione e cadenza sono invece corrette (nessun residuo di rosso oltre 2 px, tranne piccoli pezzi vicino alle sigle).
- Linee grigie: qualche piccola irregolarità (≤ 1 px) lungo le curve (p. es. tra N1 e O), e il tratto H1–H5 è reso come un solo tratto un po' più spesso perché i due lati dell'originale sono molto vicini.
- Punta della pince nell'azzurro (sotto «centro davanti DF»): piccola irregolarità (≈ 1 px) nel punto in cui il filo grigio incontra il vuoto bianco.
- «max» 8 px / 43 px nelle tabelle: pochi pixel ai bordi di scritte escluse (margine di 2 px) e il titolo in basso, p99 ≤ 0,9 px.
- Il controllo con agente separato NON è stato fatto da me: solo misure automatiche e controllo a vista mio.

## Rifinitura (seconda passata)
- **Linee H1→H5 e H4→H5**: tolti i tratti spezzati e il tratto spesso (1,5 px); ora due rette da 1,1 px grigio, da H1 (106,9; 212) e H4 (110,4; 212) fino al punto H5 (97,4; 266,7), dove l'originale le fa convergere.
- **Pince sulla sagoma azzurra** (x≈505–517, y 219–265): tolti la forcella grigia, il gambo grigio e l'alone azzurro scuro. Ora è un cuneo bianco che si stringe fino alla punta (505,4; 265,8), con la larghezza misurata riga per riga sull'originale (3,6 px a y 218 → 0,3 px alla punta) e un filo grigio chiaro come nell'originale.
- **Contorno della sagoma azzurra**: tolto il filo azzurro scuro (#00a0e5) lungo tutto il bordo; resta solo il filo grigio sottile come nell'originale.
- Misure dopo la rifinitura: sopra. Il «disegno → originale» sale un poco (% >1,5 px da 0,08 a 0,37) perché il bordo azzurro è ora più sottile dell'originale, che ha l'antialiasing largo.

## Residui (onesti)
- Il cuneo della pince si aggancia al taglio del contorno con un piccolo scalino (<0,4 px) a y≈219.
- Il filo grigio del contorno della sagoma ha qualche interruzione breve (≈1–2 px) e un piccolo tratto più scuro vicino al giro manica (x≈465, y≈38); il pince è più netto dell'originale, che è sfumato.
- Nessun controllo con agente separato da parte mia: solo misure e vista affiancata a 4×–12×.
