import json, os, subprocess, sys, wave, numpy as np
from kore import *
D_OV=9   # frame di sovrapposizione (0,3 s)
KIT='/home/user/Lezioni/kit/sigle/'
SIGM='/work/kit/scambio/caputi/sigle/Sigla_Laboratori_enogastronomici_cucina_15s.mp4'
def nfr(f):
    return int(subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
def prep_kit(name,src):
    v=f'out/{name}_v.mp4';a=f'out/{name}_a.wav'
    if not os.path.exists(v):
        subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-an','-vf','scale=1920:1080:flags=lanczos,fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','12',v],check=True)
        subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vn','-ac','1','-ar','48000',a],check=True)
ORDER=['SIG','COP','PROF0','ARGS']
for k in range(1,7): ORDER+=[f'T{k}',f'PROF{k}',f'AP{k}',f'P{k}',f'Q{k}']
ORDER+=['GL','RF','FT','FIN','SIGF']
def main(final=False):
    prep_kit('SIG',SIGM);prep_kit('SIGF',KIT+'Sigla_finale_5s_con_avviso_diritti.mp4')
    info=[];t=0.0
    for i,n in enumerate(ORDER):
        v=f'out/{n}_v.mp4'
        if not os.path.exists(v):print('MANCA',n);sys.exit(1)
        f=nfr(v);info.append({'n':n,'f':f,'start_f':0})
    # tempi (frame)
    pos=0
    for i,p in enumerate(info):
        p['start_f']=pos;pos+=p['f']-(D_OV if i<len(info)-1 else 0)
    total_f=pos+D_OV*0  # ultimo pezzo intero
    total_f=info[-1]['start_f']+info[-1]['f']
    json.dump(info,open('out/timeline_frames.json','w'))
    # ---- video: segmenti
    os.makedirs('out/seg',exist_ok=True);lst=[]
    for i,p in enumerate(info):
        n=p['n'];f=p['f'];a=D_OV if i>0 else 0;b=D_OV if i<len(info)-1 else 0
        seg=f'out/seg/{n}_body.mp4'
        if not os.path.exists(seg+'.ok'):
            subprocess.run(['ffmpeg','-v','error','-y','-i',f'out/{n}_v.mp4','-vf',f'select=between(n\\,{a}\\,{f-b-1}),setpts=N/30/TB','-frames:v',str(f-a-b),'-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-r','30','-an',seg],check=True);open(seg+'.ok','w').write('1')
        lst.append(os.path.abspath(seg))
        if i<len(info)-1:
            m=info[i+1]['n'];tr=f'out/seg/{n}__{m}.mp4'
            if not os.path.exists(tr+'.ok'):
                subprocess.run(['ffmpeg','-v','error','-y','-i',f'out/{n}_v.mp4','-i',f'out/{m}_v.mp4','-filter_complex',f'[0:v]select=gte(n\\,{f-D_OV}),setpts=N/30/TB[a];[1:v]select=lt(n\\,{D_OV}),setpts=N/30/TB[b];[a][b]xfade=transition=fade:duration=0.3:offset=0,format=yuv420p[v]','-map','[v]','-frames:v',str(D_OV),'-c:v','libx264','-preset','veryfast','-crf','12','-r','30','-an',tr],check=True);open(tr+'.ok','w').write('1')
            lst.append(os.path.abspath(tr))
    open('out/lista.txt','w').write(''.join(f"file '{x}'\n" for x in lst))
    # ---- audio
    SRr=SR;tot=int(total_f/30*SRr)+SRr
    A=np.zeros(tot,np.float32);gprof=json.load(open('out/gain_prof.json'))['g'] if os.path.exists('out/gain_prof.json') else 1.0
    fo=int(0.3*SRr)
    for i,p in enumerate(info):
        x=load(f'out/{p["n"]}_a.wav')
        if p['n'].startswith('PROF'):x=x*gprof
        s=int(p['start_f']/30*SRr)
        if i>0:x[:fo]*=np.sin(np.linspace(0,np.pi/2,fo))   # entra
        if i<len(info)-1:x[-fo:]*=np.cos(np.linspace(0,np.pi/2,fo))[:len(x[-fo:])]
        A[s:s+len(x)]+=x
    tr=load(SND+'trans.wav')[:int(0.9*SRr)]*10**(-6/20);f2=int(0.05*SRr);tr[:f2]*=np.linspace(0,1,f2);tr[-f2:]*=np.linspace(1,0,f2)
    for i,p in enumerate(info[:-2]):
        nxt=info[i+1]['n'];B=info[i+1]['start_f']/30
        if nxt.startswith('PROF'): s=B-0.9
        else: s=B-0.15
        if p['n']=='SIG' : pass
        j=int(s*SRr);A[j:j+len(tr)]+=tr
    savewav('out/mix_raw.wav',A[:int(total_f/30*SRr)])
    print('frames',total_f,'durata',total_f/30)
if __name__=='__main__':main()
