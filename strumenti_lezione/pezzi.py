import json
d=json.load(open('/tmp/claude-0/w/t/tr.json'));segs=d
FILL={'yeah','um','u','un','card','andiamo pure','siamo pure qua'}
def wordstart(t0,t1,w):
    for s in segs:
        for t,p in s['parole']:
            if t0<=t<=t1 and p.strip().lower().strip('.,')==w: return t
# (nome, argomento, inizio, fine) in secondi sorgente; inizio/fine = limiti di segmento
def build():
    comunque=wordstart(613,619,'comunque')
    oggi=wordstart(748,752,'oggi')
    P=[('INTRO',0,segs[0]['inizio'],176.07),
       ('T1',1,177.13,None),   # fine = ultimo segmento prima di 'Comunque'
       ('T2a',2,comunque,660.67),('T2b',2,936.55,None),
       ('T3a',3,666.5,764.51),('T3b',3,982.0,None),
       ('T4a',4,765.57,926.5),('T4b',4,1088.84,1133.99),('T4c',4,1134.09,None)]
    return P,comunque,oggi
if __name__=='__main__':
    P,c,o=build();print('comunque',c,'oggi',o)
    for s in segs:
        if 611<=s['inizio']<=614 or 975<=s['inizio']<=983 or 1081<=s['inizio']<=1090 or 1122<=s['inizio']<=1134 or 915<=s['inizio']<=927 or s['inizio']>1215: print(round(s['inizio'],2),round(s['fine'],2),s['testo'])
