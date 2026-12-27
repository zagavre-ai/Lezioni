# Controllo N=9 · maxigonna a sirena con strascico dietro (fig_t9.py)
Metodo: misure dal codice (primitive in cm) contro pdf.txt pp. 37-40; anteprima + sovrapposizione automatica (adattamento affine alla figura della prof, scarti misurati in px dell'originale: dietro 3,8 px/cm, davanti 4,3 px/cm) e lettura a 4× delle zone; scritte e voce riletti. File: fig_t9.py (backup prima delle correzioni: scratchpad c912/fig_t9.orig.py).

## T9_dietro
Misure verificate (tolleranza 0,001): B(0;105) E(0;135) [BE=30] D(-21;105) F(-21;135) [DF=30] G(-9,8;0) H(-9,8;135) [GH ∥ AE] I(20;135) [EI=20] L(0;50) [AL=50] M(-9,8;50) [GM=50] N(-21;130) [FN=5 in su] O(-21;110) [DO=5] P(-41;110) [OP=20, ∥ al fondo] R(-9,8;130) S(1,4;130) [RS=NR=11,2]: tutte esatte.
DIFETTI trovati e CORRETTI
- Curva P–S: punti misurati sul disegno sbagliati nel primo tratto (es. a x=45 y=462 invece di 474): la curva usciva fino a ~4 cm dal disegno (quasi retta invece di concava). Rifatta con 12 punti rilevati dal pixel.
- Curva M–S: punto (150;450) sbagliato (reale 142): fino a 2 cm. Rifatta.
- Curva L–I: punti (195;400),(215;450) sbagliati di 6-8 px (≈2 cm). Rifatta.
- Curva N–I: scarto fino a 3 px (0,8 cm). Rifatta.
- Etichette: «S» sopra la linea del fondo, «O» toccata dalla curva M–N, «B» toccata dalla curva L–I → spostate (nessuna lettera sovrapposta o mancante).
- Voce: invece di «Il tratto in vita, da A a I e da C a L, resta com’è» (frase non nel PDF, nel davanti) → tolta.
Dopo le correzioni: curve C–Q, Q–P, M–N, N–I a ≤1 px (orig); P–S, M–S, L–I entro ~1 cm.
RESIDUI (non corretti, decisione master)
- Valori dedotti dal disegno perché il testo non li dà: larghezza telo laterale 21 cm (D, F; nel disegno 20,4: 0,6 cm di scarto), C(-19;-1) (1 cm sopra la vita), G a 9,8 cm da A, ripresa (apice a 13,7 cm; lati a -11,9/-7,7).
- Il disegno della prof non è in scala col testo: L, M, Q stanno a ~42 cm (testo 50), O a ~7 cm sotto D (testo 5), P a ~16,5 cm da O (testo 20). Seguito il testo (come il disegnatore): per questo P–S, M–S, L–I restano fino a 1,3–1,8 cm dal disegno. Sovrapposizione globale: scarto medio 2,1 px orig, massimo 13 px (≈3,4 cm) a P e S.
- Q è a y=50 (come L e M, come nel disegno): ma «50 cm dal punto C» con C 1 cm sopra la vita darebbe y=49 (anomalia/dubbio: 1 cm).
- S cade 1,4 cm oltre la linea AL (come da testo NR=11,2 > RH=9,8); nel disegno sta a sinistra.
- Nel disegno la prof scrive «Mappa del dietro con lettere di trasformazione» e le didascalie delle sagome: non riportate (il titolo è nel chip).

## T9_davanti
Misure verificate: B(0;105) D(22,5;105) E(0;110) F(22,5;110) [BE=DF=5] G(-20;110) H(42,5;110) [EG=FH=20] I(0;50) [AI=50] L(22,5;50) fondo +2,5 al centro: esatte.
CORRETTI: curve C–L (6 px), I–G (fino a 8 px ≈ 2 cm), L–H (5 px) rifatte sui punti reali: ora ≤1 px dal disegno. Voce: tolta la frase non presente nel PDF.
RESIDUI: valori dedotti: larghezza 22,5 cm (B–D, E–F), C(18,75;-1,85), ripresa. C→L misura 51,99 cm lungo il fianco (50 solo in verticale da y=0): dubbio. Il fondo: testo «più lunga di 2,5 cm al centro» → curva a +2,5; nel disegno la freccia al centro è ~4,9 cm. I e L a ~43 cm nel disegno (testo 50), B→E ~7 cm (testo 5): seguito il testo. Sovrapposizione globale: scarto medio 1,8 px, max 6 px (fondo).

## T9_sagome_dietro e T9_sagoma_davanti
Contorni derivati dalla mappa: scarto medio 1,4/1,9 px orig (sagoma laterale/centrale), max 7 px a P (conseguenza di P a -41). Telo laterale e centrale affiancati (nella mappa sono sovrapposti).
DIFETTI CORRETTI
- «Telo laterale» e «Telo centrale» (bianco su bianco) uscivano dal pezzo → tagliate/illeggibili. Ora a 30 px dentro il pezzo (margini ≥12 px), margine della figura ridotto per ingrandire (pad 24).
- DF: testo a metà linea invece che nel tratto basso come nella prof (y 62→76 laterale/centrale; davanti 46→60,2); linea DF del davanti riposizionata (x 8,1→7,4; y 22,5–70 → 21,9–67,7 misurate); «Gonna 1h / Davanti» spostata (x 13,2→10,5) e interlinea corretta.
- Voce: tolte le descrizioni non nel PDF («fondo più lungo che forma lo strascico», «centro davanti dritto, ripresa in vita…»).
RESIDUI: scritte nel pezzo 30 px ora tutte ≥30. Didascalie della prof («Sagome del dietro», «Sagoma del davanti») non riportate. DF del davanti x=7,4 (dedotto; prima 8,1).

## Controlli 4 e 5
- Nessun elemento raster, nessun punto fuori da 880×820, nessun testo tagliato (controllo automatico sulle larghezze reali Figtree Bold).
- Voce: solo contenuti del PDF, numeri in lettere, nessun nome della docente; coerente col chip. Verifica sigle: «UA» non compare in N=9; «DF» sempre spiegato («drittofilo…») o in sagome.
Non verificato: pronuncia delle lettere dei punti; confronto a 4× del testo-aggiunto «Gonna uno h» (lettura voce).
