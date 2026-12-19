# -*- coding: utf-8 -*-
# Mappe del docente ridisegnate (vettoriali via HTML/SVG). nodi: id:(x,y,w,h,colore,testo,corpo)
COL={'pesca':('#FFDCC8','#D0501E'),'celeste':('#DCEEFF','#1F5FD6'),'paglierino':('#FFF2C2','#B07A00'),'menta':('#DDF3E4','#1E8A4C'),'lilla':('#EADFF7','#6A35C9')}
LEG=[('pesca','concetto centrale'),('celeste','date e sequenze'),('paglierino','parole chiave'),('menta','esempi e opere'),('lilla','conseguenze')]
def L(*a): return '<br>'.join(a)
M={}
M['MAP1']=dict(titolo='Che cos’è il “metodo di studio”?',nodi={
 'C':(640,175,640,100,'pesca','IL METODO DI STUDIO',44,True),
 'a':(80,420,760,190,'paglierino','il modo più adeguato di utilizzare le proprie capacità per imparare',38,False),
 'b':(1080,420,760,190,'paglierino','consapevolezza e capacità di riflettere sulle proprie attività mentali',38,False),
 'c':(80,790,760,110,'lilla','varia da individuo a individuo',40,True),
 'd':(1080,790,760,110,'paglierino','metacognizione',40,True)},
 passi=[('C',None,None),('a','C','è'),('c','a','dunque esso'),('b','C','richiede'),('d','b','cioè')],
 voce_passi=['Che cos\'è il metodo di studio','Il metodo di studio è il modo più adeguato','Dunque esso varia','richiede consapevolezza','cioè metacognizione'])
M['MAP2']=dict(titolo='Come si evolvono le nostre attività mentali?',nodi={
 'C':(410,170,1100,100,'pesca','SECONDO BRUNER, LA CATEGORIZZAZIONE',44,True),
 'a':(510,370,900,100,'paglierino','la principale attività della mente',40,False),
 'b':(460,590,1000,100,'celeste','un percorso a tappe nell’arco della vita',40,False),
 'c':(100,840,520,110,'menta','azioni concrete',40,True),
 'd':(700,840,520,110,'menta','disegni',40,True),
 'e':(1300,840,520,110,'menta','parole',40,True)},
 passi=[('C',None,None),('a','C','è'),('b','a','la quale si sviluppa attraverso'),('c','b','mediante'),('d','b',''),('e','b','')],
 voce_passi=['Come si evolvono','Secondo Bruner','la quale si sviluppa attraverso','mediante azioni concrete','disegni','parole'])
M['MAP3']=dict(titolo='Che cos’è lo stile cognitivo e quanti stili cognitivi esistono?',nodi={
 'C':(640,170,640,100,'pesca','LO STILE COGNITIVO',44,True),
 'a':(70,440,800,300,'paglierino','una particolare inclinazione a svolgere le operazioni cognitive attraverso determinate strategie',40,True),
 'b':(1000,400,850,400,'menta','• dipendente o indipendente dal campo<br>• globale o analitico<br>• visuale o verbale<br>• impulsivo o riflessivo<br>• convergente o divergente',38,False)},
 passi=[('C',None,None),('a','C','è'),('b','C','può essere')],
 voce_passi=['Che cos\'è lo stile cognitivo','Lo stile cognitivo è una particolare inclinazione','Può essere dipendente'])
M['MAP4']=dict(titolo='Quali sono le strategie per studiare in modo efficace?',nodi={
 'C':(660,165,600,100,'pesca','UNO STUDIO EFFICACE',44,True),
 's':(200,400,640,90,'paglierino','alcune strategie',40,False),
 't':(1080,400,640,90,'paglierino','alcune tecniche',40,False),
 's1':(250,540,640,100,'celeste','studiare giorno per giorno',38,True),
 's2':(250,665,640,150,'celeste','alternare lo studio a brevi momenti di pausa',38,True),
 's3':(250,840,640,180,'celeste','stabilire una quantità massima di tempo da dedicare allo studio',38,True),
 't1':(1130,540,640,100,'menta','prendere appunti',38,True),
 't2':(1130,660,640,100,'menta','preparare sintesi e riassunti',38,True),
 't3':(1130,780,640,100,'menta','elaborare mappe concettuali',38,True),
 't4':(1130,900,640,100,'menta','sfruttare le nuove tecnologie',38,True)},
 rail={'s1':'s','s2':'s','s3':'s','t1':'t','t2':'t','t3':'t','t4':'t'},
 passi=[('C',None,None),('s','C','è favorito da'),('s1','s',''),('s2','s',''),('s3','s',''),('t','C',''),('t1','t',''),('t2','t',''),('t3','t',''),('t4','t','')],
 voce_passi=['Quali sono le strategie','Uno studio efficace è favorito da alcune strategie','studiare giorno per giorno','alternare lo studio','stabilire una quantità','E da alcune tecniche','prendere appunti','preparare sintesi','elaborare mappe','sfruttare le nuove'])
M['MAPF1']=dict(titolo='Che cos’è il metodo di studio',nodi={
 'C':(640,190,640,100,'pesca','IL METODO DI STUDIO',44,True),
 'a':(80,500,800,230,'paglierino','la capacità di trovare e utilizzare strumenti adatti a sé per apprendere in modo efficace',40,True),
 'b':(1040,500,800,230,'paglierino','consapevolezza dei propri processi cognitivi (metacognizione)',40,True)},
 passi=[('C',None,None),('a','C','è'),('b','C','è favorito dalla')],
 voce_passi=['Che cos\'è il metodo di studio','Il metodo di studio è la capacità','È favorito dalla consapevolezza'])
M['MAPF2']=dict(titolo='Le principali teorie sul metodo di studio',nodi={
 'C':(640,165,640,100,'pesca','IL METODO DI STUDIO',44,True),
 'a':(60,400,780,230,'celeste','modalità molteplici che si sviluppano in tempi diversi durante la vita (Bruner)',38,True),
 'b':(1000,400,820,110,'paglierino','lo stile cognitivo proprio di ciascuno',40,True),
 'c':(800,660,430,220,'paglierino','un’inclinazione generale piuttosto stabile',36,False),
 'd':(1260,600,600,420,'menta','• dipendente o indipendente dal campo<br>• globale o analitico<br>• visuale o verbale<br>• riflessivo o impulsivo<br>• sistematico o intuitivo<br>• convergente o divergente',34,False)},
 passi=[('C',None,None),('a','C','è caratterizzato da'),('b','C','dipende da'),('c','b','che è'),('d','b','che può essere')],
 voce_passi=['Le principali teorie','è caratterizzato da modalità molteplici','Dipende dallo stile cognitivo','un\'inclinazione generale','e che può essere'])
M['MAPF3']=dict(titolo='Consigli pratici per il proprio metodo di studio',nodi={
 'C':(560,165,800,100,'pesca','UN METODO DI STUDIO EFFICACE',44,True),
 'a':(60,400,540,200,'paglierino','l’apprendimento distribuito nel tempo',38,True),
 'b':(690,400,540,200,'paglierino','la pianificazione di obiettivi realistici, graduali e verificabili',36,True),
 'c':(1320,400,540,200,'paglierino','l’uso di strategie adatte a tutti gli stili cognitivi',38,True),
 'd':(1180,700,680,330,'menta','• prendere appunti<br>• creare organizzatori anticipati<br>• scrivere riassunti<br>• realizzare mappe concettuali<br>• servirsi della tecnologia e della Rete',36,False)},
 passi=[('C',None,None),('a','C','è favorito da'),('b','C',''),('c','C',''),('d','c','ad esempio')],
 voce_passi=['Consigli pratici','Un metodo di studio efficace è favorito dall\'apprendimento','dalla pianificazione','dall\'uso di strategie','Ad esempio'])
