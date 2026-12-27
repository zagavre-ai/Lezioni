# -*- coding: utf-8 -*-
# Quiz scritti solo con il materiale della prof (da approvare dalla master)
def q(p,a,w,ref): return dict(p=p,a=a,w=w,ref=ref)
QUIZ={
'Q1':("Quiz 1 · Acque, bibite e succhi",[
 q("Come si chiama un’acqua con residuo fisso inferiore a 50 mg/l?","Minimamente mineralizzata",["Oligominerale","Minerale","Ricca di sali minerali"],"Le acque minimamente mineralizzate hanno un residuo fisso inferiore a 50 mg/l."),
 q("Quale trattamento è consentito per le acque minerali naturali?","L’aggiunta di anidride carbonica per renderle frizzanti",["La filtrazione e la potabilizzazione","Un trattamento chimico che altera la composizione","L’aggiunta di zuccheri e aromi"],"È vietato qualsiasi trattamento di potabilizzazione o chimico, con l’unica eccezione dell’anidride carbonica."),
 q("Quali acque minerali sono sconsigliate agli ipertesi?","Le acque sodiche, con sodio superiore a 200 mg/l",["Le acque bicarbonate","Le acque calciche","Le acque magnesiache"],"Le acque sodiche (sodio superiore a 200 mg/l) sono sconsigliate agli ipertesi."),
 q("Quanto succo deve contenere almeno una bibita a base di frutta a succo, come aranciata o limonata?","Almeno il 12%",["Almeno il 50%","Almeno il 25%","Il 100%"],"Le bibite a base di frutta a succo hanno almeno il 12% di succo."),
 q("Che cos’è il nettare di frutta?","Una miscela di succo o purè di frutta con acqua e zuccheri",["Frutta al 100%, senza zuccheri o acqua aggiunti","Un succo ottenuto eliminando parte dell’acqua","Una polvere ottenuta eliminando quasi tutta l’acqua"],"Il nettare di frutta è una miscela di succo o purè di frutta con acqua e zuccheri.")]),
'Q2':("Quiz 2 · Caffè, tè e cacao",[
 q("Quale specie di caffè è la più pregiata e rappresenta circa i 3/4 della produzione mondiale?","Coffea arabica",["Coffea robusta o canephora","Coffea liberica","Coffea excelsa"],"La Coffea arabica è la specie più pregiata, circa i 3/4 della produzione mondiale."),
 q("A quale temperatura avviene la torrefazione del caffè?","Tra 200°C e 220°C",["Tra 60°C e 100°C","Tra 120°C e 140°C","A 85°C"],"La torrefazione avviene a 200°C - 220°C in cilindri rotanti."),
 q("Che cosa distingue il tè verde dal tè nero?","Il tè verde non subisce ossidazione, il tè nero ha un’ossidazione completa",["Il tè verde è semifermentato, il tè nero no","Il tè verde ha sempre più caffeina","Il tè nero non subisce ossidazione"],"Tè verde: foglie non ossidate. Tè nero: ossidazione completa."),
 q("Quale polifenolo è caratteristico del tè verde?","L’epigallocatechina gallato (EGCG)",["La teobromina","L’azulene","La trigonellina"],"Il tè verde è ricco del polifenolo epigallocatechina gallato (EGCG)."),
 q("Quale alcaloide stimolante contiene il cacao?","La teobromina",["L’azulene","Il bisabololo","L’EGCG"],"Il cacao è una bevanda nervina per la presenza dell’alcaloide teobromina.")]),
'Q3':("Quiz 3 · Dall’uva al vino",[
 q("Come si chiama l’infiorescenza della vite?","Il grappolo d’uva",["L’acino","Il raspo","La pruina"],"L’infiorescenza della vite è il grappolo d’uva, costituito da raspo e acini."),
 q("Che cosa indica l’indice di maturazione (IM)?","Il rapporto tra la percentuale di zuccheri e quella di acidi",["La quantità di tannini della buccia","Il numero di acini del grappolo","La percentuale di acqua del mosto"],"L’indice di maturazione è il rapporto tra la percentuale di zuccheri e quella di acidi."),
 q("Che cosa avviene nella fermentazione alcolica?","Gli zuccheri diventano alcol etilico e anidride carbonica grazie ai lieviti",["L’acido malico diventa acido lattico","Le bucce vengono separate dal mosto","Si aggiunge anidride solforosa"],"La fermentazione alcolica trasforma gli zuccheri in alcol etilico e anidride carbonica grazie ai lieviti."),
 q("Che cosa distingue la vinificazione in bianco da quella in rosso?","Le bucce vengono rimosse subito dopo la pigiatura",["Il mosto fermenta a contatto con le bucce","La macerazione delle bucce è brevissima","I grappoli interi fermentano in atmosfera di CO2"],"Nella vinificazione in bianco le bucce vengono rimosse subito dopo la pigiatura."),
 q("Per quale vino si usa la macerazione carbonica?","Il vino Novello",["Il Barolo riserva","Il Marsala","Il Vermut"],"La macerazione carbonica è usata per il vino Novello.")]),
'Q4':("Quiz 4 · Il vino: qualità, alterazioni e salute",[
 q("Come si chiamano le alterazioni profonde del vino, spesso irreversibili, causate da microrganismi?","Malattie",["Difetti","Casse","Bouquet"],"Le malattie sono alterazioni profonde provocate da microrganismi come batteri e lieviti."),
 q("Quale malattia aerobica forma un sottile velo bianco sulla superficie del vino?","La fioretta",["Il girato","L’amaro","Il filante"],"La fioretta è causata da lieviti che formano un sottile velo bianco superficiale."),
 q("Per quanti anni un vino deve essere riconosciuto IGT (IGP) prima di richiedere il passaggio a DOC?","Almeno 5 anni",["Almeno 2 anni","Almeno 10 anni","Almeno 15 anni"],"Un vino deve essere IGT (IGP) da almeno 5 anni prima di poter richiedere il passaggio a DOC."),
 q("Quante chilocalorie (kcal) fornisce un grammo di alcol etilico?","7 kcal",["4 kcal","9 kcal","Nessuna kcal"],"L’alcol etilico vale 7 kcal per ogni grammo: sono calorie vuote."),
 q("Qual è il limite di alcolemia consentito per guidare?","0,5 g/l, ma 0 per i neopatentati nei primi tre anni e per i minori di 21 anni",["0,8 g/l per tutti","1 g/l per tutti","Non esiste un limite"],"Il limite è di 0,5 g/l; per neopatentati e minori di 21 anni è 0.")]),
'Q5':("Quiz 5 · La birra",[
 q("Quali sono le materie prime essenziali per produrre la birra?","Orzo, acqua, luppolo e lievito",["Uva, acqua, zucchero e lievito","Orzo, latte, luppolo e sale","Segale, acqua, ginepro e lievito"],"Le materie prime essenziali sono l’orzo, l’acqua, il luppolo e il lievito."),
 q("Che cosa si ottiene con il maltaggio?","Il malto, dai chicchi d’orzo macerati e fatti germinare",["Il mosto filtrato, da cui restano le trebbie","L’aroma amaro, con le infiorescenze del luppolo","La birra confezionata e pastorizzata"],"Nel maltaggio i chicchi d’orzo vengono fatti macerare in acqua e germinare."),
 q("Quale fermentazione produce le birre di tipo Lager?","La fermentazione bassa, a circa 5°C",["La fermentazione alta, a 15-20°C","La fermentazione spontanea","Nessuna fermentazione"],"La fermentazione bassa, a circa 5°C, produce le birre di tipo Lager."),
 q("Che cosa misura il grado Plato?","La densità di zuccheri nel mosto prima della fermentazione",["Il contenuto di alcol finale","Il tempo di fermentazione","La quantità di luppolo"],"Il grado Plato misura la densità di zuccheri nel mosto prima della fermentazione."),
 q("Quale birra ha un grado Plato maggiore di 14,5?","La birra doppio malto",["La birra speciale","La birra light","La birra analcolica"],"Birra doppio malto: grado Plato maggiore a 14,5; alcol maggiore a 3,5%.")]),
'Q6':("Quiz 6 · I superalcolici",[
 q("Quale frazione del distillato contiene sostanze volatili sgradevoli o tossiche, come l’alcol metilico?","La testa",["Il cuore","La coda","Il mosto"],"La testa contiene sostanze volatili sgradevoli o tossiche come l’alcol metilico."),
 q("Da quali materie prime si ottiene la Grappa?","Dalle vinacce",["Dalla canna da zucchero","Dall’agave blu","Dalle mele"],"La Grappa è ottenuta esclusivamente da vinacce italiane."),
 q("Quali tecniche si usano per estrarre gli aromi nei liquori?","Macerazione, infusione e distillazione",["Maltaggio, ammostamento e luppolamento","Pigiatura, sgrondatura e solfitazione","Vendemmia, fermentazione e invecchiamento"],"Le tre tecniche sono macerazione, infusione e distillazione."),
 q("Quale gradazione hanno gli amari forti o amarissimi?","Superiore a 40°",["Tra 30° e 36°","Tra 16° e 31°","Inferiore a 16°"],"Amari forti o amarissimi: gradazione superiore a 40°."),
 q("Che cosa usa la distillazione continua?","Colonne di distillazione, per una produzione industriale ininterrotta",["Un alambicco a caldaia, per produzioni artigianali","Solo botti di legno","Autoclavi a tenuta stagna"],"La distillazione continua utilizza colonne di distillazione per una produzione industriale ininterrotta.")]),
}
import openpyxl
def verifica():
    wb=openpyxl.load_workbook('/tmp/claude-0/s/518906046507/scratchpad/mat/Lezione 9/Lezione 9 - Bevande.xlsx'); ws=wb.active
    out=[]
    for r in list(ws.iter_rows(values_only=True))[1:]:
        if not r or not r[0]: continue
        p=' '.join(str(r[0]).split()); a=str(r[1]).strip(); w=[str(x).strip() for x in r[2:] if x]
        out.append(dict(p=p,a=a,w=w[:3],ref=''))
    return out
COMPITI_TITOLO="Bevande"
