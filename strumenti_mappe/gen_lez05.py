import json,re,os,sys
OUT=sys.argv[1]
EXP={'DOP':'denominazione di origine protetta','IGP':'indicazione geografica protetta','STG':'specialità tradizionale garantita'}
def vox(t):
    # testo per la voce: sigle spiegate ogni volta
    def f(m): return m.group(1)+', cioè '+EXP[m.group(2)]
    return re.sub(r'(\S.*?) (DOP|IGP)$',lambda m:m.group(1)+' '+m.group(2)+', cioè '+EXP[m.group(2)],t)
def card(id,x,y,w,col,tit,righe,ordine,padre,da,a,voce=None,l=0,bus=None):
    rr=[(r if isinstance(r,tuple) else (r,l)) for r in righe]
    b=dict(id=id,x=x,y=y,w=w,col=col,titolo=tit,righe=[{"t":t,"l":ll} for t,ll in rr],padre=padre,da=da,a=a,ordine=ordine)
    if bus: b['bus']=bus
    b['voce']=voce if voce else (tit+'. '+'; '.join(vox(t) for t,ll in rr)+'.')
    return b
M={}
def C(titolo,voce):  # centro
    return dict(id='c',x=0,y=0,w=0,col='pesca',titolo=titolo,righe=[],padre=None,ordine=0,voce=voce)

TOP=dict(corpo_titolo=42,larg_titolo=1400,carattere=34)
def mk(tit,centro,cx,cy,cw,top,bot,busT,busB):
    d=dict(titolo_mappa=tit,**TOP,box=[])
    c=C(centro,centro+'.');c.update(x=cx,y=cy,w=cw);bx=[c];o=1
    for (id,nome,righe,col,pos,*ex) in top:
        bx.append(card(id,*pos[:3],col,nome,righe,o,'c','su','giu',bus=busT,**(ex[0] if ex else {})));o+=1
    for (id,nome,righe,col,pos,*ex) in bot:
        bx.append(card(id,*pos[:3],col,nome,righe,o,'c','giu','su',bus=busB,**(ex[0] if ex else {})));o+=1
    d['box']=bx;return d
M={}
M[1]=mk("Che cosa sono il Made in Italy, la valorizzazione e le certificazioni?","Made in Italy, valorizzazione e certificazioni",560,470,800,
 [('is',"Italian sounding",[("Fenomeno che imita i prodotti italiani usando nomi e immagini che richiamano l'Italia. I prodotti più colpiti sono parmigiano, mozzarella e prosciutto.",-2)],'paglierino',(40,100,820)),
  ('ue',"Certificazioni UE",["DOP","IGP","STG"],'paglierino',(1000,100,500),
   dict(voce="Certificazioni UE, cioè dell'Unione Europea: DOP, cioè denominazione di origine protetta; IGP, cioè indicazione geografica protetta; STG, cioè specialità tradizionale garantita."))],
 [('mi',"Made in Italy",[("Identità gastronomica non uniforme ma composta da numerose realtà regionali e locali",-2)],'paglierino',(30,640,470)),
  ('fv',"Fattori della varietà",["Storici e politici → influenze etrusche, greche, romane, arabe, normanne, spagnole e asburgiche.","Geografici → montagne, colline, pianure e coste.","Climatici → Nord con cucina più sostanziosa, Sud con preparazioni più leggere."],'menta',(530,640,800),
   dict(voce="Fattori della varietà. Storici e politici: influenze etrusche, greche, romane, arabe, normanne, spagnole e asburgiche. Geografici: montagne, colline, pianure e coste. Climatici: Nord con cucina più sostanziosa, Sud con preparazioni più leggere.")),
  ('tu',"Tutela e riconoscimenti",[("Art. 9 della Costituzione.",-2),("Patrimoni UNESCO:",-2),"Dieta Mediterranea","Arte dei pizzaiuoli napoletani","Colline del Prosecco"],'lilla',(1360,640,530),
   dict(voce="Tutela e riconoscimenti. Articolo nove della Costituzione. Patrimoni UNESCO: Dieta Mediterranea; Arte dei pizzaiuoli napoletani; Colline del Prosecco."))],
 450,610)
M[2]=mk("Quali sono i prodotti e i piatti del Nord Italia occidentale?","Nord Italia occidentale",560,500,600,
 [('tr',"Trentino-Alto Adige",["Speck","Canederli","Spätzle","Goulash","Strudel","Krapfen"],'menta',(160,100,520)),
  ('li',"Liguria",["Basilico di Prà DOP","Pesto","Trofie e trenette","Focaccia di Recco IGP","Ciuppin e buridda"],'menta',(1000,100,500))],
 [('va',"Valle d'Aosta",["Fontina DOP","Lardo d'Arnad DOP","Jambon de Bosses DOP","Fonduta e polenta","Selvaggina e civet"],'menta',(30,650,600)),
  ('pi',"Piemonte",["Tartufo bianco","Castelmagno","Robiola di Roccaverano","Agnolotti","Vitello tonnato","Brasato al Barolo","Bagna caoda"],'menta',(690,650,520)),
  ('lo',"Lombardia",["Gorgonzola","Taleggio","Grana Padano","Risotto alla milanese","Pizzoccheri","Panettone","Torrone di Cremona"],'menta',(1270,650,560))],
 480,620)
M[3]=mk("Quali sono i prodotti e i piatti del Nord Italia orientale?","Nord Italia orientale",560,200,800,[],
 [('ve',"Veneto",["Asiago","Monte Veronese","Radicchio rosso","Baccalà alla vicentina","Pandoro","Tiramisù"],'menta',(40,460,560)),
  ('fr',"Friuli-Venezia Giulia",["Montasio DOP","Prosciutto di San Daniele DOP","Pitina IGP","Frico","Cjarsons","Gubana","Presnitz"],'menta',(660,460,620)),
  ('em',"Emilia-Romagna",["Tortellini","Lasagne","Tagliatelle","Parmigiano Reggiano","Prosciutto di Parma","Mortadella di Bologna","Aceto Balsamico Tradizionale","Piadina romagnola IGP"],'menta',(1320,460,560))],
 None,370)
M[4]=mk("Quali sono i prodotti e i piatti del Centro Italia?","Centro Italia",560,500,600,
 [('ab',"Abruzzo e Molise",["Arrosticini","Maccheroni alla chitarra","Pecora alla cottora","Brodetto alla termolese","Cavatelli","Confetti di Sulmona"],'menta',(60,100,620)),
  ('la',"Lazio",["Carbonara","Amatriciana","Carciofo romanesco IGP","Abbacchio romano IGP","Coda alla vaccinara"],'menta',(900,100,620))],
 [('to',"Toscana",["Bistecca alla fiorentina","Cacciucco","Lardo di Colonnata IGP","Cantucci","Panforte"],'menta',(30,650,560)),
  ('um',"Umbria",["Tartufo nero di Norcia","Prosciutto di Norcia IGP","Lenticchia di Castelluccio IGP","Umbrichelli","Porchetta"],'menta',(620,650,590)),
  ('ma',"Marche",["Olive ascolane","Vincisgrassi","Ciauscolo IGP","Casciotta d'Urbino DOP","Maccheroncini di Campofilone IGP"],'menta',(1240,650,650))],
 480,620)
M[5]=mk("Quali sono i prodotti e i piatti del Sud Italia e delle isole?","Sud Italia e isole",690,600,520,
 [('sa',"Sardegna",["Pane carasau","Pecorino sardo","Bottarga","Porceddu","Culurgiones IGP","Sebadas"],'menta',(40,90,520)),
  ('si',"Sicilia",["Pistacchio di Bronte DOP","Pomodoro di Pachino IGP","Arancini","Pasta alla Norma","Cannoli","Cassata","Cioccolato di Modica IGP"],'menta',(620,90,640)),
  ('ca',"Calabria",["'Nduja","Cipolla di Tropea IGP","Pecorino del Monte Poro DOP","Pasta cu' muddica","Torrone di Bagnara IGP"],'menta',(1310,245,590))],
 [('cm',"Campania",["Pizza napoletana","Mozzarella di bufala","Pasta di Gragnano IGP","Pomodoro San Marzano DOP","Pastiera napoletana"],'menta',(30,715,630)),
  ('pu',"Puglia",["Orecchiette","Cime di rapa","Pane di Altamura DOP","Taralli","Friselle","Pasticciotto leccese"],'menta',(690,715,520)),
  ('ba',"Basilicata",["Peperoni cruschi di Senise IGP","Lucanica di Picerno","Fagioli di Sarconi IGP","Ferretti","Lagane con ceci"],'menta',(1240,715,640))],
 570,680)
for n,d in M.items():
    json.dump(d,open(os.path.join(OUT,f'mappa{n}.json'),'w'),ensure_ascii=False,indent=1)
