import json,sys,os
sys.path.insert(0,'/home/user/w/b')
import prof,runall
page=1
for pid,i0,i1,t,kw in runall.P1:
    f=f'/home/user/w/old/{pid}.json'
    if not os.path.exists(f): f=f'/home/user/w/out/{pid}.json'
    n=len(json.load(open(f))['slides'])
    if pid in ('A2a','A2b','A2c'):
        for e in ('json','mp4','wav'):
            try: os.remove(f'/home/user/w/out/{pid}.{e}')
            except: pass
        a,d=prof.build(pid,i0,i1,t,kw,page); print(pid,a,d,flush=True)
    page+=n
open('/home/user/w/out/.fatto2','w').write('ok')
