from lez4 import *
import json,sys
def tutto():
    sigla_iniziale();cover_anim();intro()
    # --- 1
    titolo_scena(1)
    prof('T1a',[(177.13,'S2a'),(256.5,'S2b'),(409.0,'S3a'),(436.2,'S3b')],
      [(225.93,'S2a',0),(241.19,'S2a',1),(256.82,'S2b',0),(260.9,'S2b',1),(413.53,'S3a',0),(430.61,'S3a',1),(436.45,'S3b',0),(443.4,'S3b',1)])
    approf(1,'Dal paesaggio all’ospedale',[('1808','Humboldt parla di un’intima e misteriosa connessione tra natura e vita interiore dell’uomo',1),('Novecento','Nasce la psicologia ambientale, con radici nella Gestalt e nel cognitivismo',3),('1958','Proshansky e Ittelson: i primi studi sugli spazi ospedalieri e i pazienti',4),('Il messaggio','Lo spazio, naturale o costruito, genera una risposta nella nostra psiche',5)])
    prof('T1b',[(452.55,'S3b')],[])
    mappa('MAP1');pillola(1);quiz(1)
    # --- 2
    titolo_scena(2)
    prof('T2a',[(615.24,'S4a'),(637.0,'S4b')],[(622.0,'S4a',1),(637.5,'S4b',0)])
    prof('T2b',[(936.55,'S4a'),(959.3,'S4b')],[(936.55,'S4a',0),(953.53,'S4a',1),(959.78,'S4b',0),(969.51,'S4b',1)])
    approf(2,'Dal necessario al superfluo',[('Novecento','La società dei consumi si afferma nei paesi occidentali',1),('Fattori','Crescita economica, urbanizzazione, produttività industriale (produzione in serie)',3),('Anni 50–60','Boom economico: crescono i redditi',4),('Superfluo','Le campagne pubblicitarie spingono ad acquistare beni non strettamente necessari',5)])
    pillola(2);quiz(2)
    # --- 3
    titolo_scena(3)
    prof('T3a',[(666.5,'S5a'),(696.0,'S5b')],[(680.0,'S5a',0),(696.5,'S5b',0),(722.5,'S5b',1)],notes=[(750.66,764.5,'GDPR = regolamento europeo sulla protezione dei dati personali')])
    approf(3,'Da Carosello agli spot',[('Anni Trenta','Stati Uniti: la pubblicità decolla dopo la crisi del 1929',1),('Spot','Brevi messaggi di pochi secondi che interrompono i programmi',2),('Europa','Televisione pubblica, gestita dallo Stato',3),('3 gennaio 1954','La Rai (Radiotelevisione italiana) comincia a trasmettere',4),('1957–1977','Carosello: spettacolo e comunicazione commerciale',5)])
    prof('T3b',[(982.41,'S5a'),(1004.3,'S5b'),(1056.9,'S6a'),(1075.2,'S6b')],
      [(989.72,'S5a',0),(997.97,'S5a',1),(1004.66,'S5b',0),(1019.93,'S5b',1),(1057.25,'S6a',0),(1069.97,'S6a',1),(1075.48,'S6b',0),(1081.65,'S6b',1)])
    pillola(3);quiz(3)
    # --- 4
    titolo_scena(4)
    prof('T4a',[(765.57,'S7a'),(839.0,'S7b')],[(779.72,'S7a',0),(793.0,'S7a',1),(839.0,'S7b',0),(852.0,'S7b',1)])
    approf(4,'Dal gettare al riutilizzare',[('Modello lineare','Estrarre dalla terra, produrre, utilizzare, gettare',1),('Il problema','Risorse finite e rifiuti: le isole di plastica, come il Pacific Trash Vortex',2),('1987','Sviluppo sostenibile (rapporto Brundtland): bisogni attuali senza compromettere le generazioni future',3),('Quattro R','Riduzione · riutilizzo · riciclo · recupero',4)])
    prof('T4b',[(1088.84,'S7a'),(1111.4,'S7b')],[(1091.97,'S7a',0),(1105.78,'S7a',1),(1111.69,'S7b',0),(1117.0,'S7b',1)])
    prof('T4c',[(1134.09,'S7b')],[])
    pillola(4);quiz(4)
    # --- fine
    glossario()
    for n in range(1,5):ripasso_fin(n)
    mappa('MAPF');verifica();sigla_finale();compiti()
if __name__=='__main__':
    tutto()
    json.dump({'tl':TL,'scene':SCENE},open(B+'/piano.json','w'),indent=1)
    print('TOT',round(T[0],1),'s')
