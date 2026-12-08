import json
def it(p,a,w,e): return {"p":p,"a":a,"w":w,"e":e}
Q={
"Q1":{"title":"Quiz 1 · La Francia nel Seicento","items":[
 it("Che cosa rende la tassa della paulette?","Rende ereditarie le cariche pubbliche, dietro pagamento annuale",["Rende gratuite le cariche pubbliche","Abolisce le tasse sull'agricoltura","Dà ai protestanti le piazze forti"],"La paulette rende ereditarie le cariche pubbliche dietro pagamento annuale."),
 it("Che cosa garantisce ai protestanti ugonotti l'Editto di Nantes, del 1598?","Diritti civili e piazze forti, come La Rochelle",["L'esclusione da ogni carica pubblica","La conversione al cattolicesimo","Il controllo degli intendenti"],"L'Editto di Nantes garantisce diritti civili e piazze forti agli ugonotti."),
 it("Dopo l'assassinio di Enrico IV, nel 1610, a chi passa la reggenza?","A Maria de' Medici",["Al Cardinale Richelieu","Al Cardinale Mazzarino","Agli Stati generali"],"Luigi XIII ha solo 9 anni e la reggenza passa a Maria de' Medici."),
 it("Che cosa sono gli intendenti istituiti da Richelieu?","Funzionari borghesi fedeli al re, inviati nelle province",["Capi militari degli ugonotti","Membri della nobiltà di spada","Ministri della reggente"],"Gli intendenti riscuotono le tasse e amministrano la giustizia nelle province."),
 it("Quale fu la Fronda dei principi, nel 1650?","Una rivolta dell'aristocrazia di spada contro il potere dei funzionari reali",["Una rivolta dei contadini contro la tassa sull'agricoltura","Una rivolta della nobiltà di toga contro nuove tasse","Una rivolta degli ugonotti a La Rochelle"],"La Fronda dei principi, guidata dall'aristocrazia di spada, viene infine sedata dalla monarchia.")]},
"Q2":{"title":"Quiz 2 · La crisi della Spagna e l'Italia spagnola","items":[
 it("Quante volte la Corona spagnola dichiara bancarotta nel Seicento?","Quattro volte",["Una volta","Due volte","Sette volte"],"L'esaurimento dell'argento americano e le spese belliche portano a quattro bancarotte."),
 it("Chi sono i moriscos, espulsi nel 1609?","Musulmani convertiti",["Nobili di fiducia del re","Mercanti genovesi","Protestanti francesi"],"La loro cacciata priva il regno di una forza attiva in agricoltura e artigianato."),
 it("Chi sono i «favoriti» (validos) di Filippo III e Filippo IV?","Nobili di fiducia a cui il re delega il potere politico",["Banchieri che finanziano le guerre","Funzionari inviati nelle province","Capi delle rivolte del 1640"],"Sono il duca di Lerma e il conte duca di Olivares."),
 it("Quale territorio ottiene l'indipendenza dopo le rivolte del 1640?","Il Portogallo",["La Catalogna","Il Regno di Napoli","Il Ducato di Milano"],"La Catalogna viene repressa a fatica nel 1652; il Portogallo ottiene l'indipendenza."),
 it("Contro quale tassa insorge Masaniello a Napoli, nel 1647?","La tassa sulla frutta",["La tassa sul sale","La paulette","La tassa sul grano"],"Dopo l'uccisione di Masaniello la protesta assume valore politico e nasce una breve repubblica.")]},
"Q3":{"title":"Quiz 3 · La guerra dei trent'anni","items":[
 it("Quale episodio apre la guerra dei trent'anni, nel 1618?","La defenestrazione di Praga",["La battaglia di Rocroi","La pace di Augusta","La morte di Gustavo Adolfo"],"La fase boemo-palatina inizia con la defenestrazione di Praga, nel 1618."),
 it("Quale battaglia chiude la fase boemo-palatina, nel 1620?","La battaglia della Montagna Bianca",["La battaglia di Rocroi","La battaglia di La Rochelle","La battaglia di Lubecca"],"Si chiude con la vittoria cattolica nella battaglia della Montagna Bianca."),
 it("Chi guida le forze protestanti nella fase svedese, dal 1630?","Gustavo Adolfo di Svezia",["Cristiano IV di Danimarca","Wallenstein","Tilly"],"Gustavo Adolfo ottiene grandi vittorie ma muore in battaglia."),
 it("Quale vittoria francese, nel 1643, ribalta il conflitto?","Rocroi",["La Montagna Bianca","La Rochelle","Vestfalia"],"La Francia, entrata in guerra nel 1635, vince a Rocroi."),
 it("Che cosa stabiliscono le paci di Vestfalia, nel 1648, in campo religioso?","La pace di Augusta è confermata ed estesa anche al calvinismo",["La pace di Augusta è abolita","Solo il cattolicesimo è ammesso","Il culto privato è vietato"],"Viene consentito il culto privato diverso da quello del sovrano.")]}
}
json.dump(Q,open('quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
