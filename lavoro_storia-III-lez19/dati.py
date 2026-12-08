# dati della lezione: schermate delle slide (solo testo del docente, refusi corretti) e finestre temporali (secondi dell'originale)
TITOLO="L'EUROPA DEL SEICENTO E LA GUERRA DEI TRENT'ANNI"
MATERIA="Storia III"
DOC="Giorgio Mazzotti"
ARGS=["La Francia nel Seicento","La crisi della Spagna e l'Italia spagnola","La guerra dei trent'anni"]
# tipo: 'cards' (title, sub, cards, chiavi, kw=[parole per cercare il tempo]) | 'img' (file, didascalia)
SCR={
'F1':dict(arg=1,page=2,title="La Francia nella prima metà del Seicento",cards=[
 "Il rafforzamento della monarchia: sotto Enrico IV di Borbone, la Francia si avvia a diventare la monarchia più potente e accentrata d'Europa.",
 "La pacificazione religiosa: l'Editto di Nantes (1598) garantisce diritti civili e piazze forti (come La Rochelle) ai protestanti ugonotti.",
 "La tassa della paulette: rende ereditarie le cariche pubbliche dietro pagamento annuale."],
 kw=[["rafforzamento","monarchia","Borbone","accentrata"],["Nantes","editto","ugonotti","pacificazione","Rochelle"],["paulette","ereditarie","cariche"]],
 chiavi=["Enrico IV","Editto di Nantes","ugonotti","paulette"]),
'F2':dict(arg=1,page=2,title="La tassa della paulette",cards=[
 "Introiti per abbassare le tasse a contadini e artigiani.",
 "Nascita della nobiltà di toga, fedele alla Corona, che riduce il peso della tradizionale nobiltà di spada."],
 kw=[["introiti","tasse","contadini","artigiani","abbassare"],["toga","spada","nobiltà","fedele"]],
 chiavi=["paulette","nobiltà di toga","nobiltà di spada"]),
'F3':dict(arg=1,page=3,title="Instabilità e l'ascesa di Richelieu",cards=[
 "La reggenza: nel 1610 Enrico IV viene assassinato; il figlio Luigi XIII ha solo 9 anni e la reggenza passa a Maria de' Medici.",
 "Stati generali (1614): convocati dalla nobiltà per abolire la paulette e limitare il re, ma non portano a risultati tangibili.",
 "L'ascesa del Cardinale Richelieu: guadagna la fiducia della Corona e nel 1624 diventa primo ministro di Luigi XIII, guidando la politica francese fino al 1642."],
 kw=[["reggenza","assassinato","Medici","Luigi"],["Stati","generali","1614","abolire"],["Richelieu","ministro","1624","fiducia"]],
 chiavi=["reggenza","Maria de' Medici","Stati generali","Richelieu"]),
'F4':dict(arg=1,page=4,img='richelieu',title="Il Cardinale Richelieu",cap="Philippe de Champaigne, Ritratto del cardinale Richelieu, 1633-1640, Varsavia, Muzeum Narodowe"),
'F5':dict(arg=1,page=5,title="La politica di Richelieu per il consolidamento dello Stato",cards=[
 "Misure economiche: impulso all'industria navale, espansione coloniale (Antille, Canada, Senegal) e nascita di grandi compagnie commerciali.",
 "Pressione fiscale: forte carico di tasse sull'agricoltura per finanziare le guerre, provocando rivolte contadine represse con violenza."],
 kw=[["economiche","navale","coloniale","Antille","Canada","Senegal","compagnie"],["fiscale","tasse","agricoltura","contadine","rivolte"]],
 chiavi=["industria navale","colonie","pressione fiscale"]),
'F6':dict(arg=1,page=5,title="Centralizzazione del potere",cards=[
 "Sottomissione degli ugonotti: distruzione delle loro fortezze per eliminare l'autonomia militare (assedio ed espugnazione di La Rochelle 1627-1628).",
 "Controllo dei nobili: istituzione degli intendenti, funzionari borghesi fedeli al re inviati nelle province per riscuotere tasse e amministrare la giustizia."],
 kw=[["ugonotti","fortezze","Rochelle","assedio","espugnazione"],["nobili","intendenti","funzionari","province","giustizia"]],
 chiavi=["La Rochelle","intendenti","funzionari borghesi"]),
'F7':dict(arg=1,page=6,title="Espansione territoriale e il governo di Mazzarino",cards=[
 "Politica estera di Richelieu: concentrata sull'indebolimento degli Asburgo; nel 1635 decide l'intervento nella Guerra dei trent'anni a fianco dei protestanti.",
 "Il Cardinale Mazzarino: succede a Richelieu nel 1642 e assume la reggenza durante la minorità del futuro Luigi XIV."],
 kw=[["estera","Asburgo","1635","intervento","protestanti"],["Mazzarino","succede","1642","reggenza","minorità"]],
 chiavi=["Asburgo","Mazzarino","1635"]),
'F8':dict(arg=1,page=6,title="Le rivolte della Fronda (1648-1653)",cards=[
 "Fronda parlamentare (1648-1649): promossa dalla nobiltà di toga contro nuove tasse; la corte è costretta a fuggire da Parigi prima di negoziare.",
 "Fronda dei principi (1650): guidata dall'aristocrazia di spada contro il potere dei funzionari reali; viene infine sedata dalla monarchia."],
 kw=[["parlamentare","toga","tasse","fuggire","Parigi","negoziare"],["principi","aristocrazia","spada","funzionari","sedata"]],
 chiavi=["Fronda","Mazzarino","nobiltà di toga","nobiltà di spada"]),
'F9':dict(arg=1,page=7,img='mazzarino',title="Il Cardinale Mazzarino",cap="Pierre Mignard, Ritratto del cardinale Giulio Mazzarino, 1658-1660, Chantilly, Musée Condé"),
'S1':dict(arg=2,page=8,title="La crisi della Spagna nel Seicento",cards=[
 "Declino economico: alla morte di Filippo II (1598) emerge la debolezza spagnola rispetto a Inghilterra e Province Unite.",
 "Fattori della crisi: mancanza di una borghesia mercantile e mentalità aristocratica contraria al lavoro commerciale.",
 "Fattori della crisi: esaurimento dell'argento americano e spese belliche enormi che portano la Corona a dichiarare bancarotta quattro volte."],
 kw=[["Declino","Filippo","1598","debolezza","Inghilterra","Province"],["borghesia","mercantile","mentalità","aristocratica"],["argento","americano","bancarotta","spese","belliche"]],
 chiavi=["Filippo II","borghesia mercantile","argento americano","bancarotta"]),
'S2':dict(arg=2,page=8,title="La crisi della Spagna nel Seicento",cards=[
 "Espulsione dei moriscos (1609): musulmani convertiti, la cui cacciata priva il regno di una forza attiva in agricoltura e artigianato.",
 "I «favoriti» (validos): Filippo III e Filippo IV delegano il potere politico a nobili di fiducia, rispettivamente il duca di Lerma e il conte duca di Olivares."],
 kw=[["moriscos","espulsione","musulmani","convertiti","cacciata"],["favoriti","validos","Lerma","Olivares","delegano"]],
 chiavi=["moriscos","validos","Lerma","Olivares"]),
'S3':dict(arg=2,page=8,title="Le rivolte del 1640",cards=[
 "Rivolte del 1640: le politiche fiscali e l'accentramento di Olivares provocano le insurrezioni di Catalogna (repressa a fatica nel 1652) e Portogallo (che ottiene l'indipendenza)."],
 kw=[["1640","rivolte","Catalogna","Portogallo","indipendenza"]],
 chiavi=["Olivares","Catalogna","Portogallo"]),
'I1':dict(arg=2,page=9,title="L'Italia sotto il dominio spagnolo",cards=[
 "Panorama iniziale: primi trent'anni del Seicento caratterizzati da pace, alta concentrazione urbana e ricche attività artigianali e finanziarie nel Centro-Nord.",
 "Il declino (dopo il 1630): carestie ed epidemie di peste decimano la popolazione; il commercio decade per la concorrenza dei traffici atlantici di inglesi e olandesi."],
 kw=[["panorama","pace","urbana","artigianali","finanziarie","Centro"],["declino","1630","carestie","peste","commercio","atlantici"]],
 chiavi=["peste","traffici atlantici","Centro-Nord"]),
'I2':dict(arg=2,page=9,title="I territori sotto la Spagna",cards=[
 "Ducato di Milano: ruolo strategico militare («barriera» contro la Francia); subisce forte tassazione ed eserciti di passaggio che diffondono la peste.",
 "Regno di Napoli e Sud Italia: sfruttamento economico per finanziare le guerre di Madrid, con un fenomeno di «rifeudalizzazione» (ritorno al potere baronale)."],
 kw=[["Milano","barriera","Francia","tassazione","eserciti"],["Napoli","Sud","sfruttamento","rifeudalizzazione","baronale","Madrid"]],
 chiavi=["Ducato di Milano","Regno di Napoli","rifeudalizzazione"]),
'I3':dict(arg=2,page=9,title="La rivolta di Masaniello",cards=[
 "La rivolta di Masaniello (Napoli, 1647): insurrezione popolare contro la tassa sulla frutta; dopo l'uccisione di Masaniello la protesta assume valore politico con la proclamazione di una breve repubblica, stroncata dalla flotta spagnola."],
 kw=[["Masaniello","1647","frutta","repubblica","flotta"]],
 chiavi=["Masaniello","tassa sulla frutta","repubblica"]),
'G1':dict(arg=3,page=10,title="La Guerra dei trent'anni (1618-1648)",sub="cause e prime fasi",cards=[
 "Natura del conflitto: ultima grande guerra di religione in Europa, ma causata anche da rivalità politiche per l'egemonia continentale.",
 "Cause scatenanti: frammentazione religiosa del Sacro Romano Impero (pace di Augusta esclusiva per cattolici e luterani, con esclusione dei calvinisti) e politica repressiva degli imperatori Asburgo (Ferdinando II)."],
 kw=[["natura","guerra","religione","egemonia","continentale"],["cause","Augusta","luterani","calvinisti","Ferdinando","repressiva"]],
 chiavi=["pace di Augusta","calvinisti","Ferdinando II"]),
'G2':dict(arg=3,page=10,img='mappa',title="L'Europa dopo le paci di Vestfalia (1648)",cap="Carta dell'Europa dopo le paci di Vestfalia (1648)"),
'G3':dict(arg=3,page=10,title="Le prime fasi della guerra",cards=[
 "Fase boemo-palatina (1618-1625): inizia con la defenestrazione di Praga (1618) dopo le limitazioni alla libertà religiosa; si chiude con la vittoria cattolica nella battaglia della Montagna Bianca (1620).",
 "Fase danese (1625-1629): intervento di Cristiano IV di Danimarca a sostegno dei protestanti; sconfitto dalle truppe imperiali e cattoliche guidate da Tilly e Wallenstein."],
 kw=[["boemo","palatina","defenestrazione","Praga","Montagna","Bianca"],["danese","Cristiano","Danimarca","Tilly","Wallenstein"]],
 chiavi=["defenestrazione di Praga","Montagna Bianca","Tilly","Wallenstein"]),
'G4':dict(arg=3,page=11,title="La fase svedese e la fase francese",cards=[
 "Fase svedese (1630-1635): Gustavo Adolfo di Svezia, sostenuto dalla Francia, invade la Germania con un esercito nazionale motivato; ottiene grandi vittorie ma muore in battaglia.",
 "Fase francese (1635-1648): la Francia entra direttamente in guerra contro gli Asburgo; la vittoria decisiva francese a Rocroi (1643) e le rivolte interne alla Spagna ribaltano il conflitto."],
 kw=[["svedese","Gustavo","Adolfo","Svezia","Germania"],["francese","Francia","Rocroi","1643","Asburgo"]],
 chiavi=["Gustavo Adolfo","Rocroi","Asburgo"]),
'G5':dict(arg=3,page=11,title="Le paci di Vestfalia (1648)",cards=[
 "Religione: confermata la pace di Augusta ed estesa anche al calvinismo; consentito il culto privato diverso da quello del sovrano.",
 "Politica: trionfo del principio dell'equilibrio europeo (p. 8). L'Impero perde autorità e i principi tedeschi ottengono autonomia estera.",
 "Geopolitica: la Svezia ottiene l'egemonia sul Baltico; la Francia estende i confini verso il Reno; la Spagna riconosce l'indipendenza delle Province Unite e ne esce ridimensionata."],
 kw=[["religione","Augusta","calvinismo","culto","privato"],["politica","equilibrio","Impero","autorità","principi","autonomia"],["geopolitica","Svezia","Baltico","Reno","Province","Spagna"]],
 chiavi=["Vestfalia","equilibrio europeo","Baltico","Reno","Province Unite"]),
}
ORDINE=['F1','F2','F3','F4','F5','F6','F7','F8','F9','M1','S1','S2','S3','I1','I2','I3','M2','G1','G2','G3','G4','G5','M3']
PAG={k:i+2 for i,k in enumerate(ORDINE)}
