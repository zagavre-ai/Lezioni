import json
I=json.load(open('/work/build/piece_info.json'))
ORDER=[('A1',I['A1']['n']),('IN1',1),('R1',1),('A2a',I['A2a']['n']),('IN2',1),('A2b',I['A2b']['n']),('M1',1),('R2',1),
('A3a',I['A3a']['n']),('IN3',1),('A3b',I['A3b']['n']),('M2',1),('R3',1),('A4',I['A4']['n']),('IN4',1),('M3',1),('R4',1),
('A5a',I['A5a']['n']),('IN5',1),('A5b',I['A5b']['n']),('M4',1),('R5',1),('A6',I['A6']['n']),('IN6',1),('M5',1),('R6',1),('GL',1),('RF',1),('MF',1),('COMPITI',1)]
PAGE={};p=1
for k,n in ORDER: PAGE[k]=p;p+=n
NPAGES=p-1
if __name__=='__main__': print(PAGE,NPAGES)
