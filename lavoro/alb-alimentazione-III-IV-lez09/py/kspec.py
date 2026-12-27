# -*- coding: utf-8 -*-
# Specifiche delle scene con voce Kore. items = (indice frase, titolo, dettaglio)
INS={
'INS_A1_RESIDUO':dict(img='IMG_ACQUE',badge='APPROFONDIMENTO',title='Come si misura quanto è ricca un’acqua?',sub=None,close=7,items=[
 (1,'Residuo fisso','Sali minerali rimasti dopo l’evaporazione a 180°C'),
 (2,'Meno di 50 mg/l (milligrammi per litro)','Minimamente mineralizzata'),
 (3,'Da 50 a 500 mg/l','Oligominerale, cioè leggermente mineralizzata'),
 (4,'Da 500 a 1500 mg/l','Acqua minerale'),
 (5,'Oltre 1500 mg/l','Ricca di sali minerali')]),
'AP_A1':dict(img='IMG_ACQUE',badge='LO SAPEVI?',title='Acqua minerale e acqua potabile',sub=1,items=[
 (2,'Acqua minerale naturale','Origine da una falda o da un giacimento sotterraneo; commercializzazione autorizzata dal Ministero della Salute'),
 (3,'Nessun trattamento','Vietati potabilizzazione e trattamenti chimici; unica eccezione: anidride carbonica per renderla frizzante'),
 (4,'Acqua potabile','Anche da fiumi o laghi; spesso filtrazione o trattamenti chimici per essere sicura')]),
'INS_A2_CAFFE':dict(img='IMG_CAFFE',badge='APPROFONDIMENTO',title='Dalla drupa alla tazzina',sub=None,close=5,items=[
 (1,'1 · La drupa','A maturazione rosso vivo, simile a una ciliegia: contiene due semi verdi'),
 (2,'2 · La raccolta','Picking: a mano, frutto per frutto. Stripping: raccolta meccanica più rapida'),
 (3,'3 · L’estrazione dei semi','Metodo a secco: al sole per diversi giorni. Metodo in umido: fermentazione in vasche d’acqua e lavaggi (caffè lavato o in pergamino)'),
 (4,'4 · La torrefazione','Da 200°C a 220°C in cilindri rotanti: si forma il caffeone, responsabile del tipico aroma')]),
'INS_A2_TE':dict(img='IMG_TE',badge='APPROFONDIMENTO',title='Tè verde e tè nero: due strade diverse',sub=None,close=5,items=[
 (1,'Tè verde','Avvizzimento, accartocciamento, essiccazione rapida (umidità finale dal 3% al 4%): si inattivano gli enzimi ossidativi'),
 (2,'Tè nero','Fermentazione enzimatica in ambienti controllati e ventilati: i polifenoli si ossidano e le foglie diventano brune'),
 (3,'Essiccazione','Ferma i processi degradativi'),
 (4,'Tè oolong','Semifermentato: a metà strada tra verde e nero')]),
'AP_A2':dict(img='IMG_CACAO',badge='APPROFONDIMENTO',title='Dalla cabossa alla cioccolata',sub=None,items=[
 (1,'La pianta','Theobroma cacao: frutti detti cabosse; originaria dell’America centrale, nota alle civiltà Maya e Azteca'),
 (2,'Fermentazione','Da 2 a 10 giorni: elimina il sapore amaro e tannico originario'),
 (3,'Essiccazione e torrefazione','Torrefazione tra 120°C e 140°C'),
 (4,'Macinazione e pressatura','Massa o liquore di cacao; la pressatura separa burro di cacao e polvere di cacao'),
 (5,'Bevanda nervina','Contiene teobromina, un alcaloide con effetto stimolante')]),
'INS_A3_VINIFICAZIONE':dict(img='IMG_UVA',badge='APPROFONDIMENTO',title='Dall’uva al vino',sub=None,close=8,items=[
 (1,'Vendemmia','Raccolta dei grappoli, manuale o meccanica'),
 (2,'Pigiatura e sgrondatura','Separazione del liquido (mosto) dalle parti solide'),
 (3,'Solfitazione','Anidride solforosa: antisettica e antiossidante'),
 (4,'Fermentazione alcolica','Zuccheri → alcol etilico + anidride carbonica, grazie ai lieviti'),
 (5,'Vinificazione in rosso','Il mosto fermenta a contatto con le bucce: colore e tannini'),
 (6,'Vinificazione in bianco','Bucce rimosse subito dopo la pigiatura'),
 (7,'Vinificazione in rosato','Macerazione brevissima delle bucce')]),
'AP_A3':dict(img='IMG_UVA',badge='APPROFONDIMENTO',title='Dentro il grappolo',sub=None,items=[
 (1,'Il grappolo','Infiorescenza della vite: raspo (struttura ramificata) e acini'),
 (2,'L’acino','Buccia: sostanze coloranti e lieviti naturali (pruina). Polpa: zuccheri e acidi. Vinaccioli: semi ricchi di tannini e grassi'),
 (3,'Indice di maturazione (IM)','Rapporto tra la percentuale di zuccheri e quella di acidi')]),
'INS_A4_SPUMANTE':dict(img='IMG_SPUMANTE',badge='APPROFONDIMENTO',title='Spumante: due metodi',sub=None,close=4,items=[
 (1,'Metodo classico (champenois)','Origine: regione della Champagne, Francia. Vino bianco di base + sciroppo zuccherino + lieviti selezionati; bottiglie in orizzontale: presa di spuma da 2 a 6 mesi, fino a 2 anni'),
 (2,'Metodo Charmat (Martinotti)','Federico Martinotti, 1895; perfezionato da Eugène Charmat. Rifermentazione in autoclavi a tenuta stagna: circa 15 giorni'),
 (3,'Ideale per','Aromi primari e freschezza di Prosecco, Moscato, Malvasia')]),
'INS_A4_CALORIE':dict(img=None,badge='APPROFONDIMENTO',title='Quante calorie hanno due bicchieri di vino?',sub=None,close=7,items=[
 (1,'2 bicchieri × 125 ml (millilitri) = 250 ml','Vino bianco, gradazione 12%'),
 (2,'In 100 ml: 12 ml di alcol',''),
 (3,'12 ml × 0,79 g/ml = 9,48 g','Alcol in 100 ml (0,79 è la densità, in grammi per millilitro)'),
 (4,'Per 250 ml: 23,7 g di alcol',''),
 (5,'23,7 g × 7 kcal/g = 165,9 kcal','kcal, cioè chilocalorie; 7 chilocalorie per grammo di alcol'),
 (6,'23,7 g ÷ 12 g ≈ 1,975 U.A.','U.A., cioè unità alcolica = 12 grammi di etanolo')]),
'AP_A4':dict(img='IMG_CANTINA',badge='APPROFONDIMENTO',title='Difetti o malattie?',sub=1,items=[
 (2,'Difetti','Non profondi: sostanze estranee o processi chimico-fisici. Esempio: le casse (intorbidamenti)'),
 (3,'Malattie','Alterazioni profonde, spesso irreversibili: batteri e lieviti'),
 (4,'Aerobiche','Con ossigeno: fioretta, spunto e acescenza'),
 (5,'Anaerobiche','Senza ossigeno: girato, amaro, filante, agrodolce'),
 (6,'Prevenzione','Anidride solforosa usata bene e igiene rigorosa in cantina')]),
'INS_A5_BIRRA':dict(img='IMG_BIRRA',badge='APPROFONDIMENTO',title='Dall’orzo alla birra',sub=None,close=6,items=[
 (1,'1 · Maltaggio','Orzo macerato in acqua e fatto germinare (circa 5 - 10 giorni): si sviluppano enzimi come la maltasi'),
 (2,'2 · Essiccazione e torrefazione','Il malto verde viene essiccato e torrefatto'),
 (3,'3 · Ammostamento','Malto macinato + acqua potabile: l’amido diventa maltosio fermentescibile e destrine'),
 (4,'4 · Luppolamento e bollitura','Infiorescenze femminili del luppolo (Humulus lupulus); bollitura di circa 2 ore'),
 (5,'5 · Fermentazione','Bassa: Lager · Alta: Ale · Spontanea: Lambic')]),
'AP_A5':dict(img='IMG_BIRRA',badge='APPROFONDIMENTO',title='Che cos’è il grado Plato?',sub=1,items=[
 (2,'Classificazione italiana','In base al grado Plato e alla gradazione alcolica'),
 (3,'Birra analcolica','Grado Plato tra 3 e 8; alcol inferiore a 1,2%'),
 (4,'Birra light','Grado Plato tra 5 e 10,5'),
 (5,'Birra · speciale · doppio malto','Grado Plato maggiore di 10,5 · di 12,5 · di 14,5'),
 (6,'Alcol','Maggiore di 3,5% in queste tre')]),
'INS_A6_DISTILLAZIONE':dict(img='IMG_DISTILLATI',badge='APPROFONDIMENTO',title='Testa, cuore e coda',sub=None,close=7,items=[
 (1,'Distillazione','Separa i componenti di una miscela grazie ai diversi punti di ebollizione'),
 (3,'Testa','Sostanze volatili sgradevoli o tossiche, come l’alcol metilico'),
 (4,'Cuore','Parte nobile: alcol etilico e aromi gradevoli'),
 (5,'Coda','Componenti più pesanti e meno aromatici'),
 (6,'Maturazione','Il cuore può maturare in botti di legno')]),
'AP_A6':dict(img='IMG_LIQUORI',badge='APPROFONDIMENTO',title='Come nasce un liquore?',sub=None,items=[
 (1,'La base','Alcol etilico, acqua e zucchero + oli essenziali di erbe, radici, fiori o frutti'),
 (2,'Tre tecniche','Macerazione: a freddo, per diversi giorni. Infusione: acqua calda o alcol, per un breve periodo. Distillazione: in alambicco'),
 (3,'Liquori diffusi','Anisetta, Maraschino, Sambuca, Limoncello'),
 (4,'Gli amari','Liquori con erbe amare: forti, medi, leggeri')]),
}
# colori BES
PESCA=('#FFE0CF','#E8803B'); CEL=('#D6EEFB','#3A9AD9'); PAGL=('#FFF3C4','#D9A400'); MENTA=('#D8F3E2','#2FA36B'); LILLA=('#E9DBF7','#8A4FC7')
MAPS={
'M1':dict(q_sent=0,root='BIBITE, SUCCHI E ACQUE MINERALI',br=[
  dict(cat='BIBITE',cls=PAGL,box=[(1,'Bevande analcoliche con acqua + zuccheri + aromi',CEL),(2,'Tipologie: • a base di frutta (≥12% succo) • non a succo (chinotto) • di fantasia (cola) • gassose • dietetiche • sport drink',MENTA)]),
  dict(cat='SUCCHI DI FRUTTA',cls=PAGL,box=[(3,'Ottenuti meccanicamente da frutta sana',CEL),(4,'Tipi: • 100% succo • concentrato • da concentrato • in polvere • nettare (succo + acqua + zucchero)',MENTA)]),
  dict(cat='ACQUE MINERALI NATURALI',cls=PAGL,box=[(5,'Origine da falde sotterranee, proprietà salutari, vietati trattamenti di potabilizzazione (eccetto CO₂, anidride carbonica)',CEL),(6,'Per residuo fisso (a 180°C): • minimamente mineralizzate → <50 mg/l (milligrammi per litro) • oligominerali → 50–500 mg/l • minerali → 500–1500 mg/l • ricche di sali → >1500 mg/l',MENTA),(7,'Per sali prevalenti: • bicarbonate → digestione • solfate → lassative • calciche → crescita • sodiche → sconsigliate agli ipertesi',MENTA)])]),
'M2':dict(q_sent=0,root='BEVANDE NERVINE: CAFFÈ, TÈ, CACAO',br=[
  dict(cat='BEVANDE NERVINE',cls=PAGL,box=[(1,'Contengono alcaloidi stimolanti → agiscono sul sistema nervoso',LILLA)]),
  dict(cat='CAFFÈ',cls=PAGL,box=[(2,'Pianta: Coffea arabica e robusta • Produzione: picking/stripping → estrazione (secco/umido) → torrefazione (aroma “caffeone”) • Tipi: grani, macinato, solubile, decaffeinato (<0,10% caffeina)',CEL)]),
  dict(cat='TÈ',cls=PAGL,box=[(3,'Infusione foglie Camellia sinensis • Tipi per lavorazione: • verde (non ossidato) • nero (ossidazione completa) • oolong (semifermentato) • scented • deteinato',MENTA),(4,'Componenti: teina (caffeina), teofillina, polifenoli (EGCG, cioè epigallocatechina gallato)',LILLA)]),
  dict(cat='CACAO / CIOCCOLATO DA BERE',cls=PAGL,box=[(5,'Da frutti Theobroma cacao • Lavorazione: fermentazione → torrefazione → macinazione → pressatura • Contiene teobromina (stimolante) • Alto valore energetico',CEL)])]),
'M4':dict(q_sent=0,root='VINO',br=[
  dict(cat='ORIGINE',cls=PAGL,box=[(1,'Fermentazione alcolica dell’uva o del mosto.',CEL)]),
  dict(cat='STRUTTURA DELL’UVA',cls=PAGL,box=[(2,'Raspo • Acini → buccia, polpa, vinaccioli',MENTA)]),
  dict(cat='PROCESSO DI VINIFICAZIONE',cls=PAGL,box=[(3,'Vendemmia • Pigiatura • Sgrondatura • Solfitazione',CEL),(4,'Fermentazione: alcolica → zuccheri → alcol + CO₂ (anidride carbonica); malo-lattica → acido malico → lattico (morbidezza)',CEL),(5,'Tecniche: • rosso (con bucce) • bianco (senza bucce) • rosato • macerazione carbonica (Novello)',MENTA),(6,'Stabilizzazione: filtrazione, chiarificazione, refrigerazione, pastorizzazione',CEL)]),
  dict(cat='ALTERAZIONI',cls=PAGL,box=[(7,'Difetti → casse, odore di tappo • Malattie → fioretta (aerobica), girato/amaro (anaerobica)',LILLA)]),
  dict(cat='VALORE ENERGETICO',cls=PAGL,box=[(8,'7 kcal/g (chilocalorie per grammo) → “calorie vuote”',LILLA)]),
  dict(cat='CLASSIFICAZIONE E QUALITÀ',cls=PAGL,box=[(9,'Piramide: DOP, Denominazione di Origine Protetta (DOCG, Denominazione di Origine Controllata e Garantita; DOC, Denominazione di Origine Controllata) → IGP, Indicazione Geografica Protetta (IGT, Indicazione Geografica Tipica) → varietali → generici',MENTA),(10,'Vini speciali: spumanti (Classico/Charmat), liquorosi (Marsala, Porto), aromatizzati (Vermut), passiti',MENTA)])]),
'M3':dict(q_sent=0,root='BIRRA',br=[
  dict(cat='ORIGINE',cls=PAGL,box=[(1,'Fermentazione di mosti di malto d’orzo + acqua + luppolo + lievito.',CEL)]),
  dict(cat='PRODUZIONE',cls=PAGL,box=[(2,'Maltaggio → germinazione orzo + essiccazione • Ammostamento → amido → maltosio (saccarificazione) • Luppolamento e bollitura → sterilizzazione + aroma amaro',CEL),(3,'Fermentazione: • bassa → Lager • alta → Ale • spontanea → Lambic',MENTA)]),
  dict(cat='CLASSIFICAZIONE ITALIANA',cls=PAGL,box=[(4,'In base a Grado Plato (densità zuccherina) e alcol: • analcolica • light • birra • speciale • doppio malto',MENTA)])]),
'M5':dict(q_sent=0,root='SUPERALCOLICI',br=[
  dict(cat='DISTILLATI (ACQUAVITI)',cls=PAGL,box=[(1,'Ottenuti per distillazione (continua o discontinua) di liquidi fermentati.',CEL),(2,'Esempi: • Brandy, Grappa (vino/vinacce) • Whisky, Gin, Vodka (cereali) • Rum, Tequila (altre materie)',MENTA)]),
  dict(cat='LIQUORI',cls=PAGL,box=[(3,'Miscela di alcol + acqua + zucchero + aromi.',CEL),(4,'Estrazione aromi: • macerazione (freddo) • infusione (caldo/alcol) • distillazione',CEL)]),
  dict(cat='RETTIFICAZIONE',cls=PAGL,box=[(5,'Separazione: • testa → tossica • cuore → nobile • coda → pesante',CEL)]),
  dict(cat='AMARI',cls=PAGL,box=[(6,'Liquori con erbe amare: • forti • medi • leggeri',LILLA)])]),
}
GLOSS=[(1,'Residuo fisso','la quantità di sali minerali disciolti, misurata dopo evaporazione a 180°C'),
 (2,'Torrefazione','riscaldamento in cilindri rotanti; per il caffè, da 200°C a 220°C'),
 (3,'Avvizzimento','le foglie del tè perdono parte della loro umidità'),
 (4,'Mosto','il liquido separato dalle parti solide dopo la pigiatura: acqua, zuccheri, acidi organici, sali minerali e tannini'),
 (5,'Fermentazione alcolica','i lieviti trasformano gli zuccheri in alcol etilico e anidride carbonica'),
 (6,'Indice di maturazione (IM)','rapporto tra la percentuale di zuccheri e quella di acidi'),
 (7,'Unità alcolica (U.A.)','corrisponde a 12 grammi di etanolo'),
 (8,'Alcolemia','la quantità di alcol presente nel sangue, espressa in grammi per litro'),
 (9,'Grado Plato','misura la densità di zuccheri nel mosto prima della fermentazione'),
 (10,'Rettificazione','la separazione del distillato in tre frazioni: testa, cuore e coda')]
RIPASSO=[(1,'Acque, bibite e succhi','Acqua minerale naturale di origine sotterranea, classificata per residuo fisso e per sali prevalenti; bibite analcoliche; succhi in cinque gruppi'),
 (2,'Caffè, tè e cacao','Bevande nervine con alcaloidi stimolanti: torrefazione per il caffè, ossidazione per il tè, fermentazione per il cacao'),
 (3,'Dall’uva al vino','Vendemmia, pigiatura, sgrondatura, solfitazione e fermentazione alcolica; vinificazione in rosso, in bianco e in rosato'),
 (4,'Il vino: qualità e salute','Difetti e malattie, classificazione DOP e IGP, spumanti, calorie vuote e unità alcolica: consumo sempre moderato'),
 (5,'La birra','Maltaggio, ammostamento, luppolamento, fermentazione bassa, alta o spontanea; classificazione in base al grado Plato'),
 (6,'I superalcolici','Distillati e liquori; la distillazione separa testa, cuore e coda e si conserva il cuore')]
SPIEGONE=[(1,'Le acque','Acqua minerale naturale di origine sotterranea, non trattata; residuo fisso da meno di 50 a più di 1500 mg/l (milligrammi per litro); sali prevalenti'),
 (2,'Bibite e succhi','Bibite analcoliche, ricche di zuccheri semplici; succhi: succo, concentrato, da concentrato, in polvere, nettare'),
 (3,'Le bevande nervine','Caffè: drupa, raccolta, estrazione a secco o in umido, torrefazione. Tè verde (non ossidato) e tè nero (ossidazione completa). Cacao: fermentazione, torrefazione, macinazione, pressatura'),
 (4,'Dall’uva al vino','Grappolo con raspo e acini; vendemmia, pigiatura, sgrondatura, solfitazione, fermentazione alcolica; vinificazione in rosso, in bianco e in rosato'),
 (5,'Adesso','Qualità, alterazioni e salute del vino; poi la birra e i superalcolici')]
