from scenes import *
with Br() as br:
    for f,a in [(scene_cover,()),(scene_pill,(2,)),(scene_app,(3,30)),(scene_title,(3,))]:
        r=f(br,*a); print(r)
