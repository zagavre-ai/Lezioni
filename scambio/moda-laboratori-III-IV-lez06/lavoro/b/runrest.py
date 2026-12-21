import sys,time; sys.path.insert(0,'/home/user/w/b')
from rest import *
t=time.time()
for k in (1,2,3,4):
    mappa(k,10+k); print('map',k,time.time()-t,flush=True)
for fn,a in [(cover1,(1,)),(argomenti,(2,)),(glossario,(3,)),(ripasso,(4,)),(mappe4,(5,)),(compiti_intro,(6,)),(compiti,(7,)),(ritorno,(8,)),(spiegone,(9,))]:
    try: fn(*a); print(fn.__name__,'ok',time.time()-t,flush=True)
    except Exception as e: print(fn.__name__,'ERR',repr(e)[:300],flush=True)
