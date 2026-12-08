import sys;sys.path.insert(0,'/home/claude/w/code')
from run_part import *
import time
n=int(sys.argv[1]);r=R();t0=time.time()
ctx=Ctx(1,r);build_arg(ctx,ARG[n-1])
print('clips',len(ctx.clips),'durata',round(sum(c['dur'] for c in ctx.clips),1),'s',round(time.time()-t0),'s')
for c in ctx.clips: print(c['kind'],round(c['dur'],1),c['label'])
r.close()
