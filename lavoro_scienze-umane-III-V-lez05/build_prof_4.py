import json
from prof import *
f=lambda p,n,w=40: find(p,n,w)
P={}
import json
P=json.load(open('/home/user/work/pieces/prof.json')) if False else {}
# A4
ts=speech_start(1479.7);te=speech_end(1816.2)
spec=[(1480,'g1'),(f("hijra",1547,10),'g2'),(f("i due spiriti",1569,10),'g3'),(f("vergini giurate",1580,20),'g4'),(f("hanno confermato",1620,10),'g1'),
 (f("la storia recente",1691,10),'r1'),(f("sebbene persistano",1700,10),'r2'),(f("l'accesso diffuso",1718,10),'r1'),(f("ciononostante",1737,10),'r3'),(f("educazione alla parita",1757,10),'r2')]
P['A4']=build_piece('A4',ts,te,spec,CAM2)
json.dump(P,open('/home/user/work/pieces/prof4.json','w'),indent=1)
print('FATTO')
