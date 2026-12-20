import sys,time
sys.path.insert(0,'/home/user/work/build')
import lesson as L
from lesson import *
def plan():
    S=[]
    S.append(('clip','S',SND+'sigla.mp4'))
    S.append(('sc',L.build_cover)); S.append(('sc',L.build_intro))
    for k,a in enumerate(ARG,1):
        S.append(('sc',lambda k=k,a=a:L.build_titolo(k,a['titolo'])))
        S.append(('sc',lambda k=k,a=a:L.build_teacher(k,a)))
        S.append(('sc',lambda k=k:L.build_approf(k)))
        S.append(('sc',lambda k=k:L.build_map(k)))
        S.append(('sc',lambda k=k:L.build_pill(k)))
        S.append(('sc',lambda k=k,a=a:L.build_quiz(k,a['titolo'])))
    S+= [('sc',L.build_gloss),('sc',L.build_ripasso),('sc',L.build_mapfinal),('sc',L.build_verifica),
         ('clip','SF',SND+'Sigla_finale_5s_con_avviso_diritti.mp4'),('sc',L.build_compiti_intro),('sc',L.build_compiti)]
    return S
def main(only=None):
    make_bluebg(); out=[]; t=0.0; TLN=[]
    for it in plan():
        t0=time.time()
        if it[0]=='clip':
            v,w,d=clip_scene(it[1],it[2]); name=it[1]
        else:
            sc=it[1](); name=sc.name
            if only and name not in only: 
                d=sc.dur; v=f'{WORK}/{name}.mp4'; w=f'{WORK}/{name}.wav'
                if not os.path.exists(v+'.ok'): out.append(None); TLN.append((name,t,d)); t+=d; continue
            else: v,w=build_scene(sc); d=sc.dur
        TLN.append((name,round(t,3),round(d,3))); out.append((v,w)); t+=d
        print(name,round(d,2),'%.0fs'%(time.time()-t0),flush=True)
    json.dump(TLN,open(f'{WORK}/timeline.json','w'))
    return out,TLN
if __name__=='__main__':
    only=sys.argv[1:] or None
    out,TLN=main(only); print('totale',round(sum(d for _,_,d in TLN)/60,2),'min')
