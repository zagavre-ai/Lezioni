import sys,json;sys.path.insert(0,'/home/user/w/code')
from lesson import *
from profpieces import snap
import verifica_sync as vs
V='/home/user/w/out/Storia_Lez18_Parte1_1080p.mp4';ORIG='/home/user/w/mat/LEZIONE.18.IL.SEICENTO.mp4'
TL=json.load(open('/home/user/w/timeline_Parte1.json'));st={n:(t,d) for n,t,d in TL if n!='TR'}
def inv(B,c):
    for (x,y,acc) in B['maps']:
        if acc<=c<=acc+(y-x)+1e-6: return x+(c-acc)
    return None
res=[]
def pieces_for(B,cuts):
    bounds=[0.0]+[c for _,_,_,c in cuts]+[fr(B['dur'])];out=[];k=0
    for pi in range(len(bounds)-1):
        if bounds[pi+1]-bounds[pi]<0.2: continue
        k+=1;out.append((k,bounds[pi],bounds[pi+1]))
    return out
def sample(prefix,B,pcs):
    n=0
    for (x,y,acc) in B['maps']:
        if y-x<12: continue
        c=acc+4.0
        for (k,a_,b_) in pcs:
            if a_<=c and c+8<=b_:
                nome=f'{prefix}{k}';t=st[nome][0]+(c-a_);res.append((nome,round(t,1),round(x+4.0,1),vs.lag(V,t,ORIG,x+4.0,d=8)));n+=1;break
        if n>=3: break
a0=dict(segs=[(0,33)]);B0=snap(build(a0));sample('D0_',B0,[(1,0.0,fr(B0['dur']))])
for a in ARG:
    B=snap(build(a));cuts=ap_cuts(a,B);sample(f"D{a['n']}_",B,pieces_for(B,cuts))
for r in res:print(r)
print('scarto massimo (s):',max(abs(r[3]) for r in res),'campioni',len(res))
json.dump(res,open('/home/user/w/sync_check.json','w'))
