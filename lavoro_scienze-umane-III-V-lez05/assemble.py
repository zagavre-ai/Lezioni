import sys,os,json,subprocess,numpy as np,re
sys.path.insert(0,'/home/user/work/b')
PCS='/home/user/work/pieces';SR=48000;OV=0.4
SUO='/home/user/Lezioni/kit/suoni/'
def probe(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def pcm(p,ss=None,t=None):
    c=['ffmpeg','-v','error']+(['-ss','%.4f'%ss] if ss is not None else [])+(['-t','%.4f'%t] if t else [])+['-i',p,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2)
def lufs(x):
    p=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
    m=re.search(r'Integrated loudness:\s+I:\s+(-?[\d.]+) LUFS',p.replace('\n',' '))
    return float(m.group(1)) if m else None
SEQ=['SIGLA','COVER','INTRO','TIT1','A1','AP1','MAP1','MAP2','PIL1','QUIZ1','TIT2','A2','AP2','PIL2','QUIZ2','TIT3','A3','AP3','MAP3','PIL3','QUIZ3','TIT4','A4','AP4','MAP4','PIL4','QUIZ4','GLOSS','RIP','MAPF','VERIFICA','SIGLA_FIN','COMPITI_I','COMPITI']
def info():
    prof=json.load(open(PCS+'/prof.json'));I={}
    for k in SEQ:
        if k=='SIGLA': I[k]=dict(video='/home/user/work/sigla.mp4',dur=probe('/home/user/work/sigla.mp4'),sigla=True)
        elif k=='SIGLA_FIN': p='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4';I[k]=dict(video=p,dur=probe(p),sigla=True)
        elif k in prof: I[k]=dict(video=prof[k]['video'],dur=probe(prof[k]['video']),p0=prof[k]['p0'],prof=True)
        else:
            j=json.load(open('%s/%s.json'%(PCS,k)));I[k]=dict(video=j['video'],dur=probe(j['video']),audio=j.get('audio',[]))
    return I
def run(final,voicegain=True):
    I=info();st=0.0;starts={}
    for i,k in enumerate(SEQ):
        starts[k]=st;st+=I[k]['dur']-(OV if i<len(SEQ)-1 else 0)
    total=st
    # --- audio
    A=np.zeros((int((total+2)*SR),2),np.float32)
    def put(x,t,fade=0.03,g=1.0):
        x=x.copy()*g;n=int(fade*SR)
        if len(x)>2*n:
            x[:n]*=np.linspace(0,1,n)[:,None];x[-n:]*=np.linspace(1,0,n)[:,None]
        i=int(round(t*SR));A[i:i+len(x)]+=x[:len(A)-i]
    prof48='/home/user/work/prof48.wav'
    for i,k in enumerate(SEQ):
        d=I[k];t0=starts[k]
        if d.get('prof'): put(pcm(prof48,d['p0'],d['dur']),t0,0.04)
        elif d.get('sigla'): 
            x=pcm(d['video']);l=lufs(x);g=10**((-16-l)/20) if l and l>-70 else 1
            put(x,t0,0.02,min(g,3.0))
        else:
            for w,tt,g in d['audio']:
                if not w or not os.path.exists(w): continue
                x=pcm(w)
                if '/vox/' in w:
                    l=lufs(x);gg=10**((-16-l)/20) if l else 1;put(x,t0+tt,0.03,gg)
                else: put(x,t0+tt,0.01,g)
        if i>0: put(pcm(SUO+'trans.wav'),t0-0.15,0.01,0.8)
    return I,starts,total,A
def finish(A,total,out_wav):
    A=A[:int(total*SR)]
    l=lufs(A);print('LUFS mix',l);g=10**((-16-l)/20)
    for it in range(3):
        B=A*g
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','aresample=192000,alimiter=limit=0.86:attack=2:release=50:level=disabled,aresample=48000','-c:a','pcm_s16le',out_wav],input=B.astype(np.float32).tobytes(),check=True)
        r=subprocess.run(['ffmpeg','-hide_banner','-i',out_wav,'-af','ebur128=peak=true','-f','null','-'],capture_output=True).stderr.decode().replace('\n',' ')
        li=float(re.search(r'Integrated loudness:\s+I:\s+(-?[\d.]+) LUFS',r).group(1));tp=float(re.search(r'True peak:\s+Peak:\s+(-?[\d.]+) dBFS',r).group(1))
        print('it',it,'LUFS',li,'TP',tp)
        if abs(li+16)<0.25: break
        g*=10**((-16-li)/20)
    return li,tp
def video(I,starts,final_noaudio):
    ins=[];fc=[];prev='[0:v]'
    for k in SEQ: ins+=['-i',I[k]['video']]
    n=len(SEQ)
    for i in range(1,n):
        off=starts[SEQ[i]]
        out='[v%d]'%i if i<n-1 else '[vout]'
        fc.append('%s[%d:v]xfade=transition=fade:duration=%.2f:offset=%.3f%s'%(prev,i,OV,off,out));prev=out
    fs='/home/user/work/fc.txt';open(fs,'w').write(';\n'.join(fc))
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex_script',fs,'-map','[vout]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-an',final_noaudio],check=True)
if __name__=='__main__':
    I,starts,total,A=run(None)
    finish(A,total,'/home/user/work/mix.wav')
    json.dump({'starts':starts,'total':total,'dur':{k:I[k]['dur'] for k in SEQ}},open('/home/user/work/plan.json','w'),indent=1)
    print('total',total/60)
    if len(sys.argv)>1 and sys.argv[1]=='video':
        video(I,starts,'/home/user/work/video_noaudio.mp4')
        subprocess.run(['ffmpeg','-v','error','-y','-i','/home/user/work/video_noaudio.mp4','-i','/home/user/work/mix.wav','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','/home/user/work/final.mp4'],check=True)
        print('FINAL fatto')
