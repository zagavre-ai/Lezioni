import sys,os,json,subprocess,numpy as np
sys.path.insert(0,'/tmp/w/build')
from lib import sh,durata
W='/tmp/w/build'; SR=48000; FPS=30; H=15
def nbf(p): return int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip() or round(durata(p)*FPS))
def pcm(p):
    d=subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-ac','2','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(d,np.int16).reshape(-1,2).astype(np.float32)/32768
def encv(src,vf,out,pad=False):
    pre='tpad=start_duration=0.5:stop_duration=0.5:start_mode=clone:stop_mode=clone,' if pad else ''
    sh(['ffmpeg','-v','error','-y','-i',src,'-an','-vf',f'{pre}fps=30,scale=1920:1080:flags=lanczos,format=yuv420p,{vf}','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-video_track_timescale','30000',out])
def assembla(pezzi,out,gain_db=None):
    """pezzi: [(nome,file,pad)] -> out mp4; ritorna timeline [[nome,inizio_s,durata_s]]"""
    os.makedirs(W+'/seg',exist_ok=True); n=len(pezzi); N=[]; segs=[]
    for i,(nm,f,pad) in enumerate(pezzi):
        k=nbf(f)+(30 if pad else 0); N.append(k)
    for i,(nm,f,pad) in enumerate(pezzi):
        a=0 if i==0 else H; b=N[i]-(0 if i==n-1 else H)
        bo=f'{W}/seg/b{i:03d}.mp4'
        if not os.path.exists(bo): encv(f,f'trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS',bo,pad)
        segs.append(bo)
        if i<n-1:
            tl=f'{W}/seg/t{i:03d}.mp4'; hd=f'{W}/seg/h{i+1:03d}.mp4'; jo=f'{W}/seg/j{i:03d}.mp4'
            if not os.path.exists(jo):
                encv(f,f'trim=start_frame={N[i]-H}:end_frame={N[i]},setpts=PTS-STARTPTS',tl,pad)
                encv(pezzi[i+1][1],f'trim=start_frame=0:end_frame={H},setpts=PTS-STARTPTS',hd,pezzi[i+1][2])
                sh(['ffmpeg','-v','error','-y','-i',tl,'-i',hd,'-filter_complex',f'[0:v][1:v]xfade=transition=fade:duration={H/FPS}:offset=0,format=yuv420p[o]','-map','[o]','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-video_track_timescale','30000',jo])
            segs.append(jo)
    lst=W+'/seg/list.txt'; open(lst,'w').write(''.join(f"file '{s}'\n" for s in segs))
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',W+'/seg/video.mp4'])
    # audio
    tot=sum(N)-H*(n-1); y=np.zeros((int(tot/FPS*SR)+SR,2),np.float32); pos=0; tl=[]
    tr=pcm('/home/user/Lezioni/kit/suoni/trans.wav')
    fi=np.linspace(0,1,int(H/FPS*SR),dtype=np.float32)[:,None]**0.5
    prev=None; F=0
    for i,(nm,f,pad) in enumerate(pezzi):
        a=pcm(f)
        if pad: z=np.zeros((SR//2,2),np.float32); a=np.concatenate([z,a,z])
        need=int(N[i]/FPS*SR); a=a[:need] if len(a)>=need else np.concatenate([a,np.zeros((need-len(a),2),np.float32)])
        hs=int(H/FPS*SR); st=int(F/FPS*SR)
        tl.append([nm,round(F/FPS,3),round((N[i])/FPS,3)])
        if i==0: y[st:st+len(a)-hs]+=a[:len(a)-hs]
        else:
            y[st:st+hs]+=a[:hs]*fi+ (prev*(1-fi)[::1] if prev is not None else 0)
            y[st+hs:st+len(a)-(0 if i==n-1 else hs)]+=a[hs:len(a)-(0 if i==n-1 else hs)]
            ts=max(0,st-int(0.3*SR)); m=tr[:len(y)-ts]; y[ts:ts+len(m),0]+=m[:,0]*0.9;y[ts:ts+len(m),1]+=m[:,1]*0.9
        prev=a[len(a)-hs:]
        F+=N[i]-H
    y=y[:int(tot/FPS*SR)]
    np.save(W+'/seg/audio.npy',y)
    # loudness
    wav=W+'/seg/audio.wav'; 
    import wave
    def scrivi(arr):
        with wave.open(wav,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(arr,-1,1)*32767).astype(np.int16).tobytes())
    scrivi(y)
    if gain_db is None:
        r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',wav,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
        I=float(r[r.rfind('I:'):].split('I:')[1].split('LUFS')[0]); gain_db=-16-I
        print('LUFS grezzo',I,'gain',gain_db)
    y=y*(10**(gain_db/20)); y=np.tanh(y*0.9)/0.9 if np.abs(y).max()>0.89 else y; scrivi(y)
    sh(['ffmpeg','-v','error','-y','-i',W+'/seg/video.mp4','-i',wav,'-c:v','copy','-af','alimiter=limit=0.5:attack=5:release=60:level=disabled','-c:a','aac','-b:a','192k','-ar','48000','-shortest',out])
    return tl,gain_db
