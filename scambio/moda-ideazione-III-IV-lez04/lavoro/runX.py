import sys;sys.path.insert(0,'/tmp/lez/work')
from defs import *
PG=dict(cover=1,T1=2,A1=9,M1=10,R1=11,Q1=12,T2=13,A2a=29,A2b=39,M2=45,R2=46,Q2=47,T3=48,A3=56,M3=57,R3=58,Q3=59,T4=60,A4=67,M4=69,R4=70,Q4=71,GL=72,RF1=73,RF2=74,RF3=75,RF4=76,VER=77,CI=78,COMPITI=79)
M=mapdefs()
what=sys.argv[1:]
for w in what:
    if w=='cover': scene_cover(PG['cover'])
    elif w.startswith('T') and w!='T': scene_T(int(w[1]),TIT[int(w[1])-1],PG[w])
    elif w.startswith('Q'): scene_Q(int(w[1]),TIT[int(w[1])-1],PG[w])
    elif w.startswith('R') and not w.startswith('RF'): scene_R(int(w[1]),TIT[int(w[1])-1],RL[int(w[1])],PG[w])
    elif w.startswith('PON'): scene_PON(w[3:],0)
    elif w=='CI': scene_card('CI','COMPITI','Compiti','Rispondi alle domande del docente',PG['CI'],'titolo.wav',0,3.6)
    elif w=='VER': scene_card('VER','VERIFICA','Verifica di sbarramento',"Per continuare serve almeno l'80%",PG['VER'],'quiz.wav',0.5,4.1)
    elif w.startswith('M'):
        n=int(w[1]);tt,C,nd=M[n];scene_M(n,tt,C,nd,w,PG[w])
    elif w in AC:
        t,c,i=AC[w]; scene_A(w[1:],t,c,i,PG[w],w)
    if w.startswith('RF'): n=int(w[2]);scene_RF(n,TIT[n-1],PG[w],f'{W}/out/M{n}.png')
    if w=='GL': scene_GL(PG['GL'])
    if w=='COMPITI': scene_COMPITI(PG['COMPITI'])
    print(w,'ok',flush=True)
