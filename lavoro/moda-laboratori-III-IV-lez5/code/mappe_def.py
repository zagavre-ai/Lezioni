# definizioni delle 5 mappe della prof (testi identici alle mappe originali)
def P(*a): return [('p',x) for x in a]
M={}
M[1]=dict(q="Che cos'è il ciclo industriale e che cos'è il campionario?",center="CICLO INDUSTRIALE E CAMPIONARIO",cw=900,fs=34,ctop=100,
 cols=[dict(x=40,w=1000,br=[dict(id='a',color='celeste',head='CICLO INDUSTRIALE',body=[('p','Processo che trasforma le materie prime in prodotto finito.'),('p','Fase di analisi'),('b','Studio del mercato'),('b','Analisi delle tendenze'),('b','Analisi delle vendite precedenti'),('p','Fase creativa e operativa'),('b','Progettazione'),('b','Realizzazione campionario'),('b','Industrializzazione per la produzione in serie'),('p','Fase commerciale'),('b','Distribuzione'),('b','Vendita'),('b','Grossisti'),('b','Dettaglio'),('b','E-commerce')])]),
       dict(x=1090,w=790,br=[dict(id='b',color='paglierino',head='CAMPIONARIO',body=[('p','Interpretazione delle idee dello stilista da parte del modellista.'),('p','Tipologie'),('b','Commerciale → promozione e vendita'),('b','Tecnico → supporto alla produzione'),('b','Elettronico → riduce i prototipi fisici'),('b','Fisico → ancora indispensabile per la sua tangibilità')])])],
 order=['a','b'])
M[2]=dict(q="Come si identifica e si codifica il prodotto?",center="IDENTIFICAZIONE E CODIFICA DEL PRODOTTO",cw=1060,fs=38,hs=34,
 cols=[dict(x=40,w=440,br=[dict(id='a',color='celeste',head='METODI DI CODIFICA DEI MODELLI',body=[('p','Piccole aziende'),('b','Nome del modello'),('b','Fiori'),('b','Piante'),('b','Persone'),('p','Industria'),('b','Codice numerico o alfanumerico')])]),
       dict(x=510,w=440,br=[dict(id='b',color='paglierino',head='CONTENUTO DEL CODICE',body=[('b','Numero campionario'),('b','Linea o tipologia umana'),('b','Tipologia del capo'),('b','Numero modello'),('b','Tessuto')])]),
       dict(x=980,w=440,br=[dict(id='c',color='lilla',head='SCHEDA MODELLO / DISTINTA BASE',body=[('p','Elenca:'),('b','Parti principali'),('b','Minuterie'),('b','Componenti necessari alla produzione')])]),
       dict(x=1450,w=440,br=[dict(id='d',color='menta',head='CODIFICA COMPONENTI',body=[('p','Esempi:'),('b','DAV = davanti'),('b','DT = dietro'),('b','DF = diritto filo'),('b','DX/SX = destra/sinistra'),('b','CNTR = contro')])])],
 order=['a','b','c','d'])
M[3]=dict(q="Come si industrializzano le sagome?",center="INDUSTRIALIZZAZIONE DELLE SAGOME",cw=1000,fs=34,hs=34,ctop=108,
 cols=[dict(x=30,w=450,br=[dict(id='e',color='menta',head='DIME (MASCHERINE)',body=[('p','Caratteristiche:'),('b','Precisione'),('b',"Facilità d'uso"),('b','Materiale rigido e indeformabile')]),dict(id='a',color='celeste',head='ARCHIVIO MODELLI BASE',body=[('b','Modelli già collaudati'),('b','Privi di difetti'),('b','Riduzione dei tempi di lavoro')])]),
       dict(x=500,w=450,br=[dict(id='b',color='paglierino',head='SDIFETTATURA PREVENTIVA',body=[('p','Controllo di:'),('b','Fianchi'),('b','Cavallo'),('b','Incroci'),('b','Morbidezza delle linee'),('p','Obiettivo:'),('b','Migliorare la vestibilità')])]),
       dict(x=970,w=450,br=[dict(id='f',color='lilla',head='SEGNI DI RIFERIMENTO',body=[('p','Diritto filo (DF)'),('b','Indispensabile per il corretto piazzamento'),('p','Tacche'),('b','Rientranti'),('b','Sporgenti (preferibili)'),('p','Fori'),('b','Riprese'),('b','Tasche'),('b','Asole')])]),
       dict(x=1440,w=450,br=[dict(id='c',color='celeste',head='PARAMETRI DI INDUSTRIALIZZAZIONE',body=[('p','Cuciture (rimesse)'),('b','0,7 cm → forme tonde'),('b','1 cm → linee rette'),('b','1,5-2 cm → capi morbidi'),('p','Orli'),('b','3 cm'),('b','4 cm'),('b','5 cm'),('p','Produzione industriale'),('b','Necessarie sagome destre e sinistre')])])],
 order=['a','b','c','e','f'])
M[4]=dict(q="Come si fanno la prototipazione e la documentazione tecnica?",center="PROTOTIPAZIONE E DOCUMENTAZIONE TECNICA",cw=1080,fs=40,hs=34,
 cols=[dict(x=40,w=440,br=[dict(id='a',color='celeste',head="PROTOTIPAZIONE E PROVA D'INDOSSO",body=[('p','Verifica su modella per individuare:'),('b','Appiombo scorretto'),('b','Pieghe'),('b','Difetti di proporzione')])]),
       dict(x=510,w=440,br=[dict(id='b',color='paglierino',head='SCHEDA TECNICA DEL CAPO',body=[('p','Versione provvisoria'),('b','Materiali'),('b','Correzioni'),('b','Prezzo previsto'),('p','Versione definitiva'),('b','Consumi reali per taglia'),('b','Abbinamenti definitivi')])]),
       dict(x=980,w=440,br=[dict(id='c',color='menta',head='COMPONENTI DELLA SCHEDA TECNICA',body=[('b','Dati identificativi'),('b','Descrizione tecnica'),('b','Plat'),('b','Distinta consumi')])]),
       dict(x=1450,w=440,br=[dict(id='d',color='lilla',head='SCHEDA CONTROLLO MISURE FINALI',body=[('p','Verifica:'),('b','Conformità al progetto'),('b','Errori di stesura'),('b','Errori di taglio'),('b','Errori di stiro')])])],
 order=['a','b','c','d'])
M[5]=dict(q="Che cosa sono la digitalizzazione e il CAD?",center="DIGITALIZZAZIONE E CAD",cw=1000,fs=42,hs=38,
 cols=[dict(x=40,w=580,br=[dict(id='a',color='celeste',head='PROCESSI DI DIGITALIZZAZIONE',body=[('p','Conversione delle sagome cartacee in formato digitale tramite:'),('b','Digitalizzatore'),('b','Fotocamere')])]),
       dict(x=670,w=580,br=[dict(id='b',color='paglierino',head='VANTAGGI',body=[('b','Sviluppo taglie più rapido'),('b','Piazzamento veloce'),('b','Correzioni immediate'),('b','Riduzione dei tempi di lavoro')])]),
       dict(x=1300,w=590,br=[dict(id='c',color='menta',head='STRUMENTI SOFTWARE',body=[('b','Misure in millimetri'),('b','Controllo costante delle dimensioni'),('b','Spilli virtuali'),('b','Evidenziazione grafica delle modifiche mediante colori differenti')])])],
 order=['a','b','c'])
