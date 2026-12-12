# -*- coding: utf-8 -*-
import json, contenuti as c
Q={}
def it(p,a,w,ref): return {"p":p,"a":a,"w":w,"ref":ref}
Q["Q1"]={"title":"Quiz 1 · "+c.ARG[0],"items":[
 it("Di quale origine è la lana e quale costituzione ha?","Origine animale, costituzione proteica",["Origine vegetale, costituzione cellulosica","Origine sintetica, costituzione proteica","Origine animale, costituzione cellulosica"],"La lana è una fibra tessile di origine animale e a costituzione proteica."),
 it("Quali sono le due tipologie di pelo che compongono il vello?","Giarra e borra",["Cuticola e cortice","Suint e lanolina","Ortocortice e paracortice"],"Il vello animale è composto da giarra (peli setolosi e rigidi) e borra (fibre sottili, ondulate e morbide)."),
 it("Quali sono i tre strati della sezione trasversale del fusto?","Cuticola, cortice e canale midollare",["Epicuticola, esocuticola ed endocuticola","Giarra, borra e midollo","Punta, stelo e radice"],"La sezione trasversale del fusto rivela tre strati: la cuticola esterna, il cortice intermedio e il canale midollare centrale."),
 it("Quale amminoacido è legato alla presenza di zolfo ed è responsabile dell'odore di corno bruciato?","La cistina",["La lanolina","L'urea","La glicina"],"La presenza di zolfo è legata principalmente alla cistina, responsabile dell'odore caratteristico di corno bruciato durante la combustione."),
 it("Quali sono i legami più deboli tra i legami intercatena?","I legami a idrogeno",["I ponti cistinici","I ponti salini","I legami peptidici"],"I legami a idrogeno sono i più deboli tra i legami intercatena."),
]}
Q["Q2"]={"title":"Quiz 2 · "+c.ARG[1],"items":[
 it("Come si chiama la lana allo stato grezzo, con le sue impurità?","Lana sucida",["Lana lavata","Lana rigenerata","Lana vergine"],"La fibra allo stato grezzo è comunemente definita lana sucida."),
 it("Quale componente delle secrezioni biologiche non si scioglie in acqua?","La lanolina (grasso o cera di lana)",["Il suint","L'urea","I sali potassici"],"Il suint è idrosolubile; la lanolina non si scioglie in acqua ma può essere emulsionata con i tensioattivi."),
 it("Quale proprietà è causata dalla disposizione unidirezionale delle scaglie cuticolari?","La feltrabilità",["La plasticità","L'igroscopicità","La coibenza"],"La feltrabilità è causata dalla disposizione unidirezionale delle scaglie cuticolari."),
 it("Quando la lana si comporta da isolante e accumula cariche elettrostatiche?","Quando è perfettamente secca",["Quando è umida","Quando è trattata con vapore","Quando è sucida"],"Se perfettamente secca, la lana agisce come un isolante, accumulando cariche elettrostatiche."),
 it("Che cosa significa che la lana è anfotera?","Ha sia funzioni acide sia funzioni basiche",["Ha solo funzioni acide","Ha solo funzioni basiche","Non reagisce al pH dell'ambiente"],"La fibra possiede funzioni acide (gruppi carbossilici) e funzioni basiche (gruppi amminici)."),
]}
Q["Q3"]={"title":"Quiz 3 · "+c.ARG[2],"items":[
 it("Come si comportano gli acidi diluiti con la struttura portante della lana?","Non la attaccano",["La sciolgono","La ingialliscono","La carbonizzano"],"Gli acidi diluiti non attaccano la struttura portante della lana."),
 it("Quale sostanza, anche molto diluita, inizia a reagire con la cistina già a 50 °C?","La soda caustica (NaOH)",["L'ammoniaca diluita","L'acqua ossigenata","L'acido acetico"],"La soda caustica (NaOH), anche se molto diluita, inizia a reagire con la cistina già a 50 °C."),
 it("A quale pH va effettuato il candeggio con acqua ossigenata?","pH 7 - 8, seguito da una neutralizzazione acida",["pH 12 - 13","pH 1 - 2","pH 10 - 11"],"Il candeggio deve essere effettuato a pH 7 - 8 e seguito da una neutralizzazione acida."),
 it("Come vanno lavati i capi di lana?","Con detergenti delicati in acqua fredda o tiepida, senza sfregare",["Con detersivi comuni in acqua calda","Con soda caustica diluita","Con acqua calda e forte sfregamento"],"È necessario utilizzare detergenti delicati in acqua fredda o tiepida, evitando sollecitazioni meccaniche come lo sfregamento."),
 it("Quale fenomeno può portare alla combustione spontanea della lana immagazzinata?","L'autoaccensione, per ossidazione dei grassi della lana umida e compressa",["La carbonizzazione","La reazione xantoproteica","La fluorescenza"],"Se la lana compressa è umida e conservata in ambienti non ventilati, i grassi residui si ossidano e sviluppano calore tale da innescare la combustione spontanea."),
]}
Q["Q4"]={"title":"Quiz 4 · "+c.ARG[3],"items":[
 it("Quale trattamento si usa per rigenerare la lana distruggendo i residui cellulosici vegetali?","La carbonizzazione, con acido solforico al 70%",["Il candeggio con acqua ossigenata","La tosatura","Il risciacquo con acqua e aceto"],"La carbonizzazione è un trattamento con acido solforico al 70% che distrugge i residui cellulosici vegetali."),
 it("Quali razze italiane di lana cita la lezione?","Sarda, Gentile di Puglia e Sopravissana",["Merino, Shetland e Incrociata","Alpaca, Vigogna e Cammello","Mohair, Cashmere e Angora"],"In Italia si distinguono razze come la Sarda, la Gentile di Puglia e la Sopravissana."),
 it("Che cosa si definisce lana vergine?","La lana ottenuta esclusivamente per tosatura dell'animale vivo",["La lana ricavata da vecchi indumenti","La lana lavata sommariamente sull'animale","La lana estratta da pelli di animali abbattuti"],"Si definisce lana vergine quella ottenuta esclusivamente per tosatura dell'animale vivo."),
 it("Con quale osservazione comincia l'analisi qualitativa?","L'osservazione microscopica longitudinale",["Il calcolo della percentuale di fibra","La dissoluzione con acido solforico al 75%","La pesata del residuo"],"L'identificazione delle fibre richiede un'accurata analisi qualitativa, che inizia con l'osservazione microscopica longitudinale."),
 it("Quale reagente dissolve fibre cellulosiche, poliammidi e poliuretaniche, lasciando la lana?","L'acido solforico al 75%",["La soda caustica","L'ipoclorito di sodio","Il salicilato di metile"],"L'acido solforico al 75% viene impiegato per dissolvere le fibre cellulosiche, le poliammidi e le poliuretaniche, permettendo di isolare e pesare la lana residua."),
]}
json.dump(Q,open('quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
# verifica di sbarramento da xlsx
import openpyxl
ws=openpyxl.load_workbook('test.xlsx').active
fmt={0.3:'30%',0.1825:'18,25%',0.17:'17%',0.85:'85%',0.5:'50%',0.1:'10%'}
V=[]
for r in list(ws.iter_rows(values_only=True))[1:]:
    if not r[0]: continue
    ch=[fmt.get(x,x) if isinstance(x,float) else x for x in r[1:]]
    V.append({"p":' '.join(str(r[0]).split()),"a":ch[0],"w":ch[1:]})
json.dump({"title":"Verifica finale · Lana","soglia":0.8,"items":V},open('verifica_sbarramento.json','w'),ensure_ascii=False,indent=1)
print(len(V),'domande verifica')
json.dump({"titolo":"Lana","esercizi":[{"testo":"Descrivi l’origine, la struttura morfologica e la composizione chimica della lana, evidenziando il ruolo della cheratina e delle diverse parti che compongono la fibra."},{"testo":"Quali sono le principali proprietà fisiche e meccaniche della lana? Soffermati in particolare su elasticità, igroscopicità, coibenza, feltrabilità e plasticità."},{"testo":"Spiega il comportamento della lana nei confronti dei principali agenti chimici (acidi, basi, ossidanti e solventi) e indica quali accorgimenti devono essere adottati per la sua manutenzione e conservazione."},{"testo":"Come viene classificata commercialmente la lana? Illustra le differenze tra lana vergine e rigenerata e descrivi le principali fibre animali pregiate (cashmere, mohair, alpaca, vigogna, angora, ecc.)."}]},open('compiti.json','w'),ensure_ascii=False,indent=1)
