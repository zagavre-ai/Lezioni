# -*- coding: utf-8 -*-
# Montaggio finale: dissolvenza video 0.35 s + dissolvenza audio + trans.wav a ogni cambio di pezzo
import json,subprocess,sys,os
W='/work/out'; XT=0.35; PADP=0.4
P=json.load(open(W+'/pezzi.json'))
def durata(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
for p in P:
    p['dur']=durata(p['file'])
    p['pad']=PADP if p['tipo']=='prof' else 0.0
    p['len']=p['dur']+2*p['pad']
n=len(P); ins=[];fc=[]
for i,p in enumerate(P):
    ins+=['-i',p['file']]
    v=f'[{i}:v]fps=30,scale=1920:1080,setsar=1,format=yuv420p'
    if p['pad']: v+=f',tpad=start_duration={p["pad"]}:start_mode=clone:stop_duration={p["pad"]}:stop_mode=clone'
    fc.append(v+f',settb=AVTB,setpts=PTS-STARTPTS[v{i}]')
    a=f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo'
    if p['pad']: a+=f',adelay={int(p["pad"]*1000)}|{int(p["pad"]*1000)},apad=pad_dur={p["pad"]}'
    fc.append(a+f',atrim=0:{p["len"]:.4f},asetpts=PTS-STARTPTS[a{i}]')
# video
cum=0; lab='[v0]'; marks=[]
for i in range(1,n):
    cum+=P[i-1]['len']; off=cum-i*XT
    fc.append(f'{lab}[v{i}]xfade=transition=fade:duration={XT}:offset={off:.4f}[x{i}]'); lab=f'[x{i}]'; marks.append(off)
fc.append(f'{lab}null[vout]')
lab='[a0]'
for i in range(1,n):
    fc.append(f'{lab}[a{i}]acrossfade=d={XT}:c1=tri:c2=tri[y{i}]'); lab=f'[y{i}]'
tot=sum(p['len'] for p in P)-(n-1)*XT
# trans.wav a ogni cambio (metto lo scatto al centro della dissolvenza)
ins+=['-i','/home/user/Lezioni/kit/suoni/trans.wav']; ti=n
fc.append(f'[{ti}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.7,asplit={len(marks)}'+''.join(f'[t{k}]' for k in range(len(marks))))
for k,m in enumerate(marks): fc.append(f'[t{k}]adelay={int(max(0,m-0.05)*1000)}|{int(max(0,m-0.05)*1000)}[d{k}]')
fc.append(f'{lab}'+''.join(f'[d{k}]' for k in range(len(marks)))+f'amix=inputs={len(marks)+1}:normalize=0:dropout_transition=0,atrim=0:{tot:.3f}[aout]')
json.dump(dict(marks=marks,tot=tot,P=P),open(W+'/assembla_meta.json','w'),indent=1)
open(W+'/graph.txt','w').write(';\n'.join(fc))
out=sys.argv[1] if len(sys.argv)>1 else W+'/lezione_grezza.mp4'
cmd=['ffmpeg','-v','error','-y']+ins+['-filter_script:v','/dev/null'] if False else ['ffmpeg','-v','error','-y']+ins+['-filter_complex_script',W+'/graph.txt','-map','[vout]','-map','[aout]','-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out]
print('durata prevista %.1f s (%.1f min), %d pezzi'%(tot,tot/60,n),flush=True)
r=subprocess.run(cmd,capture_output=True,text=True)
if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
print('fatto',out)
