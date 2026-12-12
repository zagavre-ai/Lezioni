# -*- coding: utf-8 -*-
import json, os, subprocess, sys, numpy as np
FPS=30; SR=48000
K='/home/user/Lezioni/kit/'
def sh(c): subprocess.run(c,check=True)
def nfr(f):
    import hashlib
    cf='out/nfr_cache.json'; C=json.load(open(cf)) if os.path.exists(cf) else {}
    k=f+str(os.path.getsize(f))+str(int(os.path.getmtime(f)))
    if k in C: return C[k]
    v=nfr0(f); C[k]=v; json.dump(C,open(cf,'w')); return v
def nfr0(f):
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=nb_read_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip()
    return int(r)
def ordine():
    seq=['SG','COP','D0']
    for k,(a) in enumerate([['D1a','A2','D1b'],['D2a','A3','D2b'],['D3','A5'],['D4a','A6','D4b']],1):
        seq+=[f'T{k}']+a+[f'M{k}',f'S{k}',f'Q{k}']
    seq+=['GL','RF','MF','VF','SF','CI','CO']
    return seq
def path(n):
    return {'SG':'out/SG/pezzo.mp4','SF':'out/SF/pezzo.mp4'}.get(n,f'out/{n}/pezzo.mp4')
def prepara_sigle():
    for n,src in (('SG',K+'sigle/Sigla_Chimica_moda_15s.mp4'),('SF',K+'sigle/Sigla_finale_5s_con_avviso_diritti.mp4')):
        o=path(n)
        if os.path.exists(o): continue
        os.makedirs(os.path.dirname(o),exist_ok=True)
        sh(['ffmpeg','-v','error','-y','-i',src,'-vf','scale=1920:1080,fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',o])
def audio(f,n):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2)
    if os.path.basename(os.path.dirname(f)).startswith('D'): x=np.repeat(x[:,:1],2,axis=1)   # voce del docente: mono (il canale destro AAC può avere sbavature)
    L=int(round(n*SR/FPS)); 
    if len(x)<L: x=np.vstack([x,np.zeros((L-len(x),2),np.float32)])
    return x[:L]
def main(out='Chimica_Lez2_Parte1_1080p.mp4'):
    prepara_sigle(); seq=ordine(); frames={}; 
    for n in seq: frames[n]=nfr(path(n))
    with open('out/concat.txt','w') as f:
        for n in seq: f.write(f"file '{os.path.abspath(path(n))}'\n")
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','out/concat.txt','-an','-c:v','copy','out/video_only.mp4'])
    tot=sum(frames.values()); bus=np.zeros((int(round(tot*SR/FPS))+SR*3,2),np.float32)
    trans=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',K+'suoni/trans.wav','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2)
    t=0; tl=[]; starts={}
    for i,n in enumerate(seq):
        a=audio(path(n),frames[n]); s=int(round(t*SR/FPS)); bus[s:s+len(a)]+=a
        starts[n]=t/FPS; tl.append([n,round(t/FPS,3),round(frames[n]/FPS,3)]); t+=frames[n]
    # transizioni a ogni cambio di pezzo (tranne dopo la sigla iniziale: la copertina ha il suo jingle)
    for i in range(1,len(seq)):
        n=seq[i]; p=seq[i-1]; b=starts[n]
        if n in ('SF','CI'): continue
        off=b-0.2 if p.startswith('D') else (b-1.9 if p.startswith('M') else b-0.9)
        s=int(round(off*SR)); bus[s:s+len(trans)]+=trans
    tot_s=tot/FPS; bus=bus[:int(round(tot_s*SR))]
    np.save('out/bus.npy',bus)
    import wave
    json.dump(tl,open('out/timeline_raw.json','w'))
    print('durata',tot_s,'min',tot_s/60)
if __name__=='__main__': main()
