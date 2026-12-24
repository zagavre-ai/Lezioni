import json
PG=json.load(open('/work/build/pagine.json'))
SEQ=[('cover',1)]
SEQ.append(('INTRO',len(PG['INTRO']['pages'])))
for k in ['A1','A2','A3','A4','A5']:
    SEQ+= [('T'+k[1],1),(k,len(PG[k]['pages'])),('AP'+k[1],1),('M'+k[1],1),('P'+k[1],1),('Q'+k[1],5)]
SEQ+=[('GLOSS',4),('RIPFIN',1),('VERIFICA',7),('COMPITI',1)]
def base(name):
    n=1
    for k,c in SEQ:
        if k==name: return n
        n+=c
    raise KeyError(name)
TOT=sum(c for k,c in SEQ)
if __name__=='__main__':
    for k,c in SEQ: print(k,base(k),c)
    print(TOT)
