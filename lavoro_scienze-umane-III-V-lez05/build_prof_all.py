import json
from prof import *
f=lambda p,n,w=40: find(p,n,w)
P={}
# intro
ts=speech_start(0.3);te=speech_end(19.4)
P['INTRO']=build_piece('INTRO',ts,te,[(0,'cover')],CAM1)
# A1
ts=speech_start(32.0);te=speech_end(431.8)
spec=[(33,'p1'),(f("costrutto bioculturale",43),'p2'),(f("la discendenza",131,5),'p3'),(f("la collateralita",139,6),'p4'),(f("e l'affinita",152,5),'p5'),
 (f("sostanzialmente la discendenza",171,8),'p3'),(f("quantificare",225,5),'p6'),(f("la definizione principale",318,12),'p1'),(f("la doppia natura",338,5),'p2'),
 (f("la discendenza rappresenta",350,12),'p3'),(f("la collateralita indica",356,10),'p4'),(f("costituisce",390,15),'p5'),(f("la misurazione dei rapporti",405,15),'p6')]
P['A1']=build_piece('A1',ts,te,spec,CAM2)
# A2
ts=speech_start(432.3);te=speech_end(854.3)
spec=[(435,'d1'),(f("la discendenza unilineare",466,8),'d2'),(f("la patrilinea",483,10),'d3'),(f("e la linea materna che governa",511,10),'d4'),
 (f("l'istituto dell'adozione",516,10),'d5'),(f("essa si definisce indifferenziata",587,10),'d1'),(f("discendenza unilineare",615,10),'d2'),
 (f("la discendenza patrilinea",630,10),'d3'),(f("matrilinea o uterina",648,10),'d4'),(f("adozione",783,12),'d5')]
P['A2']=build_piece('A2',ts,te,spec,CAM2)
# A3
ts=speech_start(854.3);te=speech_end(1479.0)
spec=[(858,'m1'),(f("evitare l'incesto",879,10),'m2'),(f("l'esogamia",897,10),'m3'),(f("monogamia",996,10),'m5'),(f("poligamia",1000,8),'m6'),
 (f("l'unione tra donne",1105,15),'e2'),(f("il matrimonio con il fantasma",1121,12),'e3'),(f("matrimonio economia alleanze",1146,12),'e1'),
 (f("preferenziale endogamico",1200,12),'m4'),(f("la ricchezza della sposa",1231,10),'e4'),(f("il servizio per la sposa",1254,10),'e5'),(f("la dote",1268,10),'e6'),
 (f("fenomeno universale",1310,12),'m1'),(f("il tabu dell'incesto",1322,10),'m2'),(f("la scelta del partner",1336,8),'m3'),(f("l'endogamia",1347,10),'m4'),
 (f("la monogamia consiste",1355,8),'m5'),(f("poligamia si divide",1366,8),'m6'),(f("oltre il sentimento",1374,8),'e1'),(f("l'unione tra donne viene",1380,8),'e2'),
 (f("il matrimonio con il fantasma prevede",1396,8),'e3'),(f("la ricchezza della sposa consiste",1403,8),'e4'),(f("il servizio per la sposa si verifica",1413,8),'e5'),(f("rappresenta l'insieme",1425,8),'e6')]
P['A3']=build_piece('A3',ts,te,spec,CAM2)
# A4
ts=speech_start(1479.7);te=speech_end(1816.2)
spec=[(1480,'g1'),(f("hijra",1547,10),'g2'),(f("i due spiriti",1569,10),'g3'),(f("le vergini giurate",1577,10),'g4'),(f("hanno confermato",1620,10),'g1'),
 (f("la storia recente",1691,10),'r1'),(f("sebbene persistano",1700,10),'r2'),(f("l'accesso diffuso",1718,10),'r1'),(f("ciononostante",1737,10),'r3'),(f("educazione alla parita",1757,10),'r2')]
P['A4']=build_piece('A4',ts,te,spec,CAM2)
json.dump(P,open('/home/user/work/pieces/prof.json','w'),indent=1)
print('FATTO')
