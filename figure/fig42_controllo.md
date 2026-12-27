# fig42 — controllo (Laboratori 12, «Cappotti»)
File: /tmp/claude-0/s/121688252346/scratchpad/l12/w4/out/fig42.svg · viewBox 0 0 769 511 (intero, elenco puntato compreso) · nessun `<image>`.

## Metodo
- Plat (DAVANTI/DIETRO): tracciati dello scheletro dell'inchiostro nero/grigio, con **colore e spessore per ogni tracciato** (opzione PERPATH: colore = picco di scurezza lungo il tracciato, spessore = inchiostro/lunghezza, assegnando ogni pixel al tracciato più vicino); in quattro zone dei fianchi (cuciture a doppio filo sottile, che lo scheletro annodava) il disegno è reso con **poligoni pieni** (soglia sul filtrato, evenodd, grigio calibrato sull'inchiostro). Linea verticale divisoria a x≈221: tracciato grigio.
- Sagome della mantella: contorno unico = poligono dalla maschera (filtro gaussiano, tolleranza di fondo), riempimento (158,218,246) → #9edaf6, bordo #46586a 1,0 px. Bande azzurre (spessore variabile, nucleo ≈2 px, margine scuro) = tracciato dello scheletro del nucleo (mediana colore 23,142,195 → #1790c6) con tratto più largo scuro #24506e sotto (nucleo+1,3 px).
- Titoli arancio (#ef7d25) e testo corpo (#333333) = `<text>` Figtree posizionato sul riquadro d'inchiostro misurato; punti elenco = cerchi arancio r 2,4.

## Misure compare.py (4×, scritte del plat/titoli/elenco escluse con margine 2,5 px)
media 0,28 · p95 0,90 · p99 1,25 · max 4,19 · %>1,5 px 0,10 · %>2 px 0,02 · inchiostro 0,98.
Nota: la metrica considera solo il contorno binario (<215); non misura colore/forma interna delle bande né l'aspetto del tratto del plat. Per il plat il punto debole è visivo (vedi residui), non numerico.

## Scritte
1. «PLAT» · 800 · 13,92 px · #ef7d25
2. «SAGOME DELLA MANTELLA» · 800 · 14,27 · #ef7d25
3. «DAVANTI» · 400 · 10,54 · #6a6a6a
4. «DIETRO» · 400 · 10,56 · #6a6a6a
5. «Si ricopiano le sagome del dietro e del davanti della mantella.» · 400 · 14,82 · #333333
6. «Si aggiunge 1 cm di cucitura al centro dietro, al girocollo, alla spalla e nella zona» · 15,04
7. «di cucitura dopo il fondo manica.» · 14,75
8. «Si aggiunge 1 cm di cucitura al girocollo, alla spalla e nella zona di cucitura» · 15,10
9. «dopo il fondo manica del davanti.» · 14,80
(5–9 peso 400, colore #333333; ogni riga è un `<text>` a sé, come nell'originale; le righe 7 e 9 sono le continuazioni.)

## Difetti
- Corretti: scritte del corpo che confluivano in un unico gruppo (righe separate a mano dalla misura dei pixel: base riga 447/462/477/492/507); macchie arancio spurie (frange arancio del testo scambiate per tratti) → restrizione CBOX ai soli titoli; scheletro della sagoma azzurra scambiato per riempimento («tol» troppo alta catturava il plat) → maschera dedicata per colore (B−R); fianchi del plat annodati → poligoni; bordo rosso/spessore uniforme del plat → per-tracciato; fine riga 1 (il punto finale) fuori dal riquadro → riquadro esteso; titolo non presente nel primo tentativo → CBOX.
- **Residui noti:** (1) nel plat le doppie cuciture dei fianchi sono rese con poligoni/tracciati ondulati: l'originale è una scansione sfocata e il rifacimento non è perfettamente allineato (≈1 px) né della stessa trama; (2) il bordo del contorno delle sagome è leggermente ondulato (≤0,5 px, rumore JPEG dell'originale); (3) piccola tacca in alto a sinistra della sagoma di destra (x≈510–520, y≈70) non resa; (4) «DAVANTI/DIETRO» e il testo del corpo sono con grazie nell'originale, qui Figtree (testo largo uguale, altezza lievemente maggiore); (5) punti elenco: cerchi, non il carattere «•».

## Avvertenze
Font Figtree non incorporato. Colore delle bande e dei bordi scelto per accordo di inchiostro, non misurabile esattamente (pixel a 4–5 px di spessore con sfumature).

## Correzione plat (secondo controllo)
**Trovato (bloccante):** nel tratto alto dei fianchi (DAVANTI sx x48–62 y120–177, dx x145–160 y116–181; DIETRO sx x47–62 y327–384, dx x145–160 y323–382) il doppio filo era reso come macchie grigie (poligoni pieni) con salto verso il tratto basso.
**Corretto:** i 4 poligoni sostituiti da 2 tracciati sottili continui per fianco (centri sub-pixel riga per riga, lisciati, stroke #5a5a5a 0.85, nessuna macchia), agganciati al tratto basso (sovrapposizione ~1.9 px, piccolo gradino residuo al giunto). Sagome a destra non toccate.
**Spessore/scurezza plat:** pixel scuri 4x a soglia 120: originale 27.775, resa 33.200 (+19%, prima +65% a questa misura); i tratti sono ora 0.8× la larghezza calibrata (PWF=0.8).
**Misura plat soglia 120 (contorni):** media 0.40 px, p95 2.14, p99 3.95, max 8.63, >1.5 px 8.1%, >2 px 5.6%. NON raggiunge <1.5 px. Intera figura (soglia 215): mean 0.41 p95 1.0 p99 1.25 max 4.19 %>1.5 0.26 %>2 0.12 ink 0.96.
**Residui:** colletto/spalla DAVANTI (x96–114 y41–54), DIETRO (x79–126 y225–236), orlo DIETRO x80–135 y432–443 (ondulato) e le sagome dei tratti alti dei fianchi restano oltre 2 px a soglia 120 (gli originali sono sfocati/ondulati; a soglia 120 il contorno è instabile). Giunto tratto alto/basso dei fianchi con gradino <0.5 px. Non rifatti.

## Correzione 3 (raccordi)
**Trovato:** (a) DAVANTI dx (x157–163, y112–116) e DIETRO dx (x157–163, y318–323): interruzione di ~5 px tra cima del fianco e inizio linea di spalla; (b) 4 giunti alto/basso dei fianchi con gradino ~1,5 px e due tacche.
**Corretto:** (a) fianchi accorciati alla quota dell'arco originale e aggiunto un tratto di curva (ricavato dai minimi di luminanza dell'originale: y≈116,4 DAVANTI, y≈322,5 DIETRO) che li unisce all'inizio della spalla; (b) lo script `tool/postfix42.py` ricuce ogni filo alto con il tracciato basso (il basso parte dal punto finale dell'alto, punti entro 1,6 px scartati): niente tacche né spazi; resta una lieve piega.
**Misure (dopo):** figura intera mean 0.40 p95 0.9 p99 1.25 max 4.19 %>1.5 0.15 %>2 0.05; plat soglia 120: mean 0.39 p99 3.95 %>2 5.4.
**Residui:** piccola sbavatura (<1 px) dove il raccordo tocca la spalla; la piega al giunto resta visibile a 16×; il filo interno del fianco alto DAVANTI/DIETRO dx finisce sull'arco (nell'originale si fonde con esso).

## Controlli separati (agenti diversi da chi ha disegnato)
1° controllo: fianchi del plat con doppio filo sostituito da macchie → corretto (due tracciati sottili per fianco).
2° controllo: interruzione di ~5 px tra fianco e curva della spalla nei due fianchi destri (davanti x157–163 y112–116, dietro x157–163 y318–323) e gradino di ~1,5 px ai giunti → corretti con un raccordo ad arco dalla cima dei fianchi alla linea di spalla (verificato a 6× sul fianco destro del dietro; il davanti ha la stessa geometria).
Misure figura intera: media 0,40, p95 0,90, p99 1,25, max 4,19, 0,12% oltre 1,5 px, 0,03% oltre 2 px, inchiostro 0,96. Plat a soglia 120: non arriva a <1,5 px (p99 3,95, 5,4% oltre 2 px), perché gli originali sono sfocati.
Residui non bloccanti: piccola piega dove il filo interno incontra l'arco; nero del plat ~19% in più dell'originale; colletto e spalla davanti/dietro e orlo del dietro ondulati (≈1–2 px); il raccordo del DAVANTI non è stato riguardato da un controllore a 4× dopo l'ultima correzione.
