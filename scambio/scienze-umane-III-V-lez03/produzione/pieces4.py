import sys,os,json; sys.path.insert(0,'/home/user/lav/build'); sys.path.insert(0,'/home/user/lav/scambio/strumenti'); sys.path.insert(0,'/home/user/lav/scambio/strumenti/letteratura_spagnolo')
from core import *
import voci, anim, pieces3
from prof import PAGE
SU=K+'/suoni/'; T0=0.7
QS=sentences(voci.V['COMPITI'])
P0=PAGE['MAPPAF']
def intro():
    sp=dict(type='repaso',kicker='Scienze umane',big='COMPITI',topic='Strategie di adattamento',tfs=70,caps=[],dur=3.5)
    v=pieces3.blue('CI',sp,15); wav=f'{TMP}/CI.wav'; audio_mix([(0,SU+'titolo.wav',0)],3.5,wav,fade=0.0)
    return enc('CI',['-i',v],'[0:v]null[v]','v',3.5,wav)
def _split():
    st,d=sent_times('COMPITI',voci.V['COMPITI']); p,_=voice('COMPITI'); c=st[2]-0.12
    a,b=f'{TMP}/compA.wav',f'{TMP}/compB.wav'
    sh(['ffmpeg','-y','-v','error','-i',p,'-t',f'{c:.3f}',a]); sh(['ffmpeg','-y','-v','error','-i',p,'-ss',f'{c:.3f}',b])
    return st,d,c,a,b
def compiti(k):
    st,d,c,a,b=_split()
    if k==1: idx=[0,1]; ws=a; dd=c; offs=[st[0],st[1]]
    else: idx=[2,3]; ws=b; dd=d-c; offs=[st[2]-c,st[3]-c]
    total=T0+dd+1.0
    tiles=[dict(h=f'Compito {i+1}',t=QS[i],at=round(T0+o,2)) for i,o in zip(idx,offs)]
    sp=dict(type='tiles',kick='COMPITI',title='I compiti del prof',page=P0+k,tiles=tiles,cols=2,dur=total,endhl=total-0.5,hs=40,ts=33)
    v=anim.render(sp,f'{TMP}/comp{k}.mp4'); wav=f'{TMP}/CO{k}.wav'; audio_mix([(0,SU+'trans.wav',-6),(T0,ws,0)],total,wav)
    return enc(f'CO{k}',['-i',v],'[0:v]null[v]','v',total,wav,last=False)
def fine():
    p,d=voice('COMPITI_FINE'); total=T0+d+1.5
    sp=dict(type='tiles',kick='COMPITI',title='Ora tocca a te',page=P0+3,tiles=[dict(h='Consegna',t=voci.V['COMPITI_FINE'],at=T0)],cols=1,dur=total,endhl=total-0.3,hs=46,ts=42)
    v=anim.render(sp,f'{TMP}/comp3.mp4'); wav=f'{TMP}/CO3.wav'; audio_mix([(0,SU+'trans.wav',-6),(T0,p,0)],total,wav)
    return enc('CO3',['-i',v],'[0:v]null[v]','v',total,wav,last=True)
def json_compiti():
    json.dump({"titolo":"Compiti · Strategie di adattamento all'ambiente","esercizi":[{"testo":q} for q in QS]},open(W+'/out/compiti.json','w'),ensure_ascii=False,indent=1)
