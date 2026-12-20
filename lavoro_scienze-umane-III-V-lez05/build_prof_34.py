import json
from prof import *
f=lambda p,n,w=40: find(p,n,w)
P={}
import json
P=json.load(open('/home/user/work/pieces/prof.json')) if False else {}
# A3
ts=speech_start(854.3);te=speech_end(1479.0)
spec=[(858,'m1'),(f("evitare l'incesto",879,10),'m2'),(f("l'esogamia",897,10),'m3'),(f("monogamia",996,10),'m5'),(f("poligamia",1000,8),'m6'),
 (f("l'unione tra donne",1105,15),'e2'),(f("il matrimonio con il fantasma",1121,12),'e3'),(f("matrimonio economia alleanze",1146,12),'e1'),
 (f("preferenziale endogamico",1200,12),'m4'),(f("la ricchezza della sposa",1231,10),'e4'),(f("il servizio per la sposa",1254,10),'e5'),(f("la dote",1268,10),'e6'),
 (f("fenomeno universale",1310,12),'m1'),(f("il tabu dell'incesto",1322,10),'m2'),(f("la scelta del partner",1336,8),'m3'),(f("indica la consuetudine",1345,12),'m4'),
 (f("la monogamia consiste",1355,8),'m5'),(f("poligamia si divide",1366,8),'m6'),(f("oltre il sentimento",1374,8),'e1'),(f("l'unione tra donne viene",1380,8),'e2'),
 (f("il matrimonio con il fantasma prevede",1396,8),'e3'),(f("la ricchezza della sposa consiste",1403,8),'e4'),(f("il servizio per la sposa si verifica",1413,8),'e5'),(f("rappresenta l'insieme",1425,8),'e6')]
P['A3']=build_piece('A3',ts,te,spec,CAM2)
# A4
ts=speech_start(1479.7);te=speech_end(1816.2)
spec=[(1480,'g1'),(f("hijra",1547,10),'g2'),(f("i due spiriti",1569,10),'g3'),(f("le vergini giurate",1577,10),'g4'),(f("hanno confermato",1620,10),'g1'),
 (f("la storia recente",1691,10),'r1'),(f("sebbene persistano",1700,10),'r2'),(f("l'accesso diffuso",1718,10),'r1'),(f("ciononostante",1737,10),'r3'),(f("educazione alla parita",1757,10),'r2')]
P['A4']=build_piece('A4',ts,te,spec,CAM2)
json.dump(P,open('/home/user/work/pieces/prof34.json','w'),indent=1)
print('FATTO')
