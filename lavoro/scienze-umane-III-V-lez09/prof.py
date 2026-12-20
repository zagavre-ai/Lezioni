import sys; sys.path.insert(0,'/home/user/work/b')
from eng import *
from taglio import snap, level
import taglio
from PIL import Image
OUT=B+'/out'
_d=dur
AUDIO_SRC=B+'/src.wav'
if not os.path.exists(AUDIO_SRC):
    sh(['ffmpeg','-v','error','-y','-i',SRC,'-vn','-ac','1','-ar','16000','-c:a','pcm_s16le',AUDIO_SRC])
def cut(tE,tN):
    """punto di taglio nella pausa tra fine frase (tE) e inizio frase seguente (tN): minimo di energia"""
    t=snap(tN-0.1,AUDIO_SRC,before=max(0.2,tN-tE-0.25),after=0.0)
    return t
def blend(a,b,al,out):
    if not os.path.exists(out): Image.blend(Image.open(a).convert('RGB'),Image.open(b).convert('RGB'),al).save(out)
    return out
def png(sid,card):
    return f'{OUT}/{sid}_{"n" if card is None else card}.png'
def build_states(a,b,sched):
    """sched: [(t_src, sid, card)] ordinati; restituisce [(png,durata)] che coprono [a,b]; cambi slide con dissolvenza 0,3 s"""
    ev=[(max(a,t),s,c) for t,s,c in sched if t<b]
    # il primo stato parte da a
    ev[0]=(a,ev[0][1],ev[0][2])
    states=[];
    for i,(t,s,c) in enumerate(ev):
        t_end=ev[i+1][0] if i+1<len(ev) else b
        p=png(s,c)
        if i>0 and ev[i-1][1]!=s:
            prev=png(ev[i-1][1],ev[i-1][2])
            fade=0.3
            for k,al in enumerate((0.25,0.5,0.75)):
                states.append((blend(prev,p,al,f'{ST}/bl_{os.path.basename(prev)[:-4]}__{os.path.basename(p)[:-4]}_{k}.png'),0.1))
            t=t+fade
        if t_end-t>0.001: states.append((p,t_end-t))
    # correggi: la durata totale deve essere b-a
    tot=sum(d for _,d in states)
    return states,tot
def prof_scene(name,a,b,sched,fin=0.4,fout=0.4,trans_in=False):
    out=f'{SC}/{name}.mkv'
    if os.path.exists(out+'.ok'): return out,_d(out)
    states,tot=build_states(a,b,sched)
    n=[max(1,round(d*FR)) for _,d in states]
    # adatta l'ultimo per avere esattamente round((b-a)*FR) fotogrammi
    want=round((b-a)*FR); n[-1]+=want-sum(n)
    lst=out+'.txt'
    with open(lst,'w') as f:
        for (p,d),k in zip(states,n):
            f.write(f"file '{p}'\nduration {k/FR:.5f}\n")
        f.write(f"file '{states[-1][0]}'\n")
    dur=want/FR
    cam="crop=185:139:849:338,scale=412:309:flags=lanczos,unsharp=5:5:0.7:3:3:0.0,eq=contrast=1.04:saturation=1.06:gamma=1.0,format=yuva420p"
    flt=(f"[1:v]{cam}[c0];[2:v]format=gray[m];[c0][m]alphamerge[cam];"
         f"[0:v]fps={FR},format=yuv420p[bg];[bg][cam]overlay=1428:148:shortest=1,format=yuv420p,"
         f"fade=t=in:st=0:d={fin}:color=white,fade=t=out:st={dur-fout:.3f}:d={fout}:color=white[v];"
         f"[1:a]highpass=f=75,afftdn=nr=7:nf=-48,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={dur-0.04:.3f}:d=0.04[a]")
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-ss',f'{a:.3f}','-t',f'{dur:.3f}','-i',SRC,'-loop','1','-i',B+'/mask.png',
        '-filter_complex',flt,'-map','[v]','-map','[a]','-frames:v',str(want),'-c:v','libx264','-preset','ultrafast','-crf','14','-pix_fmt','yuv420p','-r',str(FR),
        '-c:a','aac','-b:a','256k','-ar','48000','-t',f'{dur:.3f}',out])
    open(out+'.ok','w').write('1')
    return out,dur
