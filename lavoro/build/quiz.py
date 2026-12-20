import json,openpyxl
Q={
"Q1":("Quiz 1 · Introduzione all'antropologia",[
 ("Da quali termini greci deriva la parola «antropologia»?","«anthropos» (uomo) e «logos» (discorso)",["«anthropos» (uomo) e «ethnos» (popolo)","«polis» (città) e «logos» (discorso)","«bios» (vita) e «logos» (discorso)"],"La parola deriva dai termini greci anthropos («uomo») e logos («discorso»)."),
 ("Quale disciplina analizza il comportamento sociale della società in generale?","La sociologia",["La psicologia","La biologia","L'antropologia"],"La sociologia analizza il comportamento sociale della società in generale."),
 ("Che cosa significa «elaborare una cultura»?","Modificare le condizioni naturali della vita introducendo regole",["Studiare il funzionamento del corpo umano","Raccogliere dati sul comportamento individuale","Descrivere soltanto le tradizioni popolari"],"Elaborare una cultura significa modificare le condizioni naturali della vita introducendo regole matrimoniali, giuridiche, economiche, morali e religiose."),
 ("In quale Paese viene istituita nel 1855 la prima cattedra di antropologia?","In Francia",["In Gran Bretagna","Negli Stati Uniti","In Italia"],"Nel 1855 viene istituita in Francia la prima cattedra di antropologia, a Parigi."),
 ("Chi pubblica negli anni cinquanta dell'Ottocento i primi studi sui nativi americani?","Henry Lewis Morgan",["Edward Burnett Tylor","Franz Boas","Marco Aime"],"Negli Stati Uniti Henry Lewis Morgan pubblica i primi studi sui nativi americani.")]),
"Q2":("Quiz 2 · Gli ambiti di indagine dell'antropologia",[
 ("Come studia l'uomo l'antropologia fisica?","Come essere biologico nel tempo e nello spazio",["Come produttore di cultura","Come membro di una società","Come soggetto di diritti"],"L'antropologia fisica studia l'uomo come essere biologico nel tempo e nello spazio."),
 ("Come viene chiamata l'antropologia culturale in Francia?","Etnologia",["Antropologia sociale","Paleoantropologia","Etnografia"],"L'antropologia culturale è chiamata etnologia in Francia e antropologia sociale in Gran Bretagna."),
 ("Quale specializzazione studia la vita degli antichi ominidi nella preistoria?","La paleoantropologia",["L'antropologia linguistica","L'antropologia della religione","L'antropologia urbana"],"La paleoantropologia studia la vita degli antichi ominidi nella preistoria."),
 ("Che cosa studia l'antropologia linguistica?","Il linguaggio e le relazioni tra lingua e cultura",["Le relazioni familiari","Le attività economiche","La religiosità e le ritualità"],"L'antropologia linguistica studia il linguaggio e le relazioni tra lingua e cultura."),
 ("Quale di questi è un nuovo indirizzo dell'antropologia del XXI secolo?","L'antropologia medica",["L'antropologia della parentela","La paleoantropologia","L'antropologia fisica"],"Tra i nuovi filoni ci sono l'antropologia urbana, ambientale, medica e visiva.")]),
"Q3":("Quiz 3 · La cultura e la sua trasformazione",[
 ("Chi formula nel 1871 la prima definizione scientifica ed estesa di cultura?","Edward Burnett Tylor",["Marco Aime","Henry Lewis Morgan","Bronisław Malinowski"],"Nel 1871 l'antropologo britannico Edward Burnett Tylor formula la prima definizione scientifica ed estesa di cultura."),
 ("Che cosa si può dire dei popoli cosiddetti primitivi?","Possiedono sistemi complessi di parentela, regole e visioni del mondo",["Sono privi di cultura","Hanno soltanto una cultura innata","Non hanno regole sociali"],"Non esistono popoli privi di cultura: anche le società definite primitive possiedono sistemi complessi di parentela, regole e visioni del mondo."),
 ("Come si acquisisce la cultura?","Viene trasmessa e appresa attraverso precisi processi",["È innata","Si eredita con i geni","Compare da sola con l'età"],"La cultura non è innata: viene trasmessa e appresa."),
 ("Come si chiama la trasmissione culturale dai genitori ai figli?","Verticale o discendente",["Orizzontale","Ascendente","Laterale"],"La trasmissione verticale o discendente avviene dai genitori ai figli."),
 ("Che cosa dimostra il caso di Victor?","Che l'essere umano ha assoluto bisogno di cultura e di socializzazione",["Che il linguaggio è innato","Che l'ambiente non influenza lo sviluppo","Che la cultura passa solo dai giovani agli adulti"],"Il caso di Victor dimostra che l'essere umano biologico ha assoluto bisogno della cultura e della socializzazione per svilupparsi appieno.")]),
"Q4":("Quiz 4 · L'antropologia sul campo",[
 ("Quale antropologo viene citato a proposito dell'antropologia sul campo?","Marco Aime",["Franz Boas","Edward Burnett Tylor","Henry Lewis Morgan"],"Come evidenzia l'antropologo Marco Aime, l'antropologia è una disciplina di confine."),
 ("Su che cosa si fonda l'antropologia come disciplina di confine?","Sull'esperienza diretta e sull'osservazione",["Su regole fisse e manuali rigidi","Soltanto sui testi scritti","Soltanto su questionari"],"L'antropologia si fonda sull'esperienza diretta e sull'osservazione."),
 ("Perché la ricerca sul campo non può basarsi su regole fisse?","Perché la costruzione di legami sociali è soggettiva, variabile e imprevedibile",["Perché le comunità sono tutte uguali","Perché l'osservazione è inutile","Perché il ricercatore deve restare neutrale"],"La ricerca sul campo non può basarsi su regole fisse o manuali rigidi, poiché la costruzione di legami sociali è per sua natura soggettiva, variabile e imprevedibile."),
 ("Che cosa significa «posizionamento» del ricercatore?","Essere consapevole di come vede il mondo e di come viene percepito dalla comunità ospitante",["Scegliere il luogo più comodo per lavorare","Non farsi mai coinvolgere","Seguire un manuale rigido"],"Il ricercatore deve essere consapevole del proprio posizionamento e di come viene percepito dalla comunità ospitante."),
 ("Quali elementi personali possono influenzare l'accesso a una comunità?","Genere, età e nazionalità",["Altezza, peso e colore degli occhi","Titolo di studio, reddito e professione","Lingua madre, religione e hobby"],"Elementi come il genere, l'età e la nazionalità influenzano e possono favorire o ostacolare l'accesso a una comunità.")]),
}
out={k:{"title":t,"items":[{"p":p,"a":a,"w":w,"ref":r} for p,a,w,r in it]} for k,(t,it) in Q.items()}
json.dump(out,open('/tmp/claude-0/w/build/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
wb=openpyxl.load_workbook('/tmp/claude-0/w/z/QUIZ/DOMANDE LEZIONE 1.xlsx'); ws=wb.active
rows=[r for r in ws.iter_rows(values_only=True)][1:]
ver={"title":"Verifica finale","soglia":80,"items":[{"p":r[0],"a":r[1],"w":[x for x in r[2:5]]} for r in rows if r[0]]}
json.dump(ver,open('/tmp/claude-0/w/build/verifica_finale.json','w'),ensure_ascii=False,indent=1)
print(len(ver['items']),[len(v['items']) for v in out.values()])
for r in rows: print(r[0],'|',r[1])
