# Assemblaggio di una Parte: dissolvenza 0,3 s + trans.wav a ogni cambio di pezzo; una sola codifica finale.
import sys,os,json,subprocess,re
sys.path.insert(0,'/home/user/Lezioni/lavoro/lez07')
from scene_piano import P1,P2,PROF_SLIDES
KIT='/home/user/Lezioni/kit/'
X=0.3; Y=1.2; PN='/work/pn'; JN='/work/join'; os.makedirs(PN,exist_ok=True); os.makedirs(JN,exist_ok=True)
GP=-2.0   # guadagno del parlato della prof (da -14,0 a -16 LUFS)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def run(c): subprocess.run(c,check=True)
def prep(n):
    out=f'{PN}/{n}.mkv'
    if os.path.exists(out): return out
    if n=='SIGLA': src=KIT+'sigle/Sigla_Chimica_moda_15s.mp4'
    elif n=='FINALE': src=KIT+'sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
    elif n in PROF_SLIDES or n=='D0': src=f'/work/pezzi/{n}.mkv'
    else: src=f'/work/kore/{n}.mkv'
    af='aformat=sample_rates=48000:channel_layouts=stereo'
    if n in PROF_SLIDES or n=='D0': af+=f',volume={GP}dB,alimiter=limit=0.89:level=disabled'
    nf=int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip())
    T=nf/30.0
    if n in ('SIGLA','FINALE'):
        run(['ffmpeg','-y','-v','error','-i',src,'-vf','fps=30,scale=1920:1080,format=yuv420p','-af',af+',apad','-t',f'{T:.5f}','-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le',out])
    else:
        run(['ffmpeg','-y','-v','error','-i',src,'-c:v','copy','-af',af+',apad','-t',f'{T:.5f}','-c:a','pcm_s16le',out])
    return out
def join(a,b,j):
    out=f'{JN}/{j}.mkv'
    if os.path.exists(out): return out
    da=dur(a)
    run(['ffmpeg','-y','-v','error','-ss',f'{da-Y:.4f}','-t',f'{Y}','-i',a,'-t',f'{Y}','-i',b,'-i',KIT+'suoni/trans.wav',
      '-filter_complex',f'[0:v][1:v]xfade=transition=fade:duration={X}:offset={Y-X},fps=30,tpad=stop_mode=clone:stop_duration=0.2,trim=end_frame={round((2*Y-X)*30)},setpts=PTS-STARTPTS,format=yuv420p[v];[0:a][1:a]acrossfade=d={X}:c1=tri:c2=tri[x];[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=-4dB[t];[x][t]amix=inputs=2:normalize=0:duration=first,apad[a]',
      '-map','[v]','-map','[a]','-t',f'{2*Y-X:.4f}','-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le',out])
    return out
BD='/work/body'; os.makedirs(BD,exist_ok=True)
def corpo(f,n,s,e,i,N):
    out=f'{BD}/{n}_{i}.mkv'
    if os.path.exists(out): return out
    run(['ffmpeg','-y','-v','error','-ss',f'{s:.4f}','-i',f,'-af','apad','-t',f'{e-s:.4f}','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le',out])
    return out
def monta(L,sufx,out):
    files=[prep(n) for n in L]; ds=[dur(f) for f in files]
    lst=[];tl=[];S=0.0
    for i,(n,f,d) in enumerate(zip(L,files,ds)):
        if i>0: S=S+ds[i-1]-X
        tl.append([n,round(S,3),round(d-(X if i<len(L)-1 else 0),3)])
        s=Y if i>0 else 0.0; e=d-Y if i<len(L)-1 else d
        lst.append((corpo(f,n,s,e,i,len(L)),0.0,e-s))
        if i<len(L)-1:
            j=join(f,files[i+1],f'{sufx}_{i:02d}'); lst.append((j,0.0,dur(j)))
    open(out+'.lista.txt','w').write('\n'.join(f"file '{f}'" for f,a,b in lst)+'\n')
    json.dump(tl,open(out+'.timeline.json','w'))
    return tl,sum(ds)-X*(len(L)-1)
