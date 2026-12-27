# Controllo indipendente capi 6-7
Metodo: SVG reso a 4x (renderer proprio in ctrl/c67/, perché ctrl/ e t/_r.html erano condivisi e sovrascritti da altri processi), overlay su orig/*_4x.png, mappa delle distanze sui bordi (soglia 1,8 px viewBox, testi esclusi) + ispezione a ritaglio 8–14x. Coordinate in px viewBox (altezza 1080). Il raster originale ha blur ≈1 px nativo (≈2 px vb): scarti ≤2 px non elencati.

Difetto trasversale a tutti e tre: i <text> usano Figtree (sans) con textLength forzato; l'originale è un serif (tipo Rockwell). Forma lettere diversa, posizioni/ingombri ok salvo dove indicato.

## capo6 («Pantaloni lunghi tasca a imbuto», davanti, p.24)
viewBox 1475,12×1080 copre tutto (bbox orig x36–3116 / y26–2246 a 4x; SVG uguale). Linee interne del filo (DF) tutte presenti. Nessuna linea mancante di contorno.
Difetti geometrici:
1. Bordo destro mappa, tra H1 e C (x≈318–331, y≈171–207): SVG scostato fino a ~2,5 px a sinistra dell'originale, con una piccola «gobba»/scalino spurio di ~3 px a x≈322–328, y≈177–183 assente nell'originale (orig: linea continua liscia). Sopra, la verticale dell'SVG si interrompe a y≈172 e riparte sfalsata.
2. Tacca sinistra della mappa (x≈103–111, y≈596–607, livello ginocchio/E): nell'originale sono due piccoli trattini orizzontali (tacca a staffa, ~3–4 px a destra della linea, distanza ~5 px); nell'SVG assenti (resta solo la retta). Mancante.
3. Punta della «Sagoma del davanti fianco» (x≈1059–1068, y≈773–784): l'originale si allunga ~7–10 px più in basso; SVG tronca la punta (e lato destro ~1 px interno nell'ultimo tratto).
4. Curve ai limiti (≈2 px, soglia 2 px): bordo destro «Sagoma della controtasca» (x≈1372–1390, y≈470–504); bordo destro rettangolo bottoniera (x≈1453–1461, y≈106–121 e 286–294, ~2 px); curva destra davanti x≈1406–1415, y≈580–627; x≈1320–1326 y≈945–974. Marginali, non corretti.
Scritte (orig | SVG | ok):
A1,B1,A,B,F,G,H,H1,C,I,D,E (celesti) | stessi, presenti, posizione ok | ok
«Mappa di trasformazione» | idem (in 3 elementi: «Mappa», «di», «trasformazione») | ok
«Sagoma del davanti» | ok | ok
«Pantalone 1e» / «davanti» (bianco, 2 righe) | ok | ok
«Sagoma della cintura» | ok | ok
«Sagome delle / bottoniere dx e sx» | ok | ok
«Sagoma del / davanti fianco» | ok | ok
«Sagoma della / controtasca» | ok | ok
«Sagoma della / controtasca interna» | ok | ok
DF ×4 (−90°, bianco: bottoniera, fianco, controtasca, controtasca interna) | 4 <text> DF rotate(−90), posizioni coincidenti | ok
Illeggibili: nessuna.

## capo6_dietro (p.25)
viewBox 891,14×1080 copre tutto. 
Difetti:
1. MANCANTI 4 linee interne nelle sagome: (a) linea verticale in «Sagoma della controtasca» (x≈777, y≈272–337, lunga ~65 px); (b) linea verticale in «Sagoma della controtasca interna» (x≈777, y≈491–553); (c) trattino divisorio in ciascuno dei due pezzi «paramontura interna» (x≈748, y≈23–50 e x≈826, y≈14–39). L'SVG ha solo 2 linee interne (filo del dietro e linea fianco).
2. Linea del filo del «Sagoma del fianco dietro» (x≈772–776, y≈696–760): nell'SVG inclinata (772,4→776,1; +3,7 px in x), nell'originale verticale (x≈773).
3. «DF» accanto alla «Sagoma dei cinturini» (x≈842, y≈118–136): nell'originale è ruotato −90° (si legge dal basso verso l'alto) e piccolo; nell'SVG è orizzontale, non ruotato, compresso (textLength 11,5 su font 25), cyan. Orientamento sbagliato.
4. «Pantalone 1e» e «dietro» (bianchi) troppo grandi: orig larghezza ≈87 px e ≈41 px; SVG textLength 155 e 54,7 (≈1,8× e 1,3×). Corpo carattere ≈22,5 contro ≈13 dell'originale. Centro corretto ma testo sproporzionato.
5. Bordo sinistro gamba/H1 (x≈45–59, y≈194–236): scarto fino a 3–3,9 px; nella zona la «V» della pince è fatta con il vertice più basso e stretto; la tacca (y≈222) è a V stretta ~2 px invece della gobba tonda ~4 px a destra dell'originale.
6. Tacca di D (x≈231–243, y≈501–512): originale sporge ~3,3 px a sinistra, SVG la fa più piccola/spostata (scarto 2,5–3,3 px). Tacca destra gamba (x≈612–617, y≈272–284) e altre tacche piccole: forma più grossolana, scarto ≈2,5 px.
7. Punta «Sagoma del fianco dietro» (x≈755–765, y≈994–1006): orig più lunga ≈6 px; SVG tronca.
8. Curva destra gamba, mappa (x≈545–560, y≈99–234) poligonale a spezzate con scarti 1,8–2,5 px.
9. «E1 F1» è un unico <text> (textLength 33 per 5 caratteri, compresso); nell'originale sono due scritte separate «E1» e «F1». 
Scritte (orig | SVG | ok): A1 ok; B1 ok; E1 / F1 ok ma fusi in un elemento (vedi 9); A,B,E,F,H1,H,I,G,C,L,D ok; «Mappa di trasformazione» ok (due elementi, spaziatura «di  trasformazione» più larga); «Sagoma del dietro» ok; «Pantalone 1e / dietro» testo ok, dimensione NO; DF×7 (2 paramontura, cinturini, dietro, controtasca, interna, fianco): presenti 7+1; cinturini orientamento NO; «Sagome della / paramontura interna» ok; «Sagoma dei cinturini» ok; «Sagoma della controtasca» ok; «Sagoma della / controtasca interna» ok; «Sagoma del fianco / dietro» ok.

## capo7 («Pantaloni lunghi da odalisca», p.28)
viewBox 1384,77×1080 copre tutto (l'originale tocca x=0 e x=2707: figure al margine ma non tagliate dall'SVG; la linea tenue al bordo inferiore dell'originale è un artefatto del raster, non va disegnata).
Geometria molto fedele; scarti sopra tolleranza:
1. Punta pince sinistra (x≈210–216, y≈105–118) e punta pince destra (x≈447–453, y≈104–116): SVG termina ~2,5–2,9 px troppo in alto/stretto (orig più larga e più lunga).
2. Angolo/tacca tronco destro in basso a x≈572–583, y≈239–258: scarto 2,3–2,6 px (spigolo spostato ~2,5 px a sinistra, tacca a 45° più larga nell'orig).
3. Spigolo tacca sinistra x≈26–32, y≈253–261: 2,6 px.
Linee interne: DF presente e coincidente. Mancanti: nessuna evidente (le piccolissime tacche puntiformi sulla destra della gamba a x≈860 display sono ≤1 px).
Scritte (orig | SVG | ok): «Mappa di trasformazione / del davanti e dietro uniti» ok; «Sagoma del davanti / e del dietro» ok; «Pantalone 1f» ok; DF (−90°) ok; «Sagoma della cintura» (−90°) ok; «Sagoma della cavigliera» ok. Nessuna sigla di lettera nella mappa (originale non ne ha).
