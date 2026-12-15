import json, re, unicodedata, openpyxl
Q={
1:("Identità e tutela del Made in Italy",[
("Perché la cucina italiana non ha un modello unico nazionale?","È il risultato di tante identità regionali e locali",["Perché l'Italia è sempre stata un unico Stato","Perché ogni regione usa solo ingredienti stranieri","Perché le ricette sono uguali da Nord a Sud"]),
("Quale articolo della Costituzione italiana riconosce l'importanza del paesaggio e del patrimonio storico-artistico?","Articolo 9",["Articolo 3","Articolo 12","Articolo 45"]),
("Che cosa significa la sigla DOP?","Denominazione di Origine Protetta",["Indicazione Geografica Protetta","Specialità Tradizionale Garantita","Distribuzione Ortofrutticola Prodotta"]),
("Che cos'è l'Italian sounding?","Un fenomeno ingannevole che sfrutta nomi, immagini e colori evocativi dell'Italia per vendere prodotti non autentici",["Un marchio europeo che certifica i prodotti italiani","Un festival di musica italiana all'estero","Una legge che vieta di esportare i prodotti italiani"]),
("Quale soluzione aiuta a contrastare l'Italian sounding?","Un'informazione corretta rivolta ai consumatori stranieri",["Aumentare le barriere commerciali","Vendere i prodotti solo in Italia","Eliminare i marchi di qualità"])]),
2:("Nord-Ovest",[
("Quale formaggio DOP è tipico della Valle d'Aosta?","La Fontina DOP",["Il Gorgonzola","Il Pecorino Romano DOP","L'Asiago"]),
("Quale ingrediente piemontese si usa per i baci di dama e per il cioccolato gianduja?","Le Nocciole di Piemonte DOP",["Il pistacchio di Bronte DOP","Le castagne","I limoni di Amalfi e Sorrento IGP"]),
("Quale ingrediente è essenziale per il pesto ligure?","Il Basilico di Prà Genovese DOP",["Il tartufo bianco","Il radicchio rosso","Lo zafferano dell'Aquila DOP"]),
("Quale focaccia ligure è IGP?","La focaccia di Recco IGP",["La piadina romagnola IGP","Il pane carasau","Il pane di Altamura DOP"]),
("Quale dolce lombardo è celebre insieme al torrone di Cremona?","Il panettone di Milano",["Il pandoro di Verona","La gubana","Il panforte di Siena"])]),
3:("Nord-Est",[
("Quali piatti sono simbolo del Trentino-Alto Adige?","I canederli e gli spätzle",["Gli arancini e la pasta alla Norma","Gli agnolotti e il vitello tonnato","I cavatelli e il brodetto"]),
("Di quale città è tipico il pandoro, dolce del Veneto?","Verona",["Milano","Siena","Cremona"]),
("Quale prosciutto DOP è una specialità del Friuli-Venezia Giulia?","Il Prosciutto di San Daniele DOP",["Il Prosciutto di Parma DOP","Il Jambon de Bosses DOP","Il Prosciutto di Norcia IGP"]),
("Quale salume IGP è tipico dell'Emilia-Romagna?","La Mortadella di Bologna IGP",["Il lardo di Colonnata IGP","Il ciauscolo IGP","La 'nduja"]),
("Quale condimento è tipico dell'Emilia-Romagna?","L'Aceto Balsamico Tradizionale",["Il pesto","La bagna caòda","L'olio extravergine d'oliva di Norcia"])]),
4:("Centro Italia",[
("Che cos'è il pane sciapo, usato in Toscana nella ribollita?","Un pane senza sale",["Un pane di segale nero","Un pane con il peperoncino","Un pane dolce con l'uvetta"]),
("Quale lardo IGP è prodotto in Toscana?","Il lardo di Colonnata IGP",["Il Lardo d'Arnad DOP","Il Prosciutto di Norcia IGP","Il ciauscolo IGP"]),
("Quale salume marchigiano ha una consistenza spalmabile?","Il ciauscolo IGP",["Il Jambon de Bosses DOP","Il Culatello di Zibello DOP","Il Prosciutto di Norcia IGP"]),
("Quali ingredienti semplici danno vita alla carbonara e all'amatriciana nel Lazio?","Il Pecorino Romano DOP e il guanciale",["La mozzarella e il basilico","Il gorgonzola e lo speck","Il burro e la salvia"]),
("Quale legume IGP umbro è citato nella cucina della regione?","La lenticchia di Castelluccio di Norcia IGP",["I fagioli di Sarconi IGP","Il peperone crusco di Senise IGP","La cipolla rossa di Tropea IGP"])]),
5:("Abruzzo, Molise, Campania e Puglia",[
("Quale prodotto DOP è un'eccellenza abruzzese?","Lo zafferano dell'Aquila DOP",["Il pomodoro San Marzano DOP","Il pistacchio di Bronte DOP","Il Pecorino Romano DOP"]),
("A quali tradizioni è legato il Molise?","Alla transumanza",["Alla viticoltura a terrazzamento","Alla dominazione sabauda","Alle influenze mitteleuropee"]),
("Quale pomodoro DOP è un prodotto iconico della Campania?","Il pomodoro San Marzano DOP",["Il pomodoro di Pachino IGP","La cipolla rossa di Tropea IGP","Il peperone crusco di Senise IGP"]),
("Quale pane DOP si produce in Puglia?","Il pane di Altamura DOP",["Il pane carasau","Il pane sciapo","Il pane nero di segale"]),
("Quale pasta pugliese è spesso abbinata alle cime di rapa?","Le orecchiette",["I cavatelli","I maccheroni alla chitarra","Le trofie"])]),
6:("Basilicata, Calabria, Sicilia e Sardegna",[
("Come viene chiamata la cucina della Basilicata?","Cucina lucana",["Cucina valdostana","Cucina romana","Cucina sabauda"]),
("Quale peperone IGP è un prodotto tipico della Basilicata?","Il peperone crusco di Senise IGP",["La cipolla rossa di Tropea IGP","Il carciofo romanesco IGP","Il pomodoro di Pachino IGP"]),
("Quale ingrediente è molto usato nella cucina calabrese?","Il peperoncino",["Lo zafferano","Il basilico","Il tartufo"]),
("Quale pistacchio DOP è tipico della Sicilia?","Il pistacchio di Bronte DOP",["Le Nocciole di Piemonte DOP","Il pecorino sardo","I limoni di Amalfi e Sorrento IGP"]),
("Quale pane è tipico della Sardegna ed è legato alla vita pastorale?","Il pane carasau",["Il pane di Altamura DOP","Il pane nero di segale","Il pane sciapo"])])}
C=json.load(open('cards.json'))
def norm(t):
    t=unicodedata.normalize('NFD',t.lower());t=''.join(c for c in t if unicodedata.category(c)!='Mn');return set(w[:6] for w in re.findall(r'[a-z0-9]+',t) if len(w)>3)
def ref(q,a):
    qa=norm(a)|norm(q);best=max(C,key=lambda c:len(qa&norm(c['testo'])));return best['testo']
out={}
for k,(tit,items) in Q.items():
    out['Q%d'%k]={'title':'Quiz %d · %s'%(k,tit),'items':[{'p':p,'a':a,'w':w,'ref':ref(p,a)} for p,a,w in items]}
json.dump(out,open('out/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
wb=openpyxl.load_workbook('/work/lez05/Lezione.5.-.Made.in.Italy.xlsx');ws=wb.active
rows=[r for r in ws.iter_rows(min_row=2,values_only=True) if r[0]]
ft={'title':'Test finale · Made in Italy','items':[{'p':r[0],'a':r[1],'w':[x for x in r[2:] if x],'ref':ref(r[0],r[1])} for r in rows]}
json.dump(ft,open('out/verifica_finale.json','w'),ensure_ascii=False,indent=1)
print(len(rows),'domande verifica');print({k:len(v['items']) for k,v in out.items()})
