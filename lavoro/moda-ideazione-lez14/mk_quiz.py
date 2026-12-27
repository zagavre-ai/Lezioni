import json,openpyxl,shutil
def q(p,a,w,ref):return dict(p=p,a=a,w=w,ref=ref)
Q={}
Q['Q1']=("Quiz 1 · Contesto storico e nascita della moda",[
 q("Da quale parola latina deriva «moda» e che cosa significa?","Da modus: misura e regola",["Da mos: il carattere","Da vestis: l'abito","Da regula: la cucitura"],"Moda viene dal latino modus: misura e regola."),
 q("Quale scoperta del 1492 sposta le rotte commerciali dal Mediterraneo all'Atlantico?","La scoperta dell'America",["La caduta di Costantinopoli","L'invenzione della stampa","Il Concilio di Trento"],"La scoperta dell'America sposta le rotte commerciali."),
 q("Quando avviene il Sacco di Roma e a opera di chi?","Nel 1527, a opera dei Lanzichenecchi di Carlo V",["Nel 1492, a opera dei Turchi","Nel 1545, a opera dei Francesi","Nel 1600, a opera degli Spagnoli di Filippo II"],"Il Sacco di Roma è del 1527, a opera dei Lanzichenecchi sotto Carlo V."),
 q("Da quale Rinascimento a quale stile passa l'Italia nel Cinquecento?","Dal Rinascimento classico al Manierismo",["Dal Gotico al Barocco","Dal Manierismo al Rinascimento classico","Dal Barocco al Neoclassicismo"],"L'Italia passa dal Rinascimento classico al Manierismo."),
 q("Quale influenza porta tessuti pesanti, colore nero, stecche e imbottiture?","L'influenza spagnola",["L'influenza greca","L'influenza orientale","L'influenza inglese"],"Tessuti pesanti, nero, stecche e imbottiture: influenza spagnola.")])
Q['Q2']=("Quiz 2 · Abbigliamento maschile",[
 q("Che cos'è il giuppone, o farsetto?","Una giacca corta in vita, imbottita, a petto d'anitra",["Una veste lunga fino ai piedi","Un mantello a ruota","Un copricapo di velluto"],"Il giuppone è una giacca corta in vita, imbottita."),
 q("Come si chiamano le arricciature della camicia al collo e ai polsi?","Lattughe",["Gorgiere a ruota","Alamari","Baragoni"],"Le arricciature della camicia formano le lattughe."),
 q("Che cosa rivelano i tagli verticali delle braghesse?","La fodera interna",["La camicia di lino","Le calze in maglia","Il busto"],"I tagli verticali rivelano la fodera interna."),
 q("Quale di queste è una sopravveste maschile per uscire?","Il tabarro",["La faldiglia","Le pianelle","La sottana"],"Robone, lucco, tabarro e cappa sono sopravvesti."),
 q("Com'è il lucco?","Una veste sobria e lunga fino ai piedi, del cittadino fiorentino",["Un mantello corto con cappuccio","Una giacca corta imbottita","Un copricapo piatto"],"Il lucco è una veste sobria lunga fino ai piedi.")])
Q['Q3']=("Quiz 3 · Abbigliamento femminile",[
 q("Quali sono i vestiti «per di sotto» femminili?","La camicia di lino e la sottana, o gonnella",["La soprana e la zimarra","La faldiglia e il busto","Le pianelle e il mantello"],"Per di sotto: camicia di lino e sottana o gonnella."),
 q("Che cosa fa il busto?","Appiattisce il petto e allunga la vita",["Allarga la gonna a campana","Alza la statura","Copre le spalle"],"Il busto appiattisce il petto e allunga la vita."),
 q("Che cos'è la faldiglia, o verducato?","La struttura che allarga la gonna a campana",["Una camicia di lino","Una calzatura con zeppa","Un velo sulla spalla"],"La faldiglia allarga la gonna a campana."),
 q("Come si chiamano anche le pianelle?","Calcagnini",["Lattughe","Baragoni","Alamari"],"Pianelle, o calcagnini."),
 q("Quanto potevano essere alte le zeppe delle pianelle, secondo la professoressa?","Fino a cinquanta o sessanta centimetri",["Fino a dieci centimetri","Fino a venti centimetri","Fino a due metri"],"Zeppe fino a cinquanta o sessanta centimetri.")])
Q['Q4']=("Quiz 4 · L'abbigliamento maschile nei dipinti",[
 q("Che età ha il nobiluomo bergamasco del ritratto?","Ventiquattro anni",["Quattordici anni","Quarantadue anni","Sessant'anni"],"Il nobiluomo bergamasco ha ventiquattro anni."),
 q("Di che colore è il suo completo?","Rosa, con ricami argentei",["Nero, senza ricami","Verde con ricami d'oro","Rosso con perle"],"Completo rosa con ricami argentei."),
 q("Quale influenza mostra il completo ricamato?","Quella spagnola",["Quella tedesca","Quella araba","Quella greca"],"Completo rosa con ricami argentei: influenza spagnola."),
 q("Come si chiudono i farsetti dipinti?","Con una fila di bottoni",["Con lacci sul retro","Con una cintura di cuoio","Con alamari d'oro"],"Il farsetto si chiude con una fila di bottoni."),
 q("Quali sono le sopravvesti dipinte nel ritratto?","Robone, zimarra, tabarro e mantello a ruota",["Solo le pianelle","Il busto e la faldiglia","Soltanto la berretta"],"Robone, zimarra, tabarro e mantello a ruota.")])
Q['Q5']=("Quiz 5 · Dettagli femminili nell'arte",[
 q("Quale motivo decora l'abito di seta di Eleonora di Toledo?","La melagrana",["La rosa","Il giglio","La conchiglia"],"Abito di seta con motivo a melagrana."),
 q("Come sono chiamate anche le lattughe?","Ninfe",["Gorgiere","Brodoni","Calcagnini"],"Le lattughe sono dette anche ninfe."),
 q("Come sono detti anche i baragoni?","Brodoni",["Lattughe","Alamari","Verducati"],"I baragoni, o brodoni, cambiano forma nel secolo."),
 q("Che cosa è la zimarra?","La sopravveste più celebre del tardo Cinquecento",["Un tipo di scarpa","Una camicia sottile","Un cerchio per la gonna"],"La zimarra è la sopravveste più celebre del tardo Cinquecento."),
 q("Che cosa mostrano le maniche a sbuffo e le maniche larghe?","Lo sviluppo orizzontale della figura",["Lo sviluppo verticale della figura","L'austerità del Concilio","La povertà della corte"],"Maniche a sbuffo e larghe: sviluppo orizzontale della figura.")])
Q['Q6']=("Quiz 6 · Dalla storia alla moda di oggi",[
 q("Che cosa ispirano ancora oggi i volumi storici delle maniche?","I designer di oggi",["Solo i musei","Solo i sarti di corte","Nessuno"],"I volumi storici delle maniche ispirano i designer di oggi."),
 q("Quali maniche tornano nell'alta moda?","Maniche a prosciutto e tagli a sbuffo",["Maniche corte lisce","Maniche a pipistrello","Maniche senza cuciture"],"Maniche a prosciutto e tagli a sbuffo."),
 q("In quali anni sono citate le collezioni di alta moda?","Duemiladue e duemilaquattro",["Millenovecento e millenovecentodieci","Duemilaventi e duemilaventidue","Milleseicento e milleseicentodue"],"Alta moda del 2002 e del 2004."),
 q("Quanti bozzetti sono mostrati nella lezione?","Due",["Uno","Quattro","Sei"],"Due bozzetti."),
 q("Che cosa ha il bozzetto di gonna a palloncino?","Tagli verticali e volant rossi",["Pizzo bianco","Strascico lungo","Ricami d'oro"],"Gonna a palloncino, tagli verticali, volant rossi.")])
out={k:dict(title=t,items=i) for k,(t,i) in Q.items()}
json.dump(out,open('quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
ws=openpyxl.load_workbook('/tmp/w/L/Lezione 14/Lezione 14 - Il _500 italiano.xlsx').active
it=[]
for r in ws.iter_rows(min_row=2,values_only=True):
    if r[0]: it.append(dict(p=r[0],a=r[1],w=[x for x in r[2:7] if x]))
json.dump(dict(title="Verifica di sbarramento · Il ’500 italiano",soglia=0.8,items=it),open('verifica_finale.json','w'),ensure_ascii=False,indent=1)
import pdfminer
