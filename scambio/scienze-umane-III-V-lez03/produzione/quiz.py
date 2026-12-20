import json
def q(p,a,w,ref): return dict(p=p,a=a,w=w,ref=ref)
Q={
"Q1":dict(title="Quiz 1 · L'economia di acquisizione",items=[
 q("Che cosa si intende per economia di acquisizione?","Una forma di economia basata sul prelievo diretto di ciò che offre la natura",["Un'economia basata sulla produzione agricola","Un'economia basata sullo scambio di moneta","Un sistema di produzione di fabbrica"],"L'economia di acquisizione è una strategia in cui le popolazioni traggono sostentamento direttamente dalla natura, senza tecniche produttive."),
 q("Quale pratica dell'economia di acquisizione è la più antica?","La raccolta",["La caccia","La pesca","L'allevamento"],"La raccolta rappresenta la pratica più antica in assoluto."),
 q("A chi era affidata quasi esclusivamente la raccolta?","Alle donne",["Agli uomini cacciatori","Ai soli anziani","Ai guerrieri"],"La raccolta era un compito riservato alle donne."),
 q("Quali sono i due momenti fondamentali della caccia?","La cattura e l'uccisione",["La semina e il raccolto","La domesticazione e l'allevamento","La conservazione e la vendita"],"Si distinguono due momenti: la cattura dell'animale e l'uccisione."),
 q("Che cosa ha permesso di pescare in acque aperte e profonde?","L'introduzione di fiocina, reti e imbarcazioni",["La domesticazione dei pesci","L'uso dell'aratro","La catena di montaggio"],"L'introduzione della fiocina, delle reti e delle imbarcazioni ha permesso di spingersi in acque aperte e profonde.")]),
"Q2":dict(title="Quiz 2 · L'allevamento",items=[
 q("Che cosa ha determinato il passaggio verso l'allevamento?","Una mutazione genetica che ha reso più docili alcune specie animali",["L'invenzione della macchina a vapore","La scoperta dell'elettricità","La fine delle stagioni secche"],"Il passaggio verso l'allevamento è stato determinato da una mutazione genetica."),
 q("Che cos'è la transumanza?","Lo spostamento stagionale del bestiame alla ricerca di pascoli",["La rotazione triennale dei campi","L'allevamento in stalle meccanizzate","La divisione della carne dopo la caccia"],"Le società pastorali si spostano lungo rotte stagionali: la transumanza."),
 q("Quali sono i due modelli di allevamento indicati dal docente?","Stanziale e pastorale",["Industriale e artigianale","Acquisitivo e produttivo","Biologico e verticale"],"Si distinguono il modello stanziale e quello pastorale."),
 q("Per le società pastorali il bestiame è…","La principale fonte di sostentamento e il simbolo supremo di prestigio sociale",["Un bene senza valore sociale","Solo una fonte di forza lavoro","Un simbolo di debolezza"],"Il bestiame è la principale fonte di sostentamento ma anche il simbolo supremo di prestigio sociale."),
 q("Come sono, in generale, le società pastorali?","Patriarcali e prive di un'autorità centrale",["Egualitarie e governate da uno Stato","Matriarcali e sedentarie","Industriali e centralizzate"],"Sono società fortemente patriarcali, prive di una stratificazione centralizzata.")]),
"Q3":dict(title="Quiz 3 · L'agricoltura",items=[
 q("Quanti anni fa circa è avvenuta la rivoluzione neolitica?","Circa diecimila anni fa",["Circa mille anni fa","Circa centomila anni fa","Circa quattro milioni di anni fa"],"Circa 10.000 anni fa l'umanità ha vissuto la rivoluzione neolitica."),
 q("Qual è la culla della trasformazione agricola?","La Mezzaluna fertile",["La foresta equatoriale","I ghiacci del polo nord","La savana africana"],"La culla di questa trasformazione è stata la Mezzaluna fertile."),
 q("Quale conseguenza ebbe la sedentarietà?","La nascita dei primi villaggi e un forte aumento della popolazione",["La scomparsa dell'agricoltura","Il ritorno alla raccolta","La fine della divisione del lavoro"],"La sedentarietà favorì una crescita demografica senza precedenti."),
 q("Che cosa ha permesso la nascita di artigiani, guerrieri, sacerdoti e re?","La produzione di eccedenze alimentari",["La caccia di gruppo","La pesca in acque profonde","L'uso della fiocina"],"L'accumulo di surplus alimentare ha permesso la nascita di nuove figure sociali."),
 q("Quali innovazioni si diffondono nel medioevo?","L'aratro pesante e la rotazione triennale dei campi",["Il motore a vapore e i fertilizzanti","Il mais e la patata","L'agricoltura verticale"],"Nel medioevo si diffondono l'aratro pesante e la rotazione triennale.")]),
"Q4":dict(title="Quiz 4 · La produzione industriale",items=[
 q("Quale invenzione caratterizza la prima rivoluzione industriale?","La macchina a vapore",["L'elettricità","L'informatica","La stampa tridimensionale"],"La prima rivoluzione industriale è introdotta dalla macchina a vapore."),
 q("Quale rivoluzione industriale è caratterizzata da elettricità, petrolio e catena di montaggio?","La seconda",["La prima","La terza","La quarta"],"Nella seconda rivoluzione industriale domina l'elettricità, con il petrolio e la catena di montaggio."),
 q("Che cosa caratterizza la quarta rivoluzione industriale?","Digitalizzazione, big data, intelligenza artificiale e robotica",["Macchina a vapore e carbone","Motore a scoppio e petrolio","Fiocina, reti e imbarcazioni"],"La quarta rivoluzione è focalizzata sulla digitalizzazione pervasiva e sull'analisi dei big data."),
 q("Quale rapporto, nel 1987, ha introdotto il concetto di sviluppo sostenibile?","Il rapporto Brundtland",["Il rapporto Childe","Il rapporto Radcliffe-Brown","Il rapporto Mezzaluna"],"Nel 1987 il rapporto Brundtland ha introdotto il concetto di sviluppo sostenibile."),
 q("Su quali principi si basa l'economia circolare?","Riciclo, riutilizzo e rigenerazione dei materiali",["Produci, usa e getta","Aumento dell'estrazione di materie prime","Acquisto continuo di nuovi capi"],"L'economia circolare si basa su riciclo, riutilizzo e rigenerazione dei materiali.")]),
}
json.dump(Q,open('/home/user/lav/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
# verifica dal test Excel del docente
import openpyxl
ws=openpyxl.load_workbook('/home/user/lav/mat/DOMANDE LEZIONE 3.xlsx').active
V=[dict(p=r[0],a=r[1],w=[x for x in r[2:5]]) for r in list(ws.iter_rows(values_only=True))[1:] if r[0]]
json.dump({"titolo":"Verifica di sbarramento · Strategie di adattamento all'ambiente","soglia":0.8,"items":V},open('/home/user/lav/verifica.json','w'),ensure_ascii=False,indent=1)
print(len(V),'domande verifica')
