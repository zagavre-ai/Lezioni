import json,os
G=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/groups.json'))
MAPS_OK={'M1','M2','M3'}   # mappe disponibili (si aggiunge M1, M3 se arrivano)
def parte1():
    L=[('SIGLA',0),('COP',1),('D0',G['D0']),('ARG',1)]
    for n,pre,mid in ((1,['D1a','AP1_1','D1b','AP1_2'],None),(2,['D2a','AP2_1','D2b','AP2_2'],'M2'),(3,['D3a','AP3_1','D3b','AP3_2','D3c','AP3_3'],None)):
        L.append(('T%d'%n,1))
        for x in pre: L.append((x,G[x] if x in G else 1))
        if n==1 and 'M1' in MAPS_OK: L.append(('M1',1))
        if mid and mid in MAPS_OK: L.append((mid,1))
        if n==3 and 'M3' in MAPS_OK: L.append(('M3',1))
        L.append(('PIL%d'%n,1)); L.append(('Q%d'%n,1))
    return L
def parte2():
    L=[('SIGLA',0),('SPIEGONE',1)]
    for n,pre,mid in ((4,['D4a','AP4_1','D4b','AP4_2'],None),(5,['D5a','AP5_1','D5b','AP5_2'],'M4'),(6,['D6a','AP6_1','D6b','AP6_2'],'M5')):
        L.append(('T%d'%n,1))
        for x in pre: L.append((x,G[x] if x in G else 1))
        if mid: L.append((mid,1))
        L.append(('PIL%d'%n,1)); L.append(('Q%d'%n,1))
    L+= [('GLOSS',1),('RIP',1)]+[('MF_%s'%m,1) for m in ('M1','M2','M3','M4','M5')]+[('VERIF',1),('SIGLAF',0),('COMPINTRO',0),('COMPITI',1)]
    return L
def pages(L):
    p=1;d={}
    for k,n in L:
        d[k]=p; p+=n
    return d
P1=pages(parte1()); P2=pages(parte2())
if __name__=='__main__':
    print(P1); print(P2)
