# contenuti: tutto dal materiale della prof (PDF, mappe, parole in lezione)
TITLE='Il costume egiziano'
MAT='Ideazione, progettazione e industrializzazione dei prodotti di moda'
TOPICS=["La civiltà egizia: società, tessuti e colori","L'abbigliamento maschile","L'abbigliamento femminile","Calzature, gioielli e cura del corpo","Il costume reale e i ruoli sociali","L'evoluzione delle vesti","Copricapi, parrucche, insegne e moda di oggi"]
# pillole: righe a schermo (parallele alle frasi della voce R dopo «Ripassiamo.»)
PIL={
1:["L'Egitto è il dono del Nilo: Antico, Medio e Nuovo Regno.","La società è una piramide: dal faraone fino agli schiavi.","Colori: nero rinascita, bianco purezza, blu infinito, verde abbondanza, rosso forza.","Il tessuto principale è il lino; la lana è impura."],
2:["Dalla cintura al perizoma, fino allo skentis, il gonnellino di lino.","I lavoratori portano un perizoma.","Nobili, sacerdoti e funzionari: skentis, anche plissettato, con grembiule-pendaglio.","Nel Nuovo Regno arriva la kalasiris maschile, tunica di lino finissimo.","Visir, sacerdoti e soldati hanno vesti diverse."],
3:["La donna ha ruoli pubblici ed è la padrona della casa.","Antico Regno: kalasiris fasciante, fino alle caviglie, con una o due bretelle, in lino bianco e trasparente.","Nuovo Regno: doppia veste, con maniche a pipistrello."],
4:["Sandali infradito, i tab-tebs; quelli dei sacerdoti sono bianchi.","Hosokh, il collare pettorale, con il contrappeso menat.","Corone con l'ureo e l'avvoltoio di Nekhbet.","Cura del corpo: rasatura, parrucche e barba finta del faraone; natron, suabu, khol e udjat."],
5:["Schienale del trono di Tutankhamon: legno placcato d'oro e d'argento.","Il sovrano: skentis pieghettato, cintura cerimoniale, hosokh, corona atef.","Ankhesenamon: kalasiris ampia, maniche a pipistrello, corona con piume di avvoltoio.","L'abito dice il ruolo sociale."],
6:["Predinastico: tunica asimmetrica con la coda.","Skentis semicircolare; nel Medio Regno skentis a campana, inamidato.","Diciottesima dinastia: la massima raffinatezza.","Papiro di Hunefer: tunica leggera con maniche a pipistrello."],
7:["Klaft sulle spalle; a righe gialle e blu è il nemes.","Sei tipi di parrucche femminili.","Amuleti: proteggono vivi e defunti.","Corone: hedjet, deshret, pschent, kheperesh.","Oggi: schizzi, cartella colori, disegni in piano."]}
# voce R: frasi dopo «Ripassiamo.» = lo stesso numero di righe PIL (verificato a mano)
# approfondimenti: immagini e didascalie (chiave = frase nella voce da cui la didascalia si accende)
APP={
1:{'imgs':['IMG_LINO'],'caps':[("Il lino: pianta alta circa un metro, fiori azzurri","pianta"),("Macerazione, filatura con il fuso, telai orizzontali","macerare"),("Lino reale: la variante più pregiata e sottile","reale"),("La lana è impura: mai negli abiti sacri","lana")]},
2:{'imgs':['IMG_SKENTIS'],'caps':[("Dalla cintura al perizoma","cintura"),("Lo skentis (shendit): gonnellino di lino","skentis"),("Il modello elaborato: lino plissettato e grembiule-pendaglio","elaborato"),("Coda cerimoniale sul retro","coda")]},
3:{'imgs':['IMG_KALASIRIS'],'caps':[("La donna: ruoli pubblici e padrona della casa","pubblici"),("Antico Regno: kalasiris fasciante","fasciante"),("Lino bianco, fine e trasparente","bianco"),("Nuovo Regno: la doppia veste","doppia")]},
4:{'imgs':['IMG_TRUCCO','IMG_HOSOKH'],'caps':[("Bagno profumato, natron e suabu","natron"),("Khol: occhio di Horus, contro le infezioni","khol"),("Udjat: salute e chiaroveggenza","udjat"),("Hosokh con il contrappeso menat","hosokh"),("Coni di grasso profumato ai banchetti","coni")]},
5:{'imgs':['/tmp/claude-0/s/185325064225/scratchpad/w/img2/s15_1.png'],'caps':[("Trono di Tutankhamon: 1553 a.C. (avanti Cristo)","millecinquecento"),("Legno placcato d'oro e d'argento, paste vitree","placcato"),("Il sovrano: skentis, cintura, hosokh, corona atef","skentis"),("Ankhesenamon: kalasiris ampia, maniche a pipistrello","kalasiris")]},
6:{'imgs':['IMG_EVOLUZIONE'],'caps':[("Predinastico, intorno al 3150 a.C. (avanti Cristo)","predinastico"),("Skentis semicircolare, fittamente pieghettato","semicircolare"),("Medio Regno: skentis a campana, inamidato","campana"),("Diciottesima dinastia: tomba di Kherouef","diciottesima")]},
7:{'imgs':['IMG_CORONE','IMG_MODA'],'caps':[("Corona bianca: hedjet, Alto Egitto","bianca"),("Corona rossa: deshret, Basso Egitto","rossa"),("Corona doppia: pschent","doppia"),("Corona azzurra: kheperesh, corona di guerra","azzurra"),("Oggi: schizzi, cartella colori, maglia jersey","jersey")]},
}
# mappe della prof (stesse parole, stessa struttura). tipo: c=centrale(pesca) k=parole chiave(paglierino) d=date/sequenze(celeste) e=esempi(menta) l=conseguenze(lilla)
# nodo: (id, tipo, testo|[righe], genitore, cx, top, larghezza, parola-chiave-nella-voce, connettore)
MAPS={
1:{'q':"Com'era organizzata la civiltà egizia, e quali materiali e colori usava?",'nodes':[
 ('root','c','Civiltà egizia: società, materiali e colori',None,960,330,700,'Come','v'),
 ('col','k','Significato dei colori','root',960,230,520,'Significato','v'),
 ('coll','l',['Nero → rigenerazione','Bianco → sacralità','Blu/Azzurro → infinito','Verde → rinascita','Rosso → forza'],'col',1595,215,520,'nero','h'),
 ('ctx','k','Contesto storico','root',330,540,500,'Contesto','v'),
 ('ctxl','d',['Civiltà sviluppata lungo il Nilo','Antico Regno','Medio Regno','Nuovo Regno','Fine con la conquista romana (30 a.C., cioè avanti Cristo)'],'ctx',330,640,600,'sviluppata','v'),
 ('soc','k','Struttura sociale','root',960,540,500,'Struttura','v'),
 ('socl','e',['Faraone','Sacerdoti','Funzionari','Scribi','Militari','Artigiani','Contadini','Schiavi'],'soc',960,640,420,'faraone','v'),
 ('mat','k','Materiali e tecniche','root',1590,540,500,'Materiali','v'),
 ('matl','e',['Fibra principale: lino','Lana poco usata nei templi','Filatura con fusi','Tessitura su telai orizzontali e verticali'],'mat',1590,640,600,'fibra','v')]},
2:{'q':"Come si vestiva l'uomo egiziano?",'nodes':[
 ('root','c','Abbigliamento maschile',None,960,230,760,'Come','v'),
 ('a','k','Capi base','root',330,450,460,'Capi','v'),
 ('al','e',['Perizoma (cagne)','Skentis (o shendit)','Gonnellino di lino fermato dalla cintura'],'a',330,560,580,'perizoma','v'),
 ('b','k','Evoluzione','root',960,450,460,'Evoluzione','v'),
 ('bl','d',['Tunica asimmetrica predinastica','Skentis rigido a campana (Medio Regno)','Kalasiris lunga e leggera (Nuovo Regno)','Mantelli trasparenti'],'b',960,560,560,'asimmetrica','v'),
 ('c','k','Abbigliamento per ruolo','root',1590,450,560,'ruolo','v'),
 ('cl','e',['Visir → gonna lunga fino al petto','Sacerdoti → pelle di leopardo sulla spalla','Soldati → gonnellino con grembiule in cuoio'],'c',1590,560,600,'visir','v')]},
3:{'q':"Come si vestiva la donna egiziana, nell'Antico Regno e nel Nuovo Regno?",'nodes':[
 ('root','c','Abbigliamento femminile',None,960,230,760,'Come','v'),
 ('a','k','Antico Regno','root',330,450,460,'Antico','v'),
 ('al','d',['Kalasiris aderente','Tessuto trasparente di lino bianco','Bretelle sulle spalle','Seno scoperto'],'a',330,560,580,'aderente','v'),
 ('b','k','Nuovo Regno','root',960,450,460,'Nuovo','v'),
 ('bl','d',['Doppia veste','Tessuti morbidi e plissettati','Ampie maniche a pipistrello'],'b',960,560,560,'doppia','v'),
 ('c','k','Varianti','root',1590,450,460,'Varianti','v'),
 ('cl','e',['Reticelle di perline','Bordi decorati','Drappeggi a scialle','Tuniche trasparenti per danzatrici e ancelle'],'c',1590,560,600,'reticelle','v')]},
4:{'q':"Quali calzature, gioielli, insegne e cure del corpo avevano gli Egiziani?",'nodes':[
 ('root','c','Gioielli, insegne e cura del corpo',None,960,495,860,'Gioielli','v'),
 ('dep','k','Depilazione e parrucche','root',480,185,560,'Depilazione','v'),
 ('depl','e',['Cranio rasato simbolo di nobiltà','Parrucche di capelli o fibre','Barba finta cerimoniale del faraone'],'dep',480,278,700,'cranio','v'),
 ('cur','k','Cura del corpo','root',1440,185,500,'Cura','v'),
 ('curl','e',['Lavaggio con natron e suabu','Oli protettivi','Khol per gli occhi','Henné per le unghie'],'cur',1440,278,640,'lavaggio','v'),
 ('cal','k','Calzature','root',280,640,400,'Calzature','v'),
 ('call','e',['Sandali infradito (tab-tebs)','In pelle o papiro','Bianchi per i sacerdoti'],'cal',280,712,520,'sandali','v'),
 ('gio','k','Gioielli','root',900,640,400,'Gioielli:','v'),
 ('giol','e',['Hosokh (ampio collare pettorale)','Contrappeso menat','Bracciali e ornamenti preziosi'],'gio',900,712,600,'hosokh','v'),
 ('ins','k','Insegne del faraone','root',1560,640,520,'Insegne','v'),
 ('insl','e',['Scettro heqa','Scettro was','Flagello nekhekh','Corona bianca (Hedjet)','Corona rossa (Deshret)','Corona doppia (Pschent)','Corona azzurra (Kheperesh)'],'ins',1560,712,560,'heqa','v')]},
5:{'q':"Come erano vestiti Tutankhamon e Ankhesenamon?",'nodes':[
 ('root','c','Il costume reale: Tutankhamon e Ankhesenamon',None,960,230,900,'Come','v'),
 ('a','k','Abbigliamento del sovrano','root',500,470,640,'sovrano','v'),
 ('al','e',['Skentis pieghettato lungo','Alta cintura cerimoniale','Collare hosokh','Corona Atef','Bracciali','Sandali infradito','Parrucca a casco'],'a',500,570,640,'pieghettato','v'),
 ('b','k','Abbigliamento di Ankhesenamon','root',1420,470,780,'Ankhesenamon:','v'),
 ('bl','e',['Kalasiris ampia e morbida','Maniche a pipistrello','Collare hosokh','Corona con piume di avvoltoio','Bracciali a strisce','Sandali','Parrucca a casco'],'b',1420,570,780,'ampia','v')]},
}
