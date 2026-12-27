# mappe della prof, ridisegnate (stessa struttura, stesse parole). rows: (classe,testo) h=titoletto b=punto s=sotto-punto
def R(*a): return list(a)
MAP1={'voce':'A1_MAPPA','titolo':"Che cosa si intende per standardizzazione dei processi nell'industria dell'abbigliamento?",'kicker':'LA MAPPA · LA STANDARDIZZAZIONE','nodes':[
 dict(id='root',p=None,c='pesca',k='root',x=560,y=215,w=800,h=150,text='STANDARDIZZAZIONE INDUSTRIALE E DOCUMENTAZIONE TECNICA',ph='Al centro: standardizzazione industriale'),
 dict(id='ob',p='root',c='pag2',k='head',x=60,y=560,w=440,h=70,text='Obiettivo',ph="Primo ramo, l'obiettivo"),
 dict(id='ob_d',p='ob',c='lil',x=60,y=650,w=440,h=210,rows=[('b','Riduzione dei tempi di produzione'),('b','Riduzione dei costi industriali')],ph='riduzione dei tempi di produzione'),
 dict(id='sb',p='root',c='pag2',k='head',x=540,y=560,w=440,h=70,text='Strumento base',ph='Secondo ramo, lo strumento base'),
 dict(id='sb_d',p='sb',c='men',x=540,y=650,w=440,h=210,rows=[('b','Informatizzazione delle procedure'),('b','Definizione di metodi costanti e ripetibili')],ph='informatizzazione delle procedure'),
 dict(id='dt',p='root',c='pag2',k='head',x=1000,y=560,w=860,h=70,text='Documentazione tecnica',ph='Terzo ramo, la documentazione tecnica'),
 dict(id='dt_d',p='dt',c='cel',x=1000,y=650,w=860,h=380,colrows=[[('h','Mappe di trasformazione'),('b','Definiscono graficamente:'),('s','punti chiave'),('s','entità dei particolari'),('s','sormonti')],[('h','Cicli di confezione'),('b','Sequenza delle lavorazioni'),('b','Metodi operativi'),('b','Tempi di esecuzione'),('h','Misurazione del tempo'),('b','Utilizzo dei CTM'),('b','Centesimi di minuto per ogni operazione')]],ph='le mappe di trasformazione'),
 dict(id='va',p='root',c='pag2',k='head',x=1460,y=215,w=400,h=70,text='Vantaggi',ph='Infine i vantaggi'),
 dict(id='va_d',p='va',c='lil',x=1470,y=315,w=390,h=270,rows=[('b','Procedure standard'),('b','Operatori più autonomi'),('b','Minore necessità di rivalutare ogni lavorazione')],ph='procedure standard'),
]}
MAP2={'voce':'A4_MAPPA','titolo':'Quali sono i componenti tecnici del capo?','kicker':'LA MAPPA · I COMPONENTI TECNICI DEL CAPO','nodes':[
 dict(id='root',p=None,c='pesca',k='root',x=560,y=560,w=800,h=84,text='COMPONENTI TECNICI DEL CAPO',ph='Al centro: componenti tecnici del capo'),
 dict(id='al',p='root',c='pag2',k='head',x=810,y=455,w=300,h=66,text='Allacciature',ph='le allacciature'),
 dict(id='al_d',p='al',c='cel',x=610,y=165,w=700,h=275,rows=[('b','Asole + bottoni'),('b','Lunghezza asola = bottone + 3 mm'),('h','Camiceria'),('b','Sormonti ridotti'),('h','Capospalla'),('b','Sormonti ampi')],ph='asole e bottoni'),
 dict(id='sp',p='root',c='pag2',k='head',x=165,y=455,w=300,h=66,text='Spacchi',ph='Gli spacchi'),
 dict(id='sp_d',p='sp',c='lil',x=60,y=215,w=510,h=225,rows=[('b','Aperture limitate'),('b','Vis à vis o sormontati'),('b','Facilitano il movimento e il passo')],ph='aperture limitate'),
 dict(id='ta',p='root',c='pag2',k='head',x=1455,y=455,w=300,h=66,text='Tasche',ph='Le tasche'),
 dict(id='ta_d',p='ta',c='men',x=1350,y=165,w=510,h=275,rows=[('h','Esterne'),('b','A toppa'),('h','Interne'),('b','A filetto'),('h','Posizionamento studiato in funzione della taglia')],ph='esterne, a toppa'),
 dict(id='co',p='root',c='pag2',k='head',x=305,y=680,w=300,h=66,text='Colletti',ph='i colletti'),
 dict(id='co_d',p='co',c='men',x=30,y=770,w=850,h=260,colrows=[[('h','Componenti:'),('b','sopracolletto'),('b','sottocolletto'),('b','solino'),('b','vela')],[('h','Tipologie:'),('b','coreana'),('b','montante'),('b','piatto')],[('h','Attaccatura:'),('b','due tempi (camiceria)'),('b','insaccata (capospalla)')]],ph='componenti sopracolletto'),
 dict(id='ma',p='root',c='pag2',k='head',x=1105,y=680,w=300,h=66,text='Maniche',ph='Le maniche'),
 dict(id='ma_d',p='ma',c='men',x=890,y=770,w=730,h=260,colrows=[[('h','Camiceria'),('b','Un pezzo'),('b','Cupola bassa')],[('h','Capospalla'),('b','Sopramanica'),('b','Sottomanica'),('b','Forma anatomica')],[('h','Varianti:'),('b','raglan'),('b','chimono'),('b','a martello')]],ph='in camiceria, un pezzo'),
 dict(id='po',p='root',c='pag2',k='head',x=1630,y=680,w=260,h=66,text='Polsini',ph='I polsini'),
 dict(id='po_d',p='po',c='men',x=1630,y=762,w=260,h=268,rows=[('b','Semplici'),('b','Tondi'),('b','Quadrati'),('b','Smussati'),('b','Doppi (per gemelli)')],ph='semplici, tondi'),
]}
MAP3={'voce':'A5_MAPPA','titolo':'Come si confeziona un capo?','kicker':'LA MAPPA · LA CONFEZIONATURA DEI CAPI','nodes':[
 dict(id='root',p=None,c='pesca',k='root',x=560,y=200,w=800,h=100,text='CONFEZIONATURA DEI CAPI',ph='Al centro: confezionatura dei capi'),
 dict(id='ca',p='root',c='pag2',k='head',x=120,y=400,w=700,h=70,text='Camicia classica da uomo',ph='A sinistra, la camicia classica da uomo'),
 dict(id='ca_d',p='ca',c='cel',x=60,y=520,w=880,h=420,colrows=[[('h','Preparazione'),('b','Adesivatura di vele e polsini'),('b','Orlatura spacchi manica'),('h','Montaggio'),('b','Doppio carré'),('b',"Chiusura fianchi con cucitura all'inglese")],[('h','Finitura'),('b','Asole'),('b','Bottoni'),('b','Controllo fili'),('b','Stiro finale')]],ph='Preparazione: adesivatura'),
 dict(id='gi',p='root',c='pag2',k='head',x=1060,y=400,w=760,h=100,text='Giacca femminile (ciclo sartoriale di serie)',ph='A destra, la giacca femminile'),
 dict(id='gi_d',p='gi',c='cel',x=980,y=550,w=880,h=420,colrows=[[('h','Struttura'),('b','Interfodere termoadesive'),('b','Fettucce sbieche'),('h','Intelaggio'),('b','Crine'),('b','Plastron'),('b','Punto mosca')],[('h','Assemblaggio'),('b','Spalline'),('b','Rullini'),('b','Finitura della fodera a mano')]],ph='Struttura: interfodere'),
]}
