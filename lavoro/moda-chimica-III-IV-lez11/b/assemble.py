import sys,os,json,subprocess
sys.path.insert(0,'.')
from scn4 import *
import compose_prof as CP
def enc_kit(src,dst):
    if os.path.exists(dst): return dst
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',dst],check=True)
    return dst
def plan():
    L=[('S','sigla',lambda:enc_kit('/home/user/Lezioni/kit/sigle/Sigla_Chimica_moda_15s.mp4',OUT+'/sigla.mp4')),
       ('C','cover',lambda:scene_cover(1)),
       ('D0','intro',lambda:OUT+'/prof_intro.mp4'),
       ('ARG','args',lambda:scene_args(2))]
    for k in range(1,6):
        L+=[(f'T{k}',f'title{k}',lambda k=k:scene_title(k)),(f'D{k}',f'prof_A{k}',lambda k=k:OUT+f'/prof_A{k}.mp4'),
            (f'A{k}',f'appr{k}',lambda k=k:scene_appr(k,P[f'appr{k}'])),(f'M{k}',f'map{k}',lambda k=k:scene_map(k,P[f'map{k}'])),
            (f'R{k}',f'pil{k}',lambda k=k:scene_pill(k,P[f'pil{k}'])),(f'Q{k}',f'quiz{k}',lambda k=k:scene_quiz(k,P[f'quiz{k}']))]
    L+=[('D6','prof_concl',lambda:OUT+'/prof_concl.mp4'),('GL','gloss',lambda:scene_gloss(P['gloss'])),('RF','ripf',lambda:scene_ripf(P['ripf'])),
        ('MF','mapf',lambda:scene_mapf(P['mapf'])),('V','ver',lambda:scene_ver(P['ver'])),
        ('SF','siglafin',lambda:enc_kit('/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4',OUT+'/siglafin.mp4')),
        ('CI','compintro',lambda:scene_compintro()),('CP','comp',lambda:scene_comp(P['comp']))]
    return L
def build(final,only=None):
    clips=[];tl=[];t=0.0
    for name,key,fn in plan():
        if only and name not in only: continue
        p=fn(); d=dur(p); clips.append(p); tl.append([name,round(t,3),round(d,3)]); t+=d
    open(final+'.list','w').write('\n'.join(f"file '{c}'" for c in clips))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',final+'.list','-c','copy','-movflags','+faststart',final],check=True)
    json.dump(tl,open(final.replace('.mp4','_timeline.json'),'w'))
    return tl
if __name__=='__main__':
    only=sys.argv[2].split(',') if len(sys.argv)>2 else None
    tl=build(sys.argv[1],only); print(tl[-1], sum(x[2] for x in tl)/60)
