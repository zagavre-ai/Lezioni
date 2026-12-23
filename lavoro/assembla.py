# Assembla una Parte: segmenti (0,4 s di testa e coda) -> dissolvenze di 0,4 s + trans.wav -> audio -16 LUFS -> mp4 1080p
import json,os,subprocess,sys,wave,numpy as np
from lezione import *
SR=48000;FPS=30;PAD=12   # PAD in fotogrammi
SC=f'{W}/sc';PR=f'{W}/prof'
def sh(c,**k): 
    r=subprocess.run(c,capture_output=True,text=True,**k)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit(1)
    return r
def nframes(f):
    o=sh(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',f]).stdout.strip()
    return int(o)
def rd_stereo(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    return x.reshape(-1,2)
def prep_sigla(src,dst):
    if os.path.exists(dst): return dst
    sh(['ffmpeg','-v','error','-y','-i',src,'-vf',f'fps=30,tpad=start_duration=0.4:stop_duration=0.4:start_mode=clone:stop_mode=clone,format=yuv420p','-af','adelay=400|400,apad=pad_dur=0.4','-c:v','libx264','-preset','veryfast','-crf','16','-c:a','pcm_s16le','-ar','48000',dst])
    return dst
def lista_parte(parte):
    S_=json.load(open(f'{W}/struttura.json')); seq=[s for s in S_['SEQ'] if s[0]==parte]; out=[]
    for _,tipo,i in seq:
        if tipo=='sigla': out.append(('sigla',prep_sigla(SIGLA,f'{SC}/seg_sigla.mkv')))
        elif tipo=='fine': out.append(('FIN',prep_sigla(SIGLA_FIN,f'{SC}/seg_siglafin.mkv')))
        elif tipo=='prof': out.append((i,f'{PR}/pezzo_{i[1:]}.mkv'))
        elif tipo=='ponte': out.append(('B1',f'{SC}/seg_B1.mkv'))
        elif tipo=='compiti': out.append(('CI',f'{SC}/seg_CI.mkv')); out.append(('CMP',f'{SC}/seg_CMP.mkv'))
        else: out.append((i,f'{SC}/seg_{i}.mkv'))
    return out
def assembla(parte,out):
    L=lista_parte(parte); nf=[nframes(f) for _,f in L]
    # tempi (in fotogrammi) di inizio di ogni segmento
    X=[0]
    for k in range(1,len(L)): X.append(X[-1]+nf[k-1]-PAD)
    tot=X[-1]+nf[-1]
    tl=[]
    for k,(n,f) in enumerate(L): tl.append([n,round(X[k]/FPS,3),round(((X[k+1] if k+1<len(L) else tot)-X[k])/FPS,3)])
    # ---- audio ----
    A=np.zeros((tot,SR//FPS,2),np.float32).reshape(-1,2) if False else np.zeros((int(round(tot/FPS*SR))+SR,2),np.float32)
    tr=rd_stereo(f'{SUONI}/trans.wav')[:int(1.0*SR)]*0.6; tr[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
    for k,(n,f) in enumerate(L):
        x=rd_stereo(f); i0=int(round(X[k]/FPS*SR)); m=min(len(x),len(A)-i0)
        w=np.ones(len(x),np.float32)
        d=int(0.4*SR)
        if k>0: w[:d]=np.linspace(0,1,d)
        if k<len(L)-1: w[-d:]=np.linspace(1,0,d)
        A[i0:i0+m]+=x[:m]*w[:m,None]
        if k>0:
            j=int(round(X[k]/FPS*SR))-int(0.3*SR); j=max(0,j); A[j:j+len(tr)]+=tr[:max(0,len(A)-j)]
    A=A[:int(round(tot/FPS*SR))]
    wf=f'{W}/audio_P{parte}.f32'; open(wf,'wb').write(A.astype(np.float32).tobytes()); IN=['-f','f32le','-ar',str(SR),'-ac','2']
    # loudnorm a due passate
    m=sh(['ffmpeg','-v','info']+IN+['-i',wf,'-af','loudnorm=I=-16:TP=-2.0:LRA=11:print_format=json','-f','null','-']).stderr
    j=json.loads(m[m.rfind('{'):m.rfind('}')+1]); print('audio prima',j['input_i'],j['input_tp'])
    af=f"loudnorm=I=-16:TP=-2.0:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    wn=f'{W}/audio_P{parte}_n.wav'; sh(['ffmpeg','-v','error','-y']+IN+['-i',wf,'-af',af,'-ar','48000','-c:a','pcm_s16le',wn])
    # ---- video: corpi + dissolvenze ----
    parts=[];fc=[];ins=[]
    for k,(n,f) in enumerate(L): ins+=['-i',f]
    lab=[]
    for k in range(len(L)):
        a=PAD if k>0 else 0; b=nf[k]-PAD if k<len(L)-1 else nf[k]
        outs=['a']+(['b'] if k<len(L)-1 else [])+(['c'] if k>0 else [])
        fc.append(f'[{k}:v]split={len(outs)}'+''.join(f'[s{k}{o}]' for o in outs))
        fc.append(f'[s{k}a]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[b{k}]')
        lab.append(f'[b{k}]')
        if k<len(L)-1:
            fc.append(f'[s{k}b]trim=start_frame={nf[k]-PAD}:end_frame={nf[k]},setpts=PTS-STARTPTS,fps=30[t{k}]')
        if k>0:
            fc.append(f'[s{k}c]trim=start_frame=0:end_frame={PAD},setpts=PTS-STARTPTS,fps=30[h{k}]')
    seq=[]
    for k in range(len(L)):
        seq.append(f'[b{k}]')
        if k<len(L)-1:
            fc.append(f'[t{k}][h{k+1}]xfade=transition=fade:duration=0.4:offset=0,format=yuv420p[j{k}]'); seq.append(f'[j{k}]')
    fc.append(''.join(seq)+f'concat=n={len(seq)}:v=1:a=0[vo]')
    fcf=f'{W}/fc_P{parte}.txt'; open(fcf,'w').write(';\n'.join(fc))
    cmd=['ffmpeg','-v','error','-y']+ins+['-i',wn,'-filter_complex_script',fcf,'-map','[vo]','-map',f'{len(L)}:a','-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-frames:v',str(tot),out]
    sh(cmd)
    json.dump(tl,open(f'{W}/timeline_P{parte}.json','w'))
    return tl,tot/FPS
if __name__=='__main__':
    p=int(sys.argv[1]); out=sys.argv[2]
    tl,d=assembla(p,out); print('durata',round(d,2),'s; scene',len(tl))
