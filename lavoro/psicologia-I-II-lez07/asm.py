# -*- coding: utf-8 -*-
import sys,os,json,subprocess,numpy as np
W='/tmp/w';FPS=30;OV=9
ORDER=['SIGLA','COVER1','intro','ARGOMENTI',
 'TIT1','t1','AP1_APPROF','MAP1','MAP2','PIL1','Q1',
 'TIT2','t2a','t2b','AP2_APPROF','MAP3','PIL2','Q2',
 'TIT3','t3a','t3b','AP3_APPROF','MAP4','PIL3','Q3',
 'TIT4','t4','AP4_APPROF','PIL4','Q4',
 'end','GLOSSARIO','RIPASSO_FINALE','MAPF1','MAPF2','MAPF3','QV','SIGLAFIN','COMPINTRO','COMPITI']
def nfr(f): return int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
def pcm(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2)
if __name__=='__main__':
    N={k:nfr(f'{W}/sc/{k}.mkv') for k in ORDER};json.dump(N,open(f'{W}/asm_n.json','w'))
    start=[];t=0
    for i,k in enumerate(ORDER):
        start.append(t);t+=N[k]-(OV if i<len(ORDER)-1 else 0)
    TOT=t+ (OV if False else 0)
    # video: catena xfade
    ins=[];fc=[];prev='[0:v]';acc=N[ORDER[0]]
    for i,k in enumerate(ORDER):ins+=['-i',f'{W}/sc/{k}.mkv']
    for i in range(1,len(ORDER)):
        off=(acc-OV)/FPS;out=f'[x{i}]'
        fc.append(f'{prev}[{i}:v]xfade=transition=fade:duration={OV/FPS:.4f}:offset={off:.4f}{out}');prev=out;acc+=N[ORDER[i]]-OV
    open(f'{W}/asm_fc.txt','w').write(';'.join(fc))
    json.dump({'start':[s/FPS for s in start],'ordine':ORDER,'tot_frames':acc},open(f'{W}/asm_meta.json','w'))
    # audio
    A=np.zeros((acc+FPS*2)*1600,np.float32).reshape(-1,2) if False else np.zeros(((acc+60)*1600,2),np.float32)
    tr=pcm('/home/user/Lezioni/kit/suoni/trans.wav')[:int(0.9*48000)]*0.4
    fo=np.linspace(1,0,int(0.5*48000),dtype=np.float32);tr[-len(fo):]*=fo[:,None]
    for i,k in enumerate(ORDER):
        a=pcm(f'{W}/sc/{k}.mkv').copy()*(0.5 if k=='SIGLA' else 0.7079 if k in ('intro','t1','t2a','t2b','t3a','t3b','t4','end') else 1.0);o=int(start[i]/FPS*48000);n=int(OV/FPS*48000)
        if i>0: a[:n]*=np.linspace(0,1,n,dtype=np.float32)[:,None]
        if i<len(ORDER)-1: a[-n:]*=np.linspace(1,0,n,dtype=np.float32)[:,None]
        if k.startswith('MAP') or k=='COMPINTRO':
            bed=pcm('/home/user/Lezioni/kit/suoni/repaso.wav')*0.3
            bed=np.concatenate([bed,bed])
            ofs=len(a)-int(5.6*48000) if k.startswith('MAP') else 0
            ofs=max(ofs,0);m=min(len(bed),len(a)-ofs);a[ofs:ofs+m]+=bed[:m]
        A[o:o+len(a)]+=a[:len(A)-o]
        if i>0:
            ts=int((start[i]/FPS-0.15)*48000)
            if k not in ('COMPITI',): A[ts:ts+len(tr)]+=tr
    A=A[:int(acc/FPS*48000)]
    A.astype(np.float32).tofile(f'{W}/asm_audio.f32')
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','2','-i',f'{W}/asm_audio.f32','-af','loudnorm=I=-16:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(r[r.rindex('{'):]);print('LUFS in',j['input_i'],'TP',j['input_tp'])
    json.dump(j,open(f'{W}/asm_loud.json','w'))
