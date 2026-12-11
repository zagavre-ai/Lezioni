import json
fr=lambda t:round(t*30)/30
CUTS={14:(304.92,305.14),20:(482.87,483.02),42:(933.08,933.30),67:(1541.56,1541.74),74:(1704.57,1705.49),107:(2163.35,2163.73),161:(3007.42,3012.34),175:(3191.58,3192.37),179:(3243.10,3243.63)}
CUT=(910.86,911.50)
def cl(t): return t-(CUT[1]-CUT[0]) if t>=CUT[1] else min(t,CUT[0])
C={u:(fr(cl(a)),fr(cl(b))) for u,(a,b) in CUTS.items()}
END=fr(3312.55-0.64+0.64)  # file pulito = 3312.576
END=3312.55; END=fr(END)
PI={'P0':(1.0,19.75),'P1':(19.89,C[14][0]),'P2':(C[14][1],C[20][0]),'P3':(C[20][1],C[42][0]),'P4':(C[42][1],C[67][0]),'P5':(C[67][1],C[74][0]),'P6':(C[74][1],C[107][0]),
 'P7':(C[107][1],C[161][0]),'P8':(C[161][1],C[175][0]),'P9':(C[175][1],C[179][0]),'P10':(C[179][1],END)}
PI={k:(fr(a),fr(b)) for k,(a,b) in PI.items()}
SL={'P1':(0,3),'P2':(4,5),'P3':(6,13),'P4':(14,22),'P5':(23,25),'P6':(26,37),'P7':(38,57),'P8':(58,62),'P9':(63,63),'P10':(64,64)}
PART1=['SIG','COP','P0','TI1','P1','LS1','P2','AN1','MAP1','PIL1','Q1','TI2','P3','AN2','P4','AN3','P5','MAP2','PIL2','Q2','TI3','P6','AN4','MAP3','PIL3','Q3']
PART2=['SIG','SPIEGONE','TI4','P7','AN5','P8','LS3','P9','LS2','P10','MAP4','PIL4','Q4','GL1','RF1','MF','VER','SF','CI','COMPITI']
NOPAGE={'SIG','SF','P0'}
pages={};pagelist={}
for part,seq in (('1',PART1),('2',PART2)):
    n=0;pl=[]
    for c in seq:
        if c in NOPAGE: continue
        if c in SL:
            for s in range(SL[c][0],SL[c][1]+1): n+=1;pages[s]=n;pl.append(('S%d'%s,n))
        else: n+=1;pl.append((c,n))
    pagelist[part]=pl
json.dump(pages,open('pages.json','w'));json.dump({'PI':PI,'PART1':PART1,'PART2':PART2,'pages':pagelist,'SL':SL},open('plan.json','w'))
for k,v in PI.items(): print(k,v,round(v[1]-v[0],1))
print(pagelist['1'][:6],len(pagelist['1']),len(pagelist['2']))
