from scenes2 import *
with Br() as br:
    for f,a in [(scene_args,()),(scene_quiz,(2,)),(scene_gloss,()),(scene_rf,()),(scene_sp,(2,)),(scene_task_intro,()),(scene_tasks,())]:
        r=f(br,*a); print(f.__name__,r,flush=True)
