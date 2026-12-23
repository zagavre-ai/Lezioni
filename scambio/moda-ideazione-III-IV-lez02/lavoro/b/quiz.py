import json
Q={}
def q(k,title,items): Q[f'Q{k}']={'title':f'Quiz {k} · {title}','items':[{'p':p,'a':a,'w':w,'e':e} for p,a,w,e in items]}
q(1,"La civiltà egizia: società, tessuti e colori",[
("Chi definì l'Egitto «un dono del Nilo»?","Lo storico Erodoto",["Il faraone Cheope","Lo scriba Hunefer","Il sacerdote Kherouef"],"Lo storico Erodoto, vissuto circa 2500 anni fa, definì l'Egitto un dono del Nilo."),
("Quali sono i tre grandi periodi della storia egizia?","Antico Regno, Medio Regno e Nuovo Regno",["Predinastico, Greco e Romano","Basso Egitto, Alto Egitto e Delta","Menfi, Tebe e Alessandria"],"La storia si divide in Antico Regno, Medio Regno e Nuovo Regno, intervallati dai Periodi Intermedi."),
("Quale fibra tessile era la più diffusa nell'antico Egitto?","Il lino",["La lana","Il cotone","La seta"],"La fibra più diffusa era il lino; il cotone compare solo in epoca tarda e la seta in periodo greco-romano."),
("Che significato aveva il colore nero?","Il fertile limo: rigenerazione e rinascita spirituale",["La purezza e la sacralità","Il sangue, la forza e la vittoria","La vegetazione e l'abbondanza"],"Il nero era il colore del fertile limo e rappresentava la rigenerazione e la rinascita spirituale."),
("Come venivano preparate le fibre del lino?","Raccolta degli steli, macerazione per separare le fibre e filatura con il fuso",["Tosatura, cardatura e feltratura","Bollitura dei bozzoli e trattura del filo","Sgranatura, pressatura e filatura a macchina"],"La lavorazione del lino prevede la raccolta degli steli, la macerazione per separare le fibre e la filatura con il fuso."),
])
q(2,"L'abbigliamento maschile",[
("Da quale elemento semplice parte l'abbigliamento maschile?","Da una cintura in vita a cui è appeso un astuccio",["Da una lunga tunica con maniche","Da un mantello trasparente","Da una veste a doppio strato"],"L'abbigliamento maschile parte da una semplice cintura in vita a cui è appeso un astuccio."),
("Come si chiama il gonnellino di lino dei nobili?","Skentis, o shendit",["Klaft","Hosokh","Menat"],"Il gonnellino confezionato in lino si chiama skentis o shendit."),
("Che cosa indossavano di solito pescatori e raccoglitori di papiro?","Un perizoma, un corto panno grezzo, oppure lavoravano nudi",["Uno skentis plissettato con fili d'oro","La kalasiris di lino finissimo","Una pelle di leopardo"],"I lavoratori ordinari indossavano unicamente un perizoma o un corto panno grezzo, oppure lavoravano nudi."),
("Che cosa indossavano sopra la spalla i sacerdoti durante le funzioni sacre?","Una pelle di leopardo o di pantera",["Un mantello di lana","Una corazza di cuoio","Un collare shebyu"],"Durante le funzioni sacre i sacerdoti indossavano una pelle di leopardo o di pantera, con testa, zampe e coda visibili."),
("Che cosa è la kalasiris maschile del Nuovo Regno?","Una lunga tunica di lino finissimo, spesso plissettata, con apertura per la testa e maniche ampie",["Un corto gonnellino di cuoio","Un perizoma triangolare","Un copricapo di lino a righe"],"Nel Nuovo Regno compare la kalasiris: un rettangolo di stoffa con apertura per la testa e maniche ampie."),
])
q(3,"L'abbigliamento femminile",[
("Quale ruolo aveva la donna nella società egiziana?","Poteva ricoprire ruoli pubblici ed era la padrona della casa",["Non poteva possedere beni","Era esclusa da ogni ruolo pubblico","Viveva sempre in clausura nei templi"],"La donna poteva ricoprire ruoli pubblici ed era l'indiscussa padrona della casa."),
("Qual era la caratteristica principale dell'abbigliamento femminile?","L'esaltazione delle forme del corpo con tuniche trasparenti",["L'uso di vesti pesanti di lana","La copertura completa del corpo","L'uso di armature di cuoio"],"La caratteristica principale era l'esaltazione delle forme del corpo attraverso tuniche trasparenti."),
("Come era la kalasiris dell'Antico Regno?","Fasciante, lunga fino alle caviglie, con il seno scoperto, sorretta da una o due bretelle",["Ampia, con maniche a pipistrello","Corta, in cuoio, con una cintura di perle","Doppia, annodata sul petto"],"Nell'Antico Regno la kalasiris era fasciante, lunga fino alle caviglie e sorretta da due ampie bretelle o da una sola bretella obliqua."),
("Che cosa cambia nel Nuovo Regno?","Si abbandona l'abito unico a favore della doppia veste",["Si torna al solo perizoma","Si usa solo lana grezza","Spariscono le pieghe"],"Nel Nuovo Regno vesti plissettate e morbide portano all'abbandono dell'abito unico a favore della doppia veste."),
("Che forma hanno le maniche della seconda tunica annodata sul petto?","Ampie maniche a pipistrello",["Maniche strette e lunghe","Maniche a sbuffo di cuoio","Nessuna manica"],"La seconda tunica, ampia e plissettata, è annodata sul petto in modo da creare ampie maniche a pipistrello."),
])
q(4,"Calzature, gioielli e cura del corpo",[
("Come si chiamano i sandali infradito egiziani?","Tab-tebs",["Menat","Udjat","Suabu"],"Questa sorta di moderno infradito prende il nome di tab-tebs."),
("Di che colore dovevano essere i sandali dei sacerdoti?","Obbligatoriamente bianchi",["Neri","Rossi","Dorati"],"I sandali dei sacerdoti devono essere obbligatoriamente di colore bianco."),
("Che cos'è l'hosokh?","Un ampio collare pettorale di perle che copre spalle e petto",["Un copricapo a righe gialle e blu","Un bastone con tre fruste","Una pasta detergente"],"L'hosokh è un ampio collare pettorale composto da perle di pietra, ceramica o metallo."),
("A che cosa serve il menat?","A fare da contrappeso sul retro del collare",["A lavare il corpo","A fissare la barba finta","A scurire le ciglia"],"Per sostenere il peso del collare serve sul retro un contrappeso chiamato menat."),
("Che cosa è il khol?","Una sostanza scura per allungare e proteggere gli occhi",["Una pasta di argilla e cenere","Un profumo di acacia","Un lino pregiato"],"Il khol disegna un contorno a forma di pesce, richiamando l'occhio del dio Horus."),
])
q(5,"Il costume reale e i ruoli sociali",[
("Di che materiale è lo schienale del trono di Tutankhamon?","Legno placcato d'oro e d'argento con intarsi di paste vitree",["Pietra calcarea dipinta","Bronzo fuso","Avorio e cuoio"],"Lo schienale è in legno placcato d'oro e d'argento con intarsi di paste vitree."),
("Quale corona porta il sovrano sul trono?","La corona atef",["La corona rossa deshret","La corona azzurra kheperesh","Il nemes"],"Il sovrano porta il collare hosokh e la corona Atef, con corna di ariete, piume di struzzo e disco solare."),
("Come è la kalasiris di Ankhesenamon?","Ampia e morbida, annodata sotto il seno, con maniche a pipistrello",["Corta e rigida","Di cuoio con piastre","Fasciante senza bretelle"],"La kalasiris di Ankhesenamon è ampia e morbida, annodata sotto il seno in modo da formare maniche a pipistrello."),
("Come si veste il visir?","Con una lunga gonna liscia che copre il petto, trattenuta da un cordino intorno al collo",["Con uno shendit corto","Con una pelle di leopardo","Con un perizoma"],"Il visir indossa una lunga gonna liscia che copre il petto, trattenuta da un cordino intorno al collo."),
("Che cosa portano i soldati?","Uno shendit corto, grembiule in cuoio, piastra pettorale e casco di cuoio",["Una lunga kalasiris","Un nemes a righe","Una pelle di pantera"],"I soldati non hanno una vera divisa: shendit corto, grembiule-pendaglio in cuoio, piastra pettorale e casco."),
])
q(6,"L'evoluzione delle vesti",[
("Che cosa indossa il sovrano nel periodo predinastico, intorno al 3150 a.C. (avanti Cristo)?","Una corta tunica asimmetrica annodata sulla spalla sinistra, con la coda sul retro",["Uno skentis a campana","Una doppia veste plissettata","Un mantello trasparente"],"Il sovrano indossa una corta tunica asimmetrica annodata sulla spalla sinistra, completata dalla tradizionale coda."),
("Com'è lo skentis del Medio Regno?","A campana, lungo fino al ginocchio e irrigidito dall'inamidatura",["Corto e di cuoio","Lungo fino al polpaccio e leggero","Un semplice perizoma"],"Nel Medio Regno lo skentis a campana, reso rigido dall'inamidatura, forma un grembiule triangolare sul davanti."),
("Dove si vedono i capi più raffinati della diciottesima dinastia?","Nelle raffigurazioni della tomba di Kherouef",["Nella tomba di Hunefer","Nel trono di Nefertiti","Nel tempio di Ramesse"],"Nella diciottesima dinastia la massima raffinatezza si nota nelle raffigurazioni della tomba di Kherouef."),
("A quando risale il papiro di Hunefer?","Al 1285 a.C. (avanti Cristo)",["Al 3150 a.C. (avanti Cristo)","Al 30 a.C. (avanti Cristo)","Al 1553 a.C. (avanti Cristo)"],"Il papiro di Hunefer risale al 1285 a.C."),
("Che cosa fanno le danzatrici ai banchetti, intorno al 1555 a.C. (avanti Cristo)?","Portano lunghe tuniche aderenti e trasparenti con una cintura di perle e nastri di loto",["Portano pesanti mantelli di lana","Portano solo un perizoma","Portano uno skentis a campana"],"Le danzatrici portano lunghe tuniche aderenti e trasparenti, con una cintura di perle e nastri con fiori di loto."),
])
q(7,"Copricapi, parrucche, insegne e moda di oggi",[
("Che cos'è il nemes?","Il klaft in tessuto pregiato a righe gialle e blu",["Una corona rossa","Un collare di perle","Un tipo di sandalo"],"Quando il klaft è in tessuto pregiato a righe gialle e blu prende il nome di nemes."),
("Che cosa simboleggia la corona doppia pschent?","La sovranità sull'intero Egitto unificato",["Solo l'Alto Egitto","Solo il Basso Egitto","La guerra"],"Il pschent nasce dall'unione della corona bianca e di quella rossa."),
("Che cos'è la corona kheperesh?","La corona azzurra, detta corona di guerra, a forma di elmetto",["La corona della regina madre","La corona sacra a Osiride","La corona bianca"],"La corona azzurra, o kheperesh, è conosciuta come corona di guerra."),
("Che cosa simboleggia lo scarabeo come amuleto?","Il dio solare e la rinascita dal mondo sotterraneo",["La salute","La floridezza della vita","La barca lunare"],"Lo scarabeo è il simbolo del dio solare che evoca la rinascita dal mondo sotterraneo."),
("Come si ispira la moda di oggi al costume egiziano?","Con schizzi, cartella colori e disegni in piano con motivi geometrici su tessuti moderni come la maglia jersey",["Copiando solo le pitture parietali","Usando soltanto la lana","Senza cartella colori"],"Si parte da rilievi e pitture, si fanno schizzi, una cartella colori e disegni in piano su tessuti come la maglia jersey."),
])
json.dump(Q,open('/tmp/claude-0/s/185325064225/scratchpad/w/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
print(sum(len(v['items']) for v in Q.values()))
