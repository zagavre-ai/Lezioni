import sys,json;sys.path.insert(0,'/home/user/lav/tools')
from mappe import *
M={}
# MAPPA 1
n=[dict(id='r',cx=1000,cy=250,w=820,kind='root',text='La stratificazione sociale'),
 dict(id='d',cx=270,cy=560,w=480,kind='def',text='la divisione della società in diversi livelli con differenti possibilità di accesso alle risorse'),
 dict(id='k1',cx=790,cy=500,w=340,kind='key',text='schiavitù'),dict(id='k2',cx=1200,cy=500,w=340,kind='key',text='caste'),dict(id='k3',cx=1610,cy=500,w=340,kind='key',text='classi e ceti'),
 dict(id='e1',cx=790,cy=800,w=390,kind='def',text='la condizione delle persone private della propria libertà'),
 dict(id='e2',cx=1200,cy=800,w=390,kind='def',text='suddivisione della società indiana legittimata dalla religione'),
 dict(id='e3',cx=1610,cy=800,w=390,kind='def',text='categorie basate su differenze economiche, di status e di prestigio')]
M[1]=dict(title="Che cos'è la stratificazione sociale e come si manifesta?",legend=['root','key','def'],nodes=n,
 trees=[dict(p='r',ch=['d','k1','k2','k3'],bus=390,labels={'d':['è',270,390],'k2':['nella storia si è fondata su',1200,390]}),
        dict(p='k1',ch=['e1'],bus=650,labels={'e1':['cioè',790,650]}),dict(p='k2',ch=['e2'],bus=650,labels={'e2':['cioè',1200,650]}),dict(p='k3',ch=['e3'],bus=650,labels={'e3':['cioè',1610,650]})],
 order=[[],['r'],['d'],['k1','k2','k3'][:1],['e1'],['k2'],['e2'],['k3'],['e3']])
# MAPPA 2
n=[dict(id='h1',cx=300,cy=260,w=440,kind='root',text='Karl Marx'),dict(id='h2',cx=960,cy=260,w=440,kind='root',text='Max Weber'),dict(id='h3',cx=1620,cy=260,w=440,kind='root',text='Il funzionalismo'),
 dict(id='c1',cx=300,cy=500,w=520,kind='key',text='le divisioni sociali dipendono da differenze di tipo economico'),
 dict(id='c2',cx=960,cy=500,w=600,kind='key',text='lo status e il potere determinano le differenze sociali accanto alla componente economica'),
 dict(id='c3',cx=1620,cy=520,w=520,kind='key',text='la stratificazione ha lo scopo di collocare adeguatamente le persone nella struttura sociale'),
 dict(id='d1',cx=300,cy=890,w=520,kind='def',text='sono generate dalla proprietà dei mezzi di produzione, che determina la classe sociale di appartenenza'),
 dict(id='d2a',cx=765,cy=890,w=370,kind='def',text='lo status, cioè il livello di prestigio sociale, genera la suddivisione in ceti'),
 dict(id='d2b',cx=1155,cy=890,w=370,kind='def',text='il potere, cioè il grado di influenza politica, dà origine ai partiti'),
 dict(id='d3',cx=1620,cy=890,w=520,kind='def',text="i critici sostengono che l'esistenza di posizioni sociali più rilevanti dipende proprio dalla stratificazione")]
M[2]=dict(title="Quali sono le principali teorie sulla stratificazione sociale?",legend=['root','key','def'],nodes=n,
 trees=[dict(p='h1',ch=['c1'],bus=0,labels={'c1':['sostiene che',300,375]}),dict(p='h2',ch=['c2'],bus=0,labels={'c2':['afferma che',960,375]}),dict(p='h3',ch=['c3'],bus=0,labels={'c3':['sostiene che',1620,375]}),
        dict(p='c1',ch=['d1'],bus=0,labels={'d1':['le quali',300,690]}),dict(p='c2',ch=['d2a','d2b'],bus=690,labels={'d2a':['infatti',960,690]}),dict(p='c3',ch=['d3'],bus=0,labels={'d3':['anche se',1620,690]})],
 order=[[],['h1'],['c1'],['d1'],['h2'],['c2'],['d2a'],['d2b'],['h3'],['c3'],['d3']])
# MAPPA 3
n=[dict(id='r',cx=960,cy=260,w=860,kind='root',text='La stratificazione in epoca contemporanea'),
 dict(id='k1',cx=380,cy=560,w=520,kind='key',text='sviluppo delle classi medie'),dict(id='k2',cx=960,cy=560,w=520,kind='key',text='omogeneizzazione degli stili di vita'),dict(id='k3',cx=1540,cy=560,w=520,kind='key',text='mobilità sociale'),
 dict(id='e1',cx=380,cy=860,w=520,kind='def',text='fasce di popolazione in una posizione intermedia tra la borghesia e il proletariato'),
 dict(id='e3',cx=1540,cy=860,w=520,kind='def',text="la possibilità di passare da una classe sociale all'altra")]
M[3]=dict(title="Quali sono le caratteristiche della stratificazione in epoca contemporanea?",legend=['root','key','def'],nodes=n,
 trees=[dict(p='r',ch=['k1','k2','k3'],bus=440,labels={'k2':['è caratterizzata da',960,440]}),dict(p='k1',ch=['e1'],bus=0,labels={'e1':['che sono',380,710]}),dict(p='k3',ch=['e3'],bus=0,labels={'e3':['cioè',1540,710]})],
 order=[[],['r'],['k1'],['k2'],['k3'],['e1'],['e3']])
# MAPPA 4
n=[dict(id='r',cx=960,cy=260,w=520,kind='root',text='La povertà'),
 dict(id='k1',cx=380,cy=560,w=420,kind='key',text='assoluta'),dict(id='k2',cx=960,cy=560,w=420,kind='key',text='relativa'),dict(id='k3',cx=1540,cy=560,w=420,kind='key',text='fluttuante'),
 dict(id='e1',cx=380,cy=860,w=540,kind='def',text='è caratterizzata dalla difficoltà di ottenere i beni e i servizi necessari per sopravvivere'),
 dict(id='e2',cx=960,cy=860,w=540,kind='def',text='riguarda chi vive in condizioni dignitose, ma sotto il livello medio'),
 dict(id='e3',cx=1540,cy=860,w=540,kind='def',text='si verificano condizioni di disagio economico temporaneo')]
M[4]=dict(title="Che cos'è la povertà?",legend=['root','key','def'],nodes=n,
 trees=[dict(p='r',ch=['k1','k2','k3'],bus=440,labels={'k2':['può essere',960,440]}),dict(p='k1',ch=['e1'],bus=0,labels={'e1':['quando',380,710]}),dict(p='k2',ch=['e2'],bus=0,labels={'e2':['quando',960,710]}),dict(p='k3',ch=['e3'],bus=0,labels={'e3':['quando',1540,710]})],
 order=[[],['r'],['k1'],['k2'],['k3'],['e1'],['e2'],['e3']])
n=[dict(id='r',cx=960,cy=250,w=900,kind='root',text='La stratificazione sociale'),
 dict(id='k1',cx=270,cy=520,w=470,kind='key',text='Forme storiche'),dict(id='k2',cx=750,cy=520,w=450,kind='key',text='Le teorie'),dict(id='k3',cx=1230,cy=520,w=450,kind='key',text='Epoca contemporanea'),dict(id='k4',cx=1670,cy=520,w=400,kind='key',text='La povertà'),
 dict(id='e1',cx=270,cy=850,w=470,kind='def',text='schiavitù, caste, classi e ceti'),dict(id='e2',cx=750,cy=850,w=450,kind='def',text='Karl Marx, Max Weber, funzionalismo'),
 dict(id='e3',cx=1230,cy=850,w=450,kind='def',text='classi medie, omogeneizzazione degli stili di vita, mobilità sociale'),dict(id='e4',cx=1670,cy=850,w=400,kind='def',text='assoluta, relativa, fluttuante')]
M[5]=dict(title="Che cos'è la stratificazione sociale e come si manifesta oggi?",legend=['root','key','def'],nodes=n,
 trees=[dict(p='r',ch=['k1','k2','k3','k4'],bus=390),dict(p='k1',ch=['e1'],bus=0),dict(p='k2',ch=['e2'],bus=0),dict(p='k3',ch=['e3'],bus=0),dict(p='k4',ch=['e4'],bus=0)],
 order=[[],['r'],['k1','e1'],['k2','e2'],['k3','e3'],['k4','e4']])
if __name__=='__main__':
    for k,m in M.items():
        m['steps']=steps(m['order']); f=render(m,f'/home/user/lav/build/map{k}'); print(k,len(f))
