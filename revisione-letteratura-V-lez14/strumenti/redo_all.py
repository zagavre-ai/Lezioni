import json,sys,os
sys.path.insert(0,'/tmp/w14')
import encd
P=int(sys.argv[1]);plan=json.load(open(f'/tmp/w14/dq{P}/plan.json'))['plan']
os.makedirs(f'/tmp/w14/dq{P}_new',exist_ok=True)
for n,p in plan.items():
    out=f'/tmp/w14/dq{P}_new/{n}.mp4'
    if os.path.exists(out+'.ok'): continue
    encd.encode(p['lst'],p['s0'],out);open(out+'.ok','w').close();print(n,'ok',flush=True)
open(f'/tmp/w14/dq{P}_new/tutto.fatto','w').close()
