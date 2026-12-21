import json, os, subprocess, sys, numpy as np, math
from lib import *
SR=48000
jobs={j['name']:j for j in json.load(open('jobs.json'))}
K='/home/user/Lezioni/kit/'
SIGLA='/home/user/work/sm/scambio/mazzotti/sigle/Sigla_Scienze_umane_15s.mp4'
FIN=K+'sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
ORDER=['SIGLA','COVER','P0','ARGS']
for k in range(1,5): ORDER+=[f'TIT{k}',f'A{k}',f'APP{k}',f'PIL{k}',f'QUIZ{k}']
ORDER+=['GLOSS','RIPFIN','VERIF','FINE','COMPINTRO','COMPITI']
def rd(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
def norm_clip(name):
    """clip video 1920x1080 30fps senza audio, con dissolvenze; restituisce (file,durata)"""
    out=f'fc/{name}.mp4'
    if name in('SIGLA','FINE'):
        src=SIGLA if name=='SIGLA' else FIN
        if not os.path.exists(out):
            subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-an','-vf','scale=1920:1080:flags=lanczos,fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19',out],check=True)
        return out
    if os.path.exists(out): return out
    D=None
    if name in('P0','A1','A2','A3','A4'):
        os.link(f'clips/{name}.mp4',out); return out
    j=jobs[name]; D=j['dur']
    fades=f"fade=t=in:st=0:d=0.3,fade=t=out:st={D-0.3:.4f}:d=0.3"
    if j['kind']=='card':
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'sc/{name}.mp4','-vf',f'scale=1920:1080:flags=lanczos,fps=30,{fades},format=yuv420p','-t',f'{D:.4f}','-c:v','libx264','-preset','veryfast','-crf','18',out],check=True)
    else:
        st=j['states']; parts=[]
        for k,(t,n) in enumerate(st):
            dd=(st[k+1][0] if k+1<len(st) else D)-t; pf=f'fc/{name}_{k}.mp4'
            subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',f'sc/{n}.png','-frames:v',str(round(dd*30)),'-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-r','30',pf],check=True); parts.append(pf)
        open(f'fc/{name}.txt','w').write('\n'.join(f"file '/home/user/work/b/{p}'" for p in parts))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'fc/{name}.txt','-vf',fades+',format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-r','30',out],check=True)
    return out
def clipdur(name):
    return dur(f'fc/{name}.mp4')
if __name__=='__main__':
    os.makedirs('fc',exist_ok=True)
    for n in ORDER: norm_clip(n)
    D={n:clipdur(n) for n in ORDER}
    # concat video
    open('fc/list.txt','w').write('\n'.join(f"file '/home/user/work/b/fc/{n}.mp4'" for n in ORDER))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','fc/list.txt','-c','copy','video_only.mp4'],check=True)
    # audio
    starts={};t=0
    for n in ORDER: starts[n]=t;t+=D[n]
    N=int(round(t*SR))+SR;A=np.zeros(N,np.float32)
    def put(x,t0,g=1.0,fade=0.03):
        x=x.copy()
        k=int(fade*SR)
        if k>0 and len(x)>2*k: x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k)
        i=int(round(t0*SR)); A[i:i+len(x)]+=x[:N-i]*g
    trans=rd(K+'suoni/trans.wav'); jing={k:rd(K+f'suoni/{k}.wav') for k in ['titolo','repaso','quiz','finale']}
    for n in ORDER:
        s=starts[n]
        if n in('SIGLA',): x=rd(SIGLA); put(x,s,0.8/np.max(np.abs(x)),0.0); continue
        if n=='FINE': x=rd(FIN); put(x,s,0.8/np.max(np.abs(x)),0.0); continue
        if n in('P0','A1','A2','A3','A4'):
            put(rd(f'aud/{n}.wav'),s+(0 if n=='P0' else 0) ,1.0,0.0)
            # il pezzo parte 'lead' prima della prima parola: audio dal pezzo, trans sotto
            put(trans,s,0.45 if n!='P0' else 0.25,0.0)
            continue
        put(trans,max(0,s-1.2) if n.startswith('TIT') else s,0.5,0.0)
        j=jobs[n]
        if j.get('voice') and os.path.exists(f"vn/{j['voice'][0]}.wav"):
            put(rd(f"vn/{j['voice'][0]}.wav"),s+j['voice'][1])
        if j.get('jingle'): put(jing[j['jingle'][0]],s+j['jingle'][1],0.8,0.0)
    # trasformazione: nessun clipping
    pk=np.max(np.abs(A)); print('picco',pk)
    json.dump(dict(starts=starts,D=D,total=t),open('timeline_raw.json','w'))
    import wave
    w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(A,-1,1)*32767).astype(np.int16).tobytes());w.close()
    print('totale',t)
