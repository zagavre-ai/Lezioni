# -*- coding: utf-8 -*-
# Dati della lezione (testi per lo schermo e per la voce Kore). Numeri in lettere nelle voci.
MATERIA = "Scienza e cultura dell’alimentazione"
TITOLO = "Micronutrienti"
SIGLE_NOTA = {}

# ---------- MAPPE (del docente; rami: (titolo, colore, [item(schermo, voce)])) ----------
# colori BES: pes=concetto centrale, cel=date e sequenze, pag=parole chiave, men=esempi, lil=conseguenze
MAPPE = {
 'M1': dict(titolo="Micronutrienti: definizione, categorie e stati patologici", say_titolo="Micronutrienti: definizione, categorie e stati patologici.",
  rami=[
   ("DEFINIZIONE", [("Principi nutritivi essenziali, necessari in piccole quantità, non forniscono energia, ma sono indispensabili per il metabolismo.","Principi nutritivi essenziali, necessari in piccole quantità: non forniscono energia, ma sono indispensabili per il metabolismo.")], 'pag'),
   ("CATEGORIE PRINCIPALI", [("Vitamine","Le vitamine."),("Sali minerali: macroelementi → fabbisogno >100 mg/giorno","Sali minerali: macroelementi, con un fabbisogno maggiore di cento milligrammi al giorno."),("Microelementi (oligoelementi) → fabbisogno <100 mg/giorno","Microelementi, o oligoelementi, con un fabbisogno minore di cento milligrammi al giorno.")], 'cel'),
   ("STATI PATOLOGICI (VITAMINE)", [("Avitaminosi → mancanza totale","Avitaminosi: mancanza totale."),("Ipovitaminosi → carenza parziale","Ipovitaminosi: carenza parziale."),("Ipervitaminosi → eccesso tossico (più comune nelle liposolubili)","Ipervitaminosi: eccesso tossico, più comune nelle vitamine liposolubili.")], 'lil'),
  ], sigle="mg = milligrammi"),
 'M2': dict(titolo="Vitamine: liposolubili e idrosolubili", say_titolo="Vitamine: liposolubili e idrosolubili.",
  rami=[
   ("LIPOSOLUBILI (ACCUMULO IN FEGATO E GRASSO)", [("A → visione (rodopsina), epitelio","Vitamina A: visione, con la rodopsina, ed epitelio."),("D → metabolismo Ca/P, sintesi con UV","Vitamina D: metabolismo di calcio e fosforo, sintetizzata con i raggi ultravioletti."),("E → antiossidante","Vitamina E: antiossidante."),("K → coagulazione","Vitamina K: coagulazione del sangue."),("F → acidi grassi essenziali (Omega-3, Omega-6)","Vitamina F: acidi grassi essenziali, omega tre e omega sei."),("Q (Ubichinone) → energia nei mitocondri","Vitamina Q, l'ubichinone: energia nei mitocondri.")], 'pag'),
   ("CATEGORIE PRINCIPALI", [("Vitamine","Le vitamine."),("Sali minerali: macroelementi → fabbisogno >100 mg/giorno; microelementi (oligoelementi) → fabbisogno <100 mg/giorno","Sali minerali: macroelementi, fabbisogno maggiore di cento milligrammi al giorno; microelementi, o oligoelementi, fabbisogno minore di cento milligrammi al giorno.")], 'cel'),
   ("IDROSOLUBILI (NON ACCUMULATE, ASSUNZIONE GIORNALIERA)", [("C → collagene, antiossidante; carenza = scorbuto","Vitamina C: collagene e antiossidante. La carenza provoca lo scorbuto."),("Complesso B:","Il complesso B."),("B1 (Tiamina) → carboidrati; carenza = beri-beri","B uno, la tiamina: carboidrati. La carenza provoca il beri-beri."),("B2 (Riboflavina) → FAD, FMN","B due, la riboflavina: coenzimi FAD e FMN."),("PP/B3 (Niacina) → NAD, NADP; carenza = pellagra","PP o B tre, la niacina: coenzimi NAD e NADP. La carenza provoca la pellagra."),("B5 (Acido pantotenico) → Coenzima A","B cinque, l'acido pantotenico: Coenzima A."),("B6 (Piridossina) → metabolismo AA","B sei, la piridossina: metabolismo degli amminoacidi."),("H/B8 (Biotina) → sintesi grassi","H o B otto, la biotina: sintesi dei grassi."),("Bc (Acido folico) → acidi nucleici; carenza = spina bifida","Bc, l'acido folico: acidi nucleici. La carenza provoca la spina bifida."),("B12 (Cobalamina) → contiene cobalto; carenza = anemia perniciosa","B dodici, la cobalamina: contiene cobalto. La carenza provoca l'anemia perniciosa.")], 'men'),
  ], sigle="Ca/P = calcio e fosforo · UV = raggi ultravioletti · AA = amminoacidi · FAD, FMN, NAD, NADP = coenzimi"),
 'M3': dict(titolo="Sali minerali: macroelementi e microelementi", say_titolo="Sali minerali: macroelementi e microelementi.",
  rami=[
   ("DESCRIZIONE", [("Costituiscono il 4% del peso corporeo, presenti nelle ossa e nei liquidi organici.","Costituiscono il quattro per cento del peso corporeo e sono presenti nelle ossa e nei liquidi organici.")], 'cel'),
   ("MACROELEMENTI", [("Calcio (Ca) → ossa, regolato da calcitonina/paratormone","Calcio: ossa, regolato da calcitonina e paratormone."),("Fosforo (P) → ossa, denti, ATP","Fosforo: ossa, denti e ATP, cioè adenosina trifosfato."),("Magnesio (Mg) → trasmissione neuromuscolare","Magnesio: trasmissione neuromuscolare."),("Potassio (K) → intracellulare, equilibrio idrico","Potassio: intracellulare, equilibrio idrico."),("Sodio (Na) → extracellulare, pressione osmotica","Sodio: extracellulare, pressione osmotica.")], 'pag'),
   ("MICROELEMENTI", [("Ferro (Fe) → emoglobina; assorbimento ↑ con vitamina C","Ferro: emoglobina. L'assorbimento aumenta con la vitamina C."),("Iodio (I) → ormoni tiroidei; carenza = gozzo","Iodio: ormoni tiroidei. La carenza provoca il gozzo."),("Fluoro (F) → smalto dentale, previene carie","Fluoro: smalto dentale, previene la carie."),("Zinco (Zn) → acidi nucleici, gusto/olfatto","Zinco: acidi nucleici, gusto e olfatto."),("Selenio (Se) → antiossidante (glutatione perossidasi)","Selenio: antiossidante, con il glutatione perossidasi.")], 'men'),
  ], sigle="ATP = adenosina trifosfato"),
 'M4': dict(titolo="Acqua: funzioni, bilancio idrico e distribuzione", say_titolo="Acqua: funzioni, bilancio idrico e distribuzione.",
  rami=[
   ("DESCRIZIONE", [("Costituisce 60–75% del peso corporeo, solvente e termoregolatore.","Costituisce dal sessanta al settantacinque per cento del peso corporeo, è solvente e termoregolatore.")], 'cel'),
   ("TIPI DI ACQUA", [("Acqua legata → unita chimicamente, incongelabile","Acqua legata: unita chimicamente, incongelabile."),("Acqua libera → disponibile per microrganismi, congelabile","Acqua libera: disponibile per i microrganismi, congelabile.")], 'pag'),
   ("DISTRIBUZIONE", [("2/3 intracellulare","Due terzi intracellulare."),("1/3 extracellulare → plasma, liquido interstiziale","Un terzo extracellulare: plasma e liquido interstiziale.")], 'men'),
   ("BILANCIO IDRICO", [("Entrate → acqua esogena + acqua endogena (metabolica)","Entrate: acqua esogena più acqua endogena, metabolica."),("Uscite → urine, sudore, respirazione, feci","Uscite: urine, sudore, respirazione, feci."),("Regolazione → ipotalamo (sete), ADH (antidiuretico)","Regolazione: ipotalamo, cioè la sete, e ADH, l'ormone antidiuretico.")], 'lil'),
  ], sigle="ADH = ormone antidiuretico"),
 'M5': dict(titolo="Biomolecole, fitocomposti e fattori antinutrizionali", say_titolo="Biomolecole, fitocomposti e fattori antinutrizionali.",
  rami=[
   ("BIOMOLECOLE E FITOCOMPOSTI", [("Molecole vegetali con funzioni antimicrobiche, antiossidanti, anticancerogene.","Molecole vegetali con funzioni antimicrobiche, antiossidanti e anticancerogene."),("Principi attivi antibiotici:","Principi attivi antibiotici."),("Allicina (aglio)","Allicina, nell'aglio."),("Carvacrolo (origano, timo)","Carvacrolo, nell'origano e nel timo."),("Capsidiolo (peperoncino)","Capsidiolo, nel peperoncino."),("Apiolo (prezzemolo)","Apiolo, nel prezzemolo."),("Tomatina (pomodoro)","Tomatina, nel pomodoro."),("Lisozima (albume, saliva)","Lisozima, nell'albume e nella saliva."),("Umulone (luppolo)","Umulone, nel luppolo."),("Antiossidanti / anticancerogeni:","Antiossidanti e anticancerogeni."),("Glucosinolati (broccoli, cavoli)","Glucosinolati, nei broccoli e nei cavoli."),("Carotenoidi (licopene)","Carotenoidi, come il licopene."),("Polifenoli, bioflavonoidi: quercetina, rutina, esperidina","Polifenoli e bioflavonoidi: quercetina, rutina, esperidina."),("Curcumina; EGCG (tè verde)","Curcumina, ed EGCG, nel tè verde.")], 'pag'),
   ("FATTORI VITAMINOSIMILI", [("Molecole che aiutano il metabolismo come coenzimi (non sono vitamine).","Molecole che aiutano il metabolismo come coenzimi: non sono vitamine.")], 'men'),
   ("FATTORI ANTINUTRIZIONALI", [("Acido ossalico → lega minerali (ossalati)","Acido ossalico: lega i minerali formando ossalati."),("Avidina → lega biotina (albume crudo)","Avidina: lega la biotina, nell'albume crudo."),("Amigdalina → mandorle amare (può liberare cianuro)","Amigdalina: nelle mandorle amare, può liberare cianuro."),("Fitati → legumi, ostacolano assorbimento minerali","Fitati: nei legumi, ostacolano l'assorbimento dei minerali."),("Solanina → patate verdi, tossica","Solanina: nelle patate verdi, è tossica.")], 'lil'),
  ], sigle="EGCG = gallato di epigallocatechina"),
}

# ---------- PILLOLE (righe: schermo = voce) ----------
PILLOLE = {
 'P1': ["I micronutrienti non forniscono energia.","Servono in piccole quantità, ma sono essenziali.","Si dividono in vitamine e sali minerali.","Avitaminosi: mancanza totale di una vitamina.","Ipovitaminosi: carenza parziale.","Ipervitaminosi: eccesso tossico."],
 'P2': ["Liposolubili: A, D, E, K, F, Q. Si accumulano nel fegato e nel tessuto adiposo.","Idrosolubili: vitamina C e complesso B. Non si accumulano.","La vitamina D regola calcio e fosforo. La carenza provoca il rachitismo.","La vitamina K serve alla coagulazione del sangue.","Scorbuto: manca la vitamina C. Pellagra: manca la vitamina PP.","La B dodici contiene cobalto e ha bisogno del fattore intrinseco di Castle."],
 'P3': ["I sali minerali sono circa il quattro per cento del peso del corpo.","Macroelementi: fabbisogno oltre cento milligrammi al giorno.","Microelementi: fabbisogno sotto cento milligrammi al giorno.","Calcio: il novantanove per cento è nello scheletro.","Ferro nell'emoglobina. Iodio negli ormoni tiroidei."],
 'P4': ["L'acqua non dà calorie: è il solvente che trasporta nutrienti e rifiuti.","Due terzi intracellulare, un terzo extracellulare.","Bilancio idrico: acqua che entra e acqua che esce in ventiquattro ore.","Il centro della sete è nell'ipotalamo. L'ormone ADH fa riassorbire acqua al rene.","Acqua legata: incongelabile. Acqua libera: congelabile, serve ai microrganismi."],
 'P5': ["Le biomolecole, o fitocomposti, hanno funzioni positive o negative.","Principi attivi antibiotici: allicina, carvacrolo, capsidiolo, apiolo, tomatina, lisozima, umulone.","Antiossidanti: glucosinolati, carotenoidi, polifenoli.","Troppi radicali liberi causano lo stress ossidativo.","Fattori vitaminosimili: coenzimi che aiutano il metabolismo.","Antinutrizionali: acido ossalico, avidina, amigdalina, fitati, solanina."],
}

# ---------- APPROFONDIMENTI (voce Kore; schermo: titolo + punti) ----------
APPROF = {
 'A1_APPROF': dict(arg=1, titolo="Carenza o eccesso?", img='IMG_COPERTINA',
  testo="Carenza o eccesso? Con i micronutrienti possono capitare tutte e due. Se manca del tutto una vitamina si parla di avitaminosi. Se ne manca solo una parte, di ipovitaminosi. Se ce n'è troppa, di ipervitaminosi: un eccesso tossico, tipico delle vitamine liposolubili, che si accumulano nel fegato e nel tessuto adiposo. Un esempio è la vitamina D: la sua carenza è molto frequente, e quando è totale si ricorre agli integratori. Un altro è la vitamina A, fondamentale per la visione: la carenza causa la cecità notturna, mentre l'eccesso è tossico. Ricorda: vitamine e sali minerali servono in piccola quantità, ma la giusta quantità va assunta ogni giorno.",
  punti=["Avitaminosi: mancanza totale","Ipovitaminosi: carenza parziale","Ipervitaminosi: eccesso tossico","Liposolubili: si accumulano nel fegato e nel tessuto adiposo"]),
 'A2_APPROF1': dict(arg=2, titolo='Le liposolubili: D, K ed E', img='IMG_SOLE',
  testo="Lo sapevi? La vitamina D comprende la D due, l'ergocalciferolo, e la D tre, il colecalciferolo. La D tre viene sintetizzata dalla nostra pelle grazie ai raggi ultravioletti, a partire dal sette-deidrocolesterolo. Regola il metabolismo del calcio e del fosforo. Per questo si chiama antirachitica: se manca, nei bambini si arriva al rachitismo e negli adulti all'osteomalacia. La vitamina K è antiemorragica: è essenziale per la coagulazione del sangue, cioè per la sintesi della protrombina. La vitamina E, il tocoferolo, è un potente antiossidante: protegge le membrane cellulari dai radicali liberi.",
  punti=['D3: sintetizzata nella pelle grazie ai raggi UV (ultravioletti)', 'D: carenza = rachitismo (bambini), osteomalacia (adulti)', 'K: antiemorragica, coagulazione del sangue', 'E: antiossidante, protegge le membrane cellulari']),
 'A2_APPROF2': dict(arg=2, titolo='Ogni carenza ha il suo nome', img='IMG_AGRUMI',
  testo="Ogni carenza ha il suo nome. Senza vitamina C, l'acido L-ascorbico, arriva lo scorbuto: eppure serve alla sintesi del collagene e al mantenimento dei vasi sanguigni. Senza la vitamina B uno, la tiamina, il beri-beri. La pellagra è la malattia delle tre D: dermatite, diarrea e demenza. Nasce dalla carenza di vitamina PP, o B tre, cioè la niacina, che costituisce i coenzimi NAD e NADP. E la vitamina B dodici? Contiene un atomo di cobalto. Per essere assorbita nell'intestino richiede il fattore intrinseco di Castle, secreto nello stomaco. Se manca, la conseguenza è l'anemia perniciosa.",
  punti=['C: scorbuto', 'B1 (tiamina): beri-beri', 'PP o B3 (niacina): pellagra, la malattia delle 3 D', 'B12: cobalto e fattore intrinseco di Castle; anemia perniciosa']),
 'A3_APPROF': dict(arg=3, titolo='Cinque minerali, cinque ruoli', img='IMG_OSSA',
  testo="Cinque minerali, cinque ruoli. Il calcio: il novantanove per cento si trova nello scheletro, sotto forma di fosfati e carbonato, ed è regolato da due ormoni, la calcitonina e il paratormone. Il ferro è un costituente dell'emoglobina, per il settanta per cento, e della mioglobina, per il quattro per cento. Il suo assorbimento è favorito dalla vitamina C, e la carenza causa l'anemia ipocromica. Lo iodio è un componente degli ormoni tiroidei, la tiroxina e la triiodotironina: se manca, arrivano il gozzo e il cretinismo. Il fluoro è importante per lo smalto dei denti e previene la carie. Lo zinco partecipa al senso del gusto e dell'olfatto.",
  punti=['Calcio: 99% nello scheletro; calcitonina e paratormone', 'Ferro: emoglobina (70%) e mioglobina (4%)', 'Iodio: tiroxina e triiodotironina', 'Fluoro: smalto dei denti, previene la carie', 'Zinco: gusto e olfatto']),
 'A4_APPROF1': dict(arg=4, titolo="Il bilancio idrico in numeri", img=None, tabella=True,
  testo="Il bilancio idrico mette a confronto l'acqua che entra e l'acqua che esce in ventiquattro ore. Guarda l'esempio. Entrano milleduecento millilitri con le bevande, novecento con gli alimenti e trecento di acqua endogena, o metabolica: in tutto duemilaquattrocento millilitri. Escono millequattrocento millilitri con le urine, cinquecento con il sudore, quattrocento con la respirazione e cento con le feci: ancora duemilaquattrocento. A mantenere l'equilibrio c'è il centro della sete, nell'ipotalamo del cervello, e l'ormone antidiuretico, l'ADH, che aumenta il riassorbimento di acqua a livello del rene. Per ogni chilocaloria assunta, gli adulti dovrebbero assumere un millilitro di acqua; i bambini e i lattanti, uno virgola cinque.",
  punti=[]),
 'A4_APPROF2': dict(arg=4, titolo="Dove sta l'acqua e come si distingue", img='IMG_ACQUA',
  testo="Quanta acqua c'è in noi? In un neonato circa il settantacinque per cento, in un adulto circa il sessanta per cento. Due terzi sono acqua intracellulare, contenuta nelle strutture delle cellule; un terzo è acqua extracellulare, quella dei fluidi circolanti: plasmatica e interstiziale. Ma non tutta l'acqua degli alimenti è uguale. L'acqua legata è incongelabile, perché è legata chimicamente alle molecole che costituiscono la struttura del tessuto. L'acqua libera è congelabile e può essere utilizzata come tale. Ed è proprio quella che serve alla crescita dei microrganismi: per questo è importante nella valutazione della sicurezza igienica degli alimenti.",
  punti=['Neonato: circa 75% · adulto: circa 60%', '2/3 intracellulare · 1/3 extracellulare', 'Acqua legata: incongelabile', 'Acqua libera: congelabile, serve ai microrganismi']),
 'A5_APPROF1': dict(arg=5, titolo='Le molecole che difendono', img='IMG_UOVA',
  testo="Il lisozima è un enzima costituito da centoventinove amminoacidi. Si trova nell'albume d'uovo e, in quantità elevate, nella saliva e nelle lacrime umane. Ha un'intensa attività battericida: lisa, cioè rompe, la parete di alcuni batteri. Legandosi alla superficie del batterio ne riduce la carica elettrica negativa, e così rende più facile la fagocitosi, prima che intervengano i fagociti del sistema immunitario. Nell'industria alimentare viene impiegato come conservante, per esempio nei formaggi e nel grana. Anche l'allicina difende: si sviluppa quando l'aglio viene pestato o rotto, e ha effetti antibiotici e antifungini.",
  punti=['Lisozima: enzima di 129 amminoacidi, albume, saliva, lacrime', 'Lisa (rompe) la parete batterica', 'Conservante: formaggi, grana', 'Allicina: aglio pestato o rotto, antibiotica e antifungina']),
 'A5_APPROF2': dict(arg=5, titolo="I radicali liberi", img='IMG_BROCCOLI',
  testo="Che cosa sono i radicali liberi? Sono atomi, molecole o complessi molecolari reattivi, caratterizzati da un elettrone spaiato. Questo permette loro di legarsi ad altri radicali liberi o di togliere un elettrone alle molecole vicine. Quando ne vengono prodotti troppi, si ha lo stress ossidativo: un effetto a catena che danneggia le cellule. I polifenoli e i bioflavonoidi agiscono come spazzini dei radicali liberi. I bioflavonoidi aumentano anche la resistenza dei capillari e ne regolarizzano la permeabilità. La quercetina, per esempio, combatte l'effetto dei radicali liberi generati da reazioni chimiche, stress giornaliero e luce solare.",
  punti=["Elettrone spaiato","Si legano ad altre molecole o tolgono loro un elettrone","Troppi radicali liberi = stress ossidativo","Polifenoli e bioflavonoidi: spazzini dei radicali liberi"]),
 'A5_APPROF3': dict(arg=5, titolo='Attenzione ai rischi naturali', img='IMG_PATATA',
  testo="Alcune molecole naturali nascondono dei rischi. I fattori antinutrizionali interferiscono in modo negativo con la nostra nutrizione: si legano ad alcuni nutrienti, ne limitano l'assorbimento e in certi casi sono tossici. L'avidina, nell'albume crudo, lega la biotina. L'amigdalina, nelle mandorle amare, può liberare acido cianidrico tossico. I fitati, nei legumi e nei cereali, ostacolano l'assorbimento di calcio, ferro, magnesio e zinco. La solanina è un alcaloide tossico presente nelle parti verdi delle patate. E l'acido ossalico lega i minerali formando ossalati, come nei calcoli renali. Anche l'apiolo, nel prezzemolo, ad alte dosi può avere effetti tossici: per questo il prezzemolo va limitato nel condimento aromatico.",
  punti=["Si legano ai nutrienti e ne limitano l'assorbimento", 'Avidina, amigdalina, fitati, solanina, acido ossalico', 'Apiolo (prezzemolo): a dosi elevate effetti tossici', 'Prezzemolo da limitare nel condimento aromatico']),
}

BENVENUTO = "Benvenuti alla lezione sui micronutrienti. Vedremo le vitamine, i sali minerali, l'acqua, le biomolecole e i fattori antinutrizionali. Prima ascoltiamo la professoressa; poi, per ogni argomento, un approfondimento, la mappa, il ripasso e un quiz."
ARGOMENTI_VOCE = "Ecco gli argomenti della lezione. Uno: i micronutrienti, definizione, categorie e stati patologici. Due: le vitamine. Tre: i sali minerali. Quattro: l'acqua. Cinque: biomolecole, fitocomposti e fattori antinutrizionali."
RITORNO = "Ora torniamo dalla professoressa."
GLOSSARIO = [
 ("Micronutrienti","Principi nutritivi essenziali, necessari in piccole quantità, che non forniscono energia."),
 ("Vitamine","Composti organici necessari per i processi metabolici."),
 ("Vitamine liposolubili","Solubili nei grassi: si accumulano nel fegato e nel tessuto adiposo."),
 ("Vitamine idrosolubili","Non vengono accumulate: vanno assunte regolarmente con la dieta."),
 ("Avitaminosi, ipovitaminosi, ipervitaminosi","Mancanza totale, carenza parziale ed eccesso tossico di una vitamina."),
 ("Macroelementi e microelementi","Sali minerali con fabbisogno sopra o sotto cento milligrammi al giorno."),
 ("Oligoelementi","Un altro nome dei microelementi."),
 ("Bilancio idrico","Relazione tra l'acqua che entra e quella che esce in ventiquattro ore."),
 ("Acqua legata e acqua libera","Incongelabile, legata alle molecole; congelabile, usata dai microrganismi."),
 ("Biomolecole o fitocomposti","Molecole vegetali con funzione positiva o negativa."),
 ("Radicali liberi","Molecole reattive con un elettrone spaiato: troppi causano stress ossidativo."),
 ("Fattori antinutrizionali","Biomolecole che limitano l'assorbimento dei nutrienti o sono tossiche."),
]
GLOSS_VOCE = "Glossario. " + " ".join(f"{t}: {d}" for t, d in GLOSSARIO).replace("Avitaminosi, ipovitaminosi, ipervitaminosi:","Avitaminosi, ipovitaminosi e ipervitaminosi:")
RIPASSO = [
 ("1","I micronutrienti","I micronutrienti sono principi nutritivi essenziali, necessari in piccole quantità. Non forniscono energia, ma sono indispensabili per il metabolismo."),
 ("2","Le vitamine","Le vitamine sono liposolubili, e si accumulano, oppure idrosolubili, e vanno assunte ogni giorno. Ogni carenza ha la sua malattia, come lo scorbuto, la pellagra e il rachitismo."),
 ("3","I sali minerali","I macroelementi hanno un fabbisogno sopra i cento milligrammi al giorno, i microelementi sotto. Calcio, ferro e iodio hanno ruoli precisi."),
 ("4","L'acqua","L'acqua è solvente e termoregolatrice. Il bilancio idrico confronta entrate e uscite, e il centro della sete è nell'ipotalamo."),
 ("5","Biomolecole e fattori antinutrizionali","I fitocomposti proteggono, con azione antibiotica e antiossidante. I fattori antinutrizionali, invece, limitano l'assorbimento dei nutrienti."),
]
RIPASSO_VOCE = "Ripasso finale. " + " ".join(f"{('Primo','Secondo','Terzo','Quarto','Quinto')[int(n)-1]} argomento, {t.lower()}. {d}" for n,t,d in RIPASSO)
MAPPA_FIN = dict(titolo="Micronutrienti", rami=["Micronutrienti: definizione, categorie e stati patologici","Vitamine: liposolubili e idrosolubili","Sali minerali: macroelementi e microelementi","Acqua: funzioni, bilancio idrico e distribuzione","Biomolecole, fitocomposti e fattori antinutrizionali"])
MAPPA_FIN_VOCE = "La mappa di tutta la lezione. Al centro, i micronutrienti. Da qui partono cinque rami: la definizione, le categorie e gli stati patologici; le vitamine liposolubili e idrosolubili; i sali minerali, macroelementi e microelementi; l'acqua, con le sue funzioni, il bilancio idrico e la distribuzione; infine le biomolecole, i fitocomposti e i fattori antinutrizionali."
VERIFICA_VOCE = "Verifica finale. Rispondi alle sei domande: per superarla serve almeno l'ottanta per cento di risposte esatte."
COMPITI = [
 "In che modo si suddividono le vitamine in base alla loro solubilità (distinguendo tra vitamine liposolubili e idrosolubili), e quali patologie principali derivano dalla carenza delle vitamine A, D, C e PP (niacina)?",
 "Quali sono le differenze principali tra macroelementi e microelementi (oligoelementi) tra i sali minerali, e quali ruoli biologici svolgono elementi chiave come il calcio, il ferro e lo iodio nell'organismo umano?",
 "Come si distribuisce l'acqua all'interno dell'organismo umano (tra acqua intracellulare ed extracellulare), in cosa consiste il \"bilancio idrico\" giornaliero, e qual è la differenza tra acqua legata e acqua libera negli alimenti?",
 "Quali sono le principali biomolecole o fitocomposti ad azione antibiotica presenti nei vegetali (come l'allicina, il carvacrolo e il lisozima), e quali meccanismi di difesa e conservazione attuano?",
 "Cosa sono i polifenoli e i bioflavonoidi (come la quercetina e la rutina), in che modo contrastano i radicali liberi e lo stress ossidativo, e quali effetti negativi provocano invece i fattori antinutrizionali come i fitati e l'acido ossalico?",
]
COMPITI_CHIUSURA = "Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."

# ---------- QUIZ (5 domande per argomento; la master li approva) ----------
QUIZ = {
 1: [
  ("Che cosa fanno i micronutrienti?", ["Forniscono molta energia","Non forniscono energia ma svolgono funzioni indispensabili per il metabolismo","Servono solo in grandi quantità"], 1, "Sono principi nutritivi essenziali, necessari in piccole quantità."),
  ("Come si chiama la mancanza totale di una vitamina?", ["Avitaminosi","Ipovitaminosi","Ipervitaminosi"], 0, "Avitaminosi: mancanza totale. Ipovitaminosi: carenza parziale."),
  ("Che cos’è l’ipervitaminosi?", ["Una carenza parziale","Un eccesso tossico","Una mancanza totale"], 1, "È tipica delle vitamine liposolubili, che si accumulano."),
  ("Come si dividono i sali minerali?", ["In liposolubili e idrosolubili","In macroelementi e microelementi","In fitocomposti e fattori antinutrizionali"], 1, "I microelementi si chiamano anche oligoelementi."),
  ("Qual è il fabbisogno dei macroelementi?", ["Più di 100 mg (milligrammi) al giorno","Meno di 100 mg al giorno","Nessun fabbisogno"], 0, "I microelementi, invece, sono sotto i 100 mg al giorno."),
 ],
 2: [
  ("Dove si accumulano le vitamine liposolubili?", ["Nel fegato e nel tessuto adiposo","Nei reni","Nelle ossa"], 0, "Sono solubili nei grassi e possono essere accumulate."),
  ("Quale malattia causa la carenza di vitamina C?", ["Rachitismo","Scorbuto","Pellagra"], 1, "La vitamina C serve alla sintesi del collagene."),
  ("Quale vitamina è essenziale per la coagulazione del sangue?", ["Vitamina K","Vitamina E","Vitamina D"], 0, "La vitamina K è antiemorragica."),
  ("Quale vitamina contiene un atomo di cobalto?", ["Vitamina C","Vitamina B12","Vitamina PP"], 1, "La carenza di B12 causa l’anemia perniciosa."),
  ("Che cosa provoca nei bambini la carenza di vitamina D?", ["Rachitismo","Beri-beri","Scorbuto"], 0, "Negli adulti provoca l’osteomalacia."),
 ],
 3: [
  ("Quanto pesano i sali minerali, circa, sul peso del corpo?", ["Il 4%","Il 40%","Il 14%"], 0, "Si trovano nelle ossa, nelle sostanze organiche e nei liquidi organici."),
  ("Dove si trova il 99% del calcio?", ["Nel sangue","Nello scheletro","Nei muscoli"], 1, "Sotto forma di fosfati e carbonato."),
  ("La carenza di quale elemento causa gozzo e cretinismo?", ["Iodio","Fluoro","Ferro"], 0, "Lo iodio fa parte degli ormoni tiroidei."),
  ("Quale minerale previene la carie?", ["Potassio","Fluoro","Magnesio"], 1, "Il fluoro è importante per lo smalto dei denti."),
  ("Quali ormoni regolano il calcio?", ["Calcitonina e paratormone","Tiroxina e triiodotironina","Insulina e glucagone"], 0, "Sono la calcitonina e il paratormone."),
 ],
 4: [
  ("Quanta acqua c’è, circa, in un adulto?", ["Il 30%","Il 60%","Il 90%"], 1, "In un neonato circa il 75%."),
  ("Come si distribuisce l’acqua nel corpo?", ["2/3 intracellulare e 1/3 extracellulare","1/3 intracellulare e 2/3 extracellulare","Metà e metà"], 0, "L’acqua extracellulare è quella plasmatica e interstiziale."),
  ("Dove si trova il centro della sete?", ["Nei reni","Nell’ipotalamo","Nello stomaco"], 1, "L’ormone antidiuretico (ADH) fa riassorbire acqua nel rene."),
  ("Quale acqua è incongelabile?", ["L’acqua legata","L’acqua libera","L’acqua endogena"], 0, "È legata chimicamente alle molecole del tessuto."),
  ("Quale acqua serve alla crescita dei microrganismi?", ["L’acqua legata","L’acqua libera","Nessuna delle due"], 1, "Per questo conta nella sicurezza igienica degli alimenti."),
 ],
 5: [
  ("Quale composto si sviluppa quando l’aglio viene pestato?", ["Solanina","Allicina","Avidina"], 1, "L’allicina ha effetti antibiotici e antifungini."),
  ("Che cosa fa il lisozima?", ["Lega la biotina","Rompe la parete di alcuni batteri","Libera acido cianidrico"], 1, "Si trova nell’albume d’uovo, nella saliva e nelle lacrime."),
  ("Che cosa hanno i radicali liberi?", ["Un elettrone spaiato","Un atomo di cobalto","Una parete batterica"], 0, "Se sono troppi causano stress ossidativo."),
  ("Dove si trova la solanina?", ["Nelle mandorle amare","Nelle parti verdi delle patate","Nell’albume crudo"], 1, "È un alcaloide tossico."),
  ("Che cosa sono i fattori vitaminosimili?", ["Coenzimi che aiutano il metabolismo","Molecole che limitano l’assorbimento dei nutrienti","Vitamine liposolubili"], 0, "Non hanno il ruolo delle vitamine, ma una funzione simile."),
 ],
}
