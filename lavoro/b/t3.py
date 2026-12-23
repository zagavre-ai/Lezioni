from scenes import *
with Br() as br:
    for k in (1,2,3,5):
        out,t=scene_map(br,k,17); print(k,t,flush=True)
