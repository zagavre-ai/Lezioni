import json,subprocess,os,sys
W='/home/user/w/';B=W+'build/';VOX=W+'scambio/scienze-umane-III-V-lez15/vox/';SND=W+'kit/kit/suoni/'
SIG=W+'kit/scambio/mazzotti/sigle/Sigla_Scienze_umane_15s.mp4';SIGF=W+'kit/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def sh(c): subprocess.run(c,check=True)
P=[]  # (nome, video, own_audio(bool), [(wav,offset,gain_db)])
P.append(('SIGLA',SIG,True,[]))
P.append(('CV',B+'anim_CV.mp4',False,[(VOX+'BENV.wav',1.0,0)]))
P.append(('CVP',B+'prof/N0.mkv',True,[]))
for i in range(1,5):
    P.append((f'T{i}',B+f'tools/letteratura_spagnolo/schede/T{i}.mp4',False,[(SND+'titolo.wav',0,0)]))
    P.append((f'N{i}',B+f'prof/N{i}.mkv',True,[]))
    P.append((f'A{i}',B+f'anim_A{i}.mp4',False,[(VOX+f'A{i}_APPROF.wav',1.5,0)]))
    P.append((f'R{i}',B+f'tools/letteratura_spagnolo/schede/R{i}.mp4',False,[(SND+'repaso.wav',0,0),(VOX+f'P{i}_RIPASSO.wav',1.2,0)]))
    P.append((f'Q{i}',B+f'tools/letteratura_spagnolo/schede/Q{i}.mp4',False,[(SND+'quiz.wav',0.5,0)]))
S=B+'tools/letteratura_spagnolo/schede/'
P+= [('GL',B+'anim_GL.mp4',False,[(VOX+'GLOSSARIO.wav',1.5,0)]),
     ('RF',S+'RF.mp4',False,[(SND+'repaso.wav',0,0),(VOX+'RIPASSO_FIN.wav',1.0,0)]),
     ('MAP',B+'anim_MAP.mp4',False,[(VOX+'MAPPA.wav',1.0,0)]),
     ('VER',S+'VER.mp4',False,[(SND+'quiz.wav',0.5,0),(VOX+'VERIFICA.wav',1.0,0)]),
     ('SIGF',SIGF,True,[(SND+'finale.wav',0,-6)]),
     ('CI',S+'COMPITI.mp4',False,[(SND+'titolo.wav',0,0)]),
     ('CP',B+'anim_CP.mp4',False,[(VOX+'COMPITI.wav',1.0,0)])]
if len(sys.argv)>1: P=[p for p in P if p[0] not in sys.argv[1].split(',')]  # escludi pezzi (prova)
os.makedirs(B+'asm',exist_ok=True);X=0.5
D=[];AU=[]
for k,(n,v,own,ex) in enumerate(P):
    d=dur(v);D.append(d)
    ins=[];fl=[];lab=[]
    c=['ffmpeg','-y','-v','error']
    idx=0
    if own: c+=['-i',v];fl.append(f'[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,volume='+str({'SIGLA':-3,'SIGF':-3}.get(n,0))+'dB[o]');lab.append('[o]');idx+=1
    for j,(w,off,g) in enumerate(ex):
        c+=['-i',w];fl.append(f'[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(off*1000)}|{int(off*1000)}[e{j}]');lab.append(f'[e{j}]');idx+=1
    out=B+f'asm/a_{n}.wav'
    if not lab: fl.append(f'anullsrc=r=48000:cl=stereo[o]');lab=['[o]'];c+=[]
    fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0:duration=longest,atrim=0:{d:.4f},apad=whole_dur={d:.4f}[m]')
    c+=['-filter_complex',';'.join(fl),'-map','[m]','-ar','48000','-ac','2','-c:a','pcm_s16le',out]
    sh(c);AU.append(out)
# transizioni video
cl=[];tm=[];t=0.0;starts=[]
for k,(n,v,own,ex) in enumerate(P):
    starts.append(t);t+=D[k]-(X if k<len(P)-1 else 0)
total=t+ (X if False else 0)
lst=[]
for k,(n,v,own,ex) in enumerate(P):
    a=X if k>0 else 0;b=D[k]-(X if k<len(P)-1 else 0)
    lst.append(f"file '{v}'\ninpoint {a:.4f}\noutpoint {b:.4f}")
    if k<len(P)-1:
        xf=B+f'asm/x_{n}.mkv'
        sh(['ffmpeg','-y','-v','error','-ss',f'{D[k]-X:.4f}','-t',f'{X}','-i',v,'-t',f'{X}','-i',P[k+1][1],'-filter_complex',f'[0:v]fps=30,format=yuv420p,setpts=PTS-STARTPTS[a];[1:v]fps=30,format=yuv420p,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration={X}:offset=0,format=yuv420p[v]','-map','[v]','-r','30','-c:v','libx264','-preset','veryfast','-crf','14',xf])
        lst.append(f"file '{xf}'")
open(B+'asm/list.txt','w').write('\n'.join(lst))
# audio master
c=['ffmpeg','-y','-v','error'];fl=[];lab=[]
for k,a in enumerate(AU):
    c+=['-i',a];st=starts[k]
    f=f'[{k}:a]'
    if k>0: f+=f'afade=t=in:d={X},'
    if k<len(AU)-1: f+=f'afade=t=out:st={D[k]-X:.3f}:d={X},'
    f+=f'adelay={int(st*1000)}|{int(st*1000)}[a{k}]';fl.append(f);lab.append(f'[a{k}]')
n=len(AU)
for k in range(1,n):
    c+=['-i',SND+'trans.wav'];st=max(0,starts[k]-0.3)
    fl.append(f'[{n+k-1}:a]aformat=channel_layouts=stereo,aresample=48000,volume=-4dB,adelay={int(st*1000)}|{int(st*1000)}[t{k}]');lab.append(f'[t{k}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0:duration=longest,atrim=0:{total:.4f},alimiter=limit=0.70:attack=2:release=50:level=disabled[m]')
c+=['-filter_complex',';'.join(fl),'-map','[m]','-ar','48000','-c:a','pcm_s16le',B+'asm/master.wav']
sh(c)
json.dump({'pezzi':[[n,round(starts[k],3),round(D[k],3)] for k,(n,*_) in enumerate(P)],'totale':total},open(B+'asm/timeline_pezzi.json','w'))
print('totale',total)
