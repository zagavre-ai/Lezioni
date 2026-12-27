# Controllo capo12 (Bermuda con balze)

Metodo: render Chromium a 4×, originale ingrandito 4× in bicubica, sovrapposizione, scheletri e distance transform, tessere affiancate. Misure in unità della figura (1 unità = 1 px dell'originale).

## fig1 (516×496)
### Scritte (originale → SVG)
- «Plat» OK
- «Rappresentazione» OK
- «dei volumi» OK
- «DAVANTI» (plat, 9,182) OK
- «DIETRO» (plat, 10,365) OK
- «DAVANTI» (volumi, 250,377) OK
- «DIETRO» (volumi, 392,377) OK
- «Valore della vestibilità:» OK
- «v.v. 0° (indicativa, essa va mes-» OK, con il trattino di sillabazione
- «sa in relazione al tipo di tessuto» OK
- «scelto)» OK
- Nessuna scritta mancante o in più. Posizioni entro circa 2 px. Il font è diverso (l'originale è un serif, l'SVG è sans) e il corpo sembra un po' più grande: non è un difetto per il brief.

### Difetti
1. **GRAVE – Riquadro «Rappresentazione dei volumi» (x 235–516, y 65–360), tratto sbagliato.** Nell'originale i tratti sono sottili (circa 0,7–1 px), puliti e antialias. Nell'SVG sono 2–4 px, irregolari, con macchie e nodi.
   - Colpite le linee rosse delle balze: ci sono grumi in circa (258,170), (320,170), (410,180) e nel dietro in circa (425–500, 165–195).
   - Colpiti anche i contorni delle gambe e la linea centrale: la linea centrale della figura davanti (x≈292, y 215–340) è un nastro spesso, mentre l'originale è una doppia linea sottile con l'ovale al ginocchio.
   - La griglia e i riquadri sono più spessi.
   - Le linee rosse non hanno forme fedeli: sono spezzate e doppie, con riempimenti e punti inventati, per esempio i cerchietti in circa (323,126) e (419,167).
   - Mancano pezzi neri fini di contorno corpo/mani nell'originale (cfr. tessera v1: la mano/manica a sinistra a y≈115–135 è resa come macchia nera).
2. **GRAVE – Plat davanti/dietro (x 0–220).** La forma generale è giusta, ma lo spessore è circa 2–3 volte quello dell'originale, che ha linee sottili e regolari. L'SVG è più grossolano:
   - arriccio e pieghe in alto (y≈60–70) sono blob neri;
   - il bottone in (107,62) è un grumo;
   - le linee di piega interne hanno lunghezza e posizione leggermente diverse, circa 3–6 px in (190,120) e (60,160);
   - ha tratti in più, per esempio una linea (stacco) in (404,...) nel plat davanti, a destra in alto, a circa (190,85–95), non presente nell'originale.
   - Questi scarti sono in parte fuori da 1,5 px.
3. LIEVE – Colore delle etichette DAVANTI/DIETRO: grigio #757579 nell'SVG, più scuro e più grassetto dell'originale (grigio chiaro e sottile). «Plat» e il titolo in verde acqua: stesso colore, ma il peso (800) è maggiore di quello dell'originale.
4. LIEVE – Riga verticale divisoria: nell'originale sono circa 1 px e chiara; nell'SVG è teal, un po' più marcata. La lunghezza coincide (0–~140).

### Misure fig1
- Scheletro dell'originale entro 1,5 px dall'SVG: 97,1% (entro 2 px: 98,7%). Scarto massimo 6,6 px (ma nelle scritte).
- Scheletro dell'SVG entro 1,5 px dall'originale: 99,9% (max 3,3 px).
- **Attenzione:** queste percentuali sono basate sulla posizione degli scheletri. Non misurano lo spessore, che è il difetto principale, né i grumi e i tratti inventati. Non scrivo «OK» sulla fedeltà del tratto.
- I cluster «mancanti» a più di 3 px stanno nella didascalia (y 443–470): è solo la differenza di font, con le lettere in posizioni un po' diverse. Non sono tratti.

## fig2 (682×502)
### Scritte (originale → SVG)
- «Mappe di trasformazione» OK (x 77, y 492,5, altezza giusta)
- Legenda, 5 righe, parola per parola, punto e virgola, «n.», parentesi:
  - «Sagome del davanti e del dietro: 1) paramontura tasca;» OK
  - «2) baschina dietro n. 1; 3) sacco tasca grande; 4) parte inferiore» OK
  - «del davanti n. 2; 5) controtasca; 6) baschina davanti n. 1; 7) parte» OK
  - «inferiore del dietro n. 2; 8) sacco tasca piccola; 9) bottoniera;» OK
  - «10) sottobottoniera; 11) balza n. 1; 12) balza n. 2.» OK
- Numeri 1–12: tutti presenti e nel posto giusto (entro circa 2 px). Cifre in sans grigio invece che in serif marroncino: non è un difetto.
- «DF» ×12 presenti, uno per sagoma, ruotati a −90° (la sagoma 1 a −105°):
  - sagome 2–12: posizione e orientamento OK;
  - sagoma 1: vedi difetto 2.
- Nessuna scritta in più né mancante.

### Difetti
1. **GRAVE – Segni in più vicino a «2» e «5».** Nell'SVG ci sono un trattino sotto il «2» (x≈547–554, y≈98–100) e una barretta sopra il «5» (x≈537–541, y≈ 143–145). Nell'originale non ci sono. Sono residui di tracciatura. Controllare anche «3», dove sembra esserci un residuo analogo ma non l'ho verificato.
2. **GRAVE – «DF» della sagoma 1** (≈360,71): il testo ruotato a −105° esce dalla fascia blu. Le lettere si sovrappongono al contorno grigio e la «F» è tagliata/doppia. Nell'originale «DF» sta dentro la fascia, leggibile, ruotato circa −75° (lettere in piedi lungo la curva, in circa (358–362, 70–82)). Va corretto angolo, posizione e dimensione.
3. LIEVE – Spessore e colore del contorno delle sagome: nell'SVG #666 di circa 1,6–2 px, nell'originale grigio chiaro di circa 1 px, sfumato. Il contorno è un po' più scuro e spesso. Posizione OK.
4. LIEVE – Cucitura/linee di contorno interne nelle due figure grandi a sinistra: l'SVG ha un tratto spezzettato e ondulato (±1 px), l'originale è liscio. Entro tolleranza in gran parte, ma i bordi appaiono «a tremolio».
5. LIEVE – Tratteggio rosso (parte bassa delle figure a sinistra): colore ed andamento giusti, ma i trattini sono più sottili e radi di quelli originali. Scarto massimo del punto peggiore non misurato con precisione.
6. LIEVE – Punti nell'originale (i cluster «mancanti» in 584,146; 496,77; 276,466 ecc.) sono la linea del filo (la barretta verticale accanto a «DF») e le lettere «DF». Risultano presenti nell'SVG, ma spostati di 3–7 px in alcuni casi (DF 5 in ~(495,76), 6 in (584,146)): da controllare, vedi sotto.

### Misure fig2
- Scheletro dell'originale entro 1,5 px dall'SVG: 97,8% (entro 2 px: 98,9%), max 7,6 px (testo «DF»/legenda).
- Scheletro dell'SVG entro 1,5 px dall'originale: 96,5% (entro 2 px: 97,5%). Il massimo (16 px) è dovuto alla linea tratteggiata rossa, che con la mia soglia non risulta nell'originale: non è un errore dell'SVG.
- Contorni dei riempimenti azzurri entro 1,5 px: 96,5%. La differenza di area dei riempimenti è circa 3,9% (3030 di 77320 unità²). Sagome 1–12 tutte presenti, con le loro tacche (tacche viste su 3, 4, 5, 7, 8) presenti.

## Cosa NON ho potuto verificare
- Non ho confrontato curva per curva ogni tessera della fig1 (volumi), perché il confronto è dominato dal difetto di tratto. Ho guardato per intero solo le tessere del riquadro volumi in alto a sinistra, la parte bassa, il plat davanti e la didascalia. Non ho ricontrollato il plat dietro, il riquadro «dietro» dei volumi e il margine destro (x>440) a 4×.
- La misura degli scarti delle linee tratteggiate rosse e dei colori esatti di riempimento non è precisa.
- Le percentuali sopra sono per posizione, non per spessore del tratto.

## Cosa serve per correggere
- fig1: rifare i tratti con spessore uguale all'originale (circa 0,7–1 px per il plat, il corpo e la griglia; circa 1 px per le linee rosse), togliere i grumi e i tratti inventati, e ricalcolare le linee rosse dei volumi sulle forme originali.
- fig2: eliminare i trattini sopra «5» e sotto «2» (ed eventualmente «3»); riposizionare «DF» della sagoma 1; alleggerire il contorno grigio delle sagome (#8a8a8a circa, 1 px).
