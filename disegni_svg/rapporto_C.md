# Rapporto C — image14, image15, image17, image18

Metodo: le coordinate sono misurate sull'originale ingrandito a 4x. Assi, frecce, punti, righe e bordi di tabella sono scritti a mano a partire da misure. Le linee del disegno sono ricavate con rilevamento di creste e fasci. Il ricalco automatico non è la soluzione finale, ma il fascio di linee parallele e le zone aliasate le ho ricostruiti con script.
Misura: scheletro dell'originale (soglia 215) contro scheletro dell'SVG reso a 4x, testo escluso. Gli scarti sono in px originali.
Tutti gli SVG hanno viewBox e dimensioni dell'originale, fondo bianco, nessun `<image>`, XML valido.

## Limiti dichiarati (valgono per tutte le figure)
- Fasci di 4-6 linee a distanza di circa 1,5-2 px (il contorno «Sviluppo» a più passate): nel raster le linee sono fuse e a tratti aliasate (effetto «corda»). Il numero e la posizione esatta delle singole linee non si recuperano. Ho ricostruito linee parallele dentro la banda d'inchiostro.
  - Rispetto allo scheletro della banda l'errore è piccolo.
  - Rispetto alle singole linee originali non è dimostrabile.
- Il testo del corpo e le etichette dell'originale sono in un carattere con grazie. Come richiesto uso Figtree: parole, posizione e dimensione apparente coincidono, la forma dei glifi no.
- Il controllo vero lo fa l'altro agente. I miei numeri sono un'autoverifica.

## image14.svg (633×464)
Scritte (10): «0 mm», «7 mm», «start» (orizzontale), «start» (ruotato −90°), «Punto 29», e le 5 righe del paragrafo:
- «Lo start verticale è posto al centro delle due»
- «riprese, mentre lo start orizzontale sulla linea»
- «del torace. Nello sviluppo digitale questi»
- «elementi non sono evidenziati, ma qui sono»
- «riportati a scopo puramente didattico.»

Scarti:
- Rette a mano (assi rossi, freccia, righe arancioni): 0,3 px circa; spessore 1,05 px rosso e 1,8 px arancione, misurati. Non ho un confronto numerico separato per le sole rette.
- Linee grigie e curve del cartamodello: p95 0,5 px, p99 1,25 px, **max 3,25 px** (originale→SVG). **L'obiettivo di 2 px non è raggiunto in 6-7 punti.**
  - Dove: fascio fuso a destra (x 215-222, y 155-185 e 258-295) e spalla destra (x 182-197, y 52-66).
  - Lunghezza totale dei punti oltre 1,2 px: circa 105 px.
- SVG→originale: max 2,25 px.

Difetti residui:
- Le tacche a ventaglio al centro (x 148-175, y 307-318) sono semplificate.
- Il tratto del fascio sulla spalla destra ha qualche interruzione.
- Le linee del dardo vicino all'asse rosso hanno piccoli vuoti.

## image15.svg (634×465)
Scritte (11): «7 mm», «0 mm», «start», «start» (ruotato), «Punto 29», e le 6 righe del paragrafo:
- «Lo start orizzontale è posto al centro delle»
- «due riprese, mentre lo start verticale sulla»
- «linea del torace. Nello sviluppo digitale»
- «questi elementi non sono evidenziati,»
- «ma qui sono riportati a scopo puramente»
- «didattico.»

Scarti:
- Rette a mano: circa 0,3 px.
- Curve e linee grigie: p95 0,5 px, p99 1,0 px, **max 2,57 px** (originale→SVG).
- SVG→originale: max 2,25 px.
- **Curve oltre 2 px: 2 punti.** Si trovano a x 427-443, y 88-98 e y 208-212. Poco meno di 20 px di linea in tutto.

Difetti residui:
- Le linee del dardo che attraversano l'asse rosso a y 183 hanno vuoti vicino all'asse.
- Il fascio sul bordo destro del collo è in parte irregolare.

## image17.svg (624×712)
Scritte (38):
- Intestazioni: «Parte», «Aliquote», «Sviluppo» (bianco, Figtree Bold, sul `<rect>` arancione #EF7D25).
- Colonna sinistra: «Davanti», «Taschino*», «Mascherina», «taschino».
- Quote (31): 3, 2, 3, 2,5, 4, 1, 4, 7, 3, 7, 5, 5; 1,5 ×4, 2, 2; 3, 1,5, 4, 1,5, 7, 1,5, 1,5, 2, 2, 3, 7, 5, 5.
- Posizione e corpo sono stati affinati per correlazione con l'inchiostro originale.
- Alcune quote hanno correlazione bassa (0,28-0,56): sono quelle a contatto con frecce o righe.

Linee di tabella a mano: verticali x 118,5 e 391,7, orizzontali y 346,2 e 466,0, filetto d'intestazione y 18,5. Scarto circa 0,3 px.

Cartamodelli «Aliquote»: linee, punti (circle) e punte di freccia (poligoni) misurati.
- p95 0,25 px, p99 0,75 px.
- **max 10,7 px** (originale→SVG).
- Quasi tutti i punti oltre 2 px stanno nella colonna «Sviluppo» (vedi sotto). Nelle «Aliquote» non ho trovato punti oltre 2 px, ma non ho una misura separata per colonna.

Colonna «Sviluppo»:
- **Non raggiunge 2 px.** Circa 36 px di scheletro originale oltre 1,2 px e circa 42 px dell'SVG oltre 1,2 px.
- Il max di 10,7 px si trova nell'incrocio collo/spalla del Davanti, x 506-521, y 62-80.
- Una polilinea sbagliata e un tratto «nero» del collo sono presenti.

Difetti residui:
- **Davanti, sviluppo:**
  - la curva del collo (x 455-522) è spezzata in tratti;
  - il montante sinistro ha zone nere (tratto spesso) e frammenti;
  - la banda «corda» della spalla è ricostruita come 5 linee parallele, non come l'originale;
  - le due tacche in basso a sinistra sono poligoni di residuo, non linee pulite.
- **Taschino:** i bordi spessi sono resi come linee spesse. Il puntino di polvere dentro il quadrato dell'originale (circa x 267, y 402 a 4x) non è riprodotto.
- **Mascherina:** il bordo destro ha 2 segmenti irregolari (x 584, y 550-567 e x 586-588, y 625-642).

## image18.svg (663×631)
Scritte (35):
- Intestazioni: «Parte», «Aliquote», «Sviluppo».
- Colonna sinistra: «Colletto», «Manica», «Polsino», «Sparato».
- Quote (28): 1, 1, 6, 6, 3; 2,5, 1, 1, 3, 3, 6, 6; 1, 5, 3, 3, 2, 5, 5; 1, 5, 5, 1, 5, 2, 5; 6, 6.

Linee di tabella a mano: verticali x 118,3 e 391,6, orizzontali y 119,3, 443,6 e 538,5, filetto y 22,5. Scarto circa 0,3 px.

Scarti:
- Cartamodelli «Aliquote»: bene.
- **max 8,6 px** (originale→SVG) e max 5,5 px (SVG→originale).
- Punti oltre 1,2 px: circa 64 px (originale) e 23 px (SVG).
- **Curva della manica nello «Sviluppo» oltre 2 px.**

Difetti residui:
- **Manica, sviluppo:**
  - la calotta (curva alta) ha interruzioni e puntini neri nei punti delle tacche;
  - i lati obliqui sono 5 linee parallele ricostruite, non quelle originali;
  - le tacche in basso sono linee spesse approssimate.
- **Manica, aliquote:** le due «V» e i gruppi di frecce sotto il bordo inferiore (y 380-420) sono ricostruiti con poligoni di residuo. Possono avere piccole differenze di forma nelle punte.
- **Polsino, sparato, colletto:** buoni. Il colletto ha qualche vuoto sul bordo in alto a destra.

## Conclusione onesta
- Obiettivo rette ≤ 1,5 px: raggiunto per assi, righe di tabella e rette a mano. Non misurato separatamente per le rette lunghe dei cartamodelli.
- Obiettivo curve ≤ 2 px: **non raggiunto in ogni punto.** I massimi sono 3,25 (14), 2,57 (15), 10,7 (17) e 8,6 (18) px. Le zone fuori tolleranza sono i fasci/bande «Sviluppo» aliasati: collo e spalla del Davanti (17), calotta e tacche della Manica (18), e piccoli punti di 14 e 15.
- Il controllo a 4x di un altro agente deve decidere quali zone ridisegnare ancora a mano. Gli script sono in `/home/user/work/vec` (`fig14.py`, `fig15.py`, `fig17.py`, `fig18.py`, `gen.py`, `tab.py`).

## Correzioni dopo CONTROLLO.md (misure in px a 4x, stesso metodo del controllore: tratto grigio<205, scheletro, testo escluso)
| Figura | max o→r prima → dopo | max r→o prima → dopo | spessore orig/render prima → dopo | Note |
|---|---|---|---|---|
| image14 | 18,0 → 15,0 | 16,3 → 17,0 | 6,0/4,0 → 6,0/6,0 | spessore corretto; curve ancora fuori limite |
| image15 | 32,5 → 10,3 | 16,5 → 15,6 | 6,0/4,0 → 6,0/6,0 | retta del «Punto 29» in (290,121) ripristinata (il riquadro di esclusione del testo la tagliava) |
| image17 | 44,6 → 26,6 | 26,5 → 26,5 | 6,0/4,0 → 6,0/6,0 | banda spalla (512,72) ricostruita; curva del collo rifatta a mano (polilinea misurata, spessore 2,4); nodo del segno sull'incavo manica escluso |
| image18 | 14,8 → 19,3 | 24,3 → 24,3 | 6,0/4,0 → 6,0/6,0 | calotta ora continua (prima interrotta); lati manica a bande; linea centrale a mano |

**Nessuna figura rientra in 1,5 px (rette) / 2 px (curve).**
Restano fuori limite, con p99 tra 5 e 8 px a 4x:
- i fasci di linee parallele del «Sviluppo» (aliasing nel raster);
- le linee in più o spostate nei fasci, per esempio a (316,660) e (486,498) in image17 e a (256,467) e (511,463) in image18, non risolte.
Le correzioni di spessore e i fix puntuali sono fatti; i fasci restano il limite reale e richiedono un ridisegno manuale linea per linea.

## Giro 3 (tolleranza in px SORGENTE 1×; misure 4x diviso 4)
Fatto:
- **Inchiostro e colore:** l'inchiostro del render era +60-110% dell'originale. Ora è tarato per figura (rapporto render/originale 0,95-0,99, testo e intestazione esclusi). Le linee sono grigio scuro #3A3A3A (14/15: grigio medio) con spessore scalato, non più nere e spesse.
- **Frecce di image17 e image18:** ricostruite come asta (line) + punta piena (polygon) dalle misure sull'inchiostro a 1×. Sono 24 in 17 e 19 in 18. Restano frecce in 14/15 già a mano.
- **Residui:** i poligoni di residuo ora sono completi (soglia 222). Tutte le scritte restano `<text>` Figtree.

| Figura | max o→r (px sorgente) | max r→o | p99 o→r / r→o | Esito |
|---|---|---|---|---|
| image14 | 4,5 | 4,1 | 1,4 / 2,1 | oltre 2 px su fasci e collo |
| image15 | 2,6 | 3,8 | 1,3 / 1,8 | quasi in tolleranza |
| image17 | 6,3 | 6,7 | 1,5 / 2,8 | fuori nei fasci spalla/incavo |
| image18 | 4,1 | 6,1 | 1,8 / 1,8 | fuori nei fasci manica |

Non raggiunto, residui:
- **Fasci di linee parallele:** il numero e la posizione delle singole linee non si recuperano dal raster. Sono stati ricostruiti dentro la banda: image17 (571,121), manica di image18 intorno a (200,396), (503,464) e (318,188), con scarti fino a 6 px sorgente.
- **Frecce attaccate alle «V»:** quelle del bordo inferiore della manica in image18 restano spezzate.
- **Segni di tacca:** alcuni nello Sviluppo, in image17/18, sono stati persi.
- **Altre figure:** non toccate.

## Giro 4 (image17, image18) — controllo a vista a ~700 px di larghezza
Fatto:
- **Frecce:** asta + punta piena triangolare (polygon) in tutte le frecce rilevate (31 in image17, 21 in image18). Le frecce attaccate a quote o a punti, che il rilevamento non riconosceva, sono posizionate a mano dalla finestra di inchiostro misurata: 9 nella mascherina di image17, '→6' in alto e '↑1' del Colletto in image18. L'asta di '→6' c'è.
- **Puntini e grassetti spuri:** rimossi i poligoni di residuo dentro le quote e le scritte, e i micro-poligoni sotto i 4 px². Spariscono l'«1» in grassetto di «1,5» e i puntini sopra «Colletto».
- **Tratti spessi:** gli spessori sopra 1,8 px sono ridotti al 70%. Riguarda telaio e lato sinistro del taschino, telaio della mascherina, angolo della cella e centro dell'orlo.
- **Inchiostro:** rapporto render/originale 0,97-0,98.

Misure in px sorgente (max a 4x diviso 4):
| Figura | max o→r | max r→o |
|---|---|---|
| image17 | 6,3 | 6,7 |
| image18 | 4,1 | 6,4 |

Residui:
- **Scarti 5-6 px sorgente:** non ridotti in image17 a (571,121) e (518,68) e in image18 a (200,397), (503,463), (318,188), (221,467). Sono fasci/bande fusi nel raster. Nel rendering a vista la banda spalla di image17 e il fascio della manica di image18 hanno ancora linee irregolari.
- **Frecce piccole:** alcune frecce piccole (le «V» e le frecce adiacenti al bordo inferiore manica) restano con punta ridotta.
- **Tacche:** alcune tacche in basso nello Sviluppo sono semplificate.
