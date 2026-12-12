import json,sys
sys.path.insert(0,'/home/user/work/build')
import subprocess
subprocess.run(['python3','/home/user/work/build/slides.py'],check=True)
h=json.load(open('/home/user/work/out/hit.json'))
from compose import *
for i in h:
    make_prof(i,True);print('ok',i,flush=True)
open(OUT+'/REDO_FATTO','w').write('1')
