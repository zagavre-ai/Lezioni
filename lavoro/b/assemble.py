import sys,os,json,subprocess; sys.path.insert(0,'/tmp/claude-0/s/185325064225/scratchpad/w/b')
from scenes2 import *
from compose import compose_piece
PLAN=json.load(open(W+'/plan.json'))
PS={0:1,1:4,2:18,3:26,4:32,5:47,6:59,7:66}
SIGLA_IN=f'{S}/sc/scambio/caputi/sigle/Sigla_Ideazione_progettazione_moda_15s.mp4'
SIGLA_FIN='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
def fixed(src,name):
    out=f'{W}/s/{name}.mp4'
    if not os.path.exists(out):
        subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf','scale=1920:1080,fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',out],check=True)
    return out
def get(name,fn,force=False):
    p=f'{W}/s/{name}.mp4'
    if os.path.exists(p) and not force: return p,dur(p)
    r=fn(); os.replace(r[0],p); return p,dur(p)
def build(part,force=False):
    seq=[]  # (nome,file)
    with Br() as br:
        def K(name,f,*a):
            seq.append((name,)+get(name,lambda:f(br,*a),force))
        def prof(k):
            p=f'{W}/D{k}.mp4'
            if not os.path.exists(p) or force=='all': compose_piece(k)
            seq.append((f'D{k}',p,dur(p)))
        def topic(k,withmap):
            K(f'T{k}',scene_title,k); prof(k)
            n=PLAN[str(k)]['n']; ap=PS[k]+n
            K(f'A{k}',scene_app,k,ap)
            if withmap: K(f'M{k}',scene_map,k,ap+1)
            K(f'R{k}',scene_pill,k); K(f'Q{k}',scene_quiz,k)
        if part==1:
            seq.append(('sigla_in',fixed(SIGLA_IN,'sigla_in'),15.0))
            K('cover',scene_cover); prof(0); K('args',scene_args)
            for k in (1,2,3,4): topic(k,True)
        else:
            seq.append(('sigla_in',fixed(SIGLA_IN,'sigla_in'),15.0))
            for k in (1,2,3,4): K(f'SP{k}',scene_sp,k)
            topic(5,True); topic(6,False); topic(7,False)
            K('GL',scene_gloss); K('RF',scene_rf)
            K('VER',scene_quiz,0,TITLE,'Verifica di sbarramento','10 domande · per continuare serve almeno l\'80%')
            seq.append(('sigla_fin',fixed(SIGLA_FIN,'sigla_fin'),5.0))
            K('CI',scene_task_intro); K('CO',scene_tasks)
    t=0;tl=[];lst=''
    for n,f,d in seq:
        d=dur(f); tl.append([n,round(t,3),round(d,3)]); t+=d; lst+=f"file '{f}'\n"
    open(f'{W}/lista_P{part}.txt','w').write(lst); json.dump(tl,open(f'{W}/timeline_Parte{part}.json','w'))
    print('Parte',part,'durata',round(t/60,2),'min')
if __name__=='__main__': build(int(sys.argv[1]),force=(sys.argv[2] if len(sys.argv)>2 else False))
