import sys;sys.path.insert(0,'/home/user/work/build')
from compose import *
for i in range(len(PC)):
    make_prof(i);print('ok',i,flush=True)
open(OUT+'/pz/PROF_FATTO','w').write('1')
