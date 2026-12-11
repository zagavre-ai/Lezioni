# uso: assemble.py N   (N=1|2)  -> costruisce lista concat e timeline di una Parte
import sys,os,json,subprocess
B='/home/user/w/b';CL=B+'/clips/';K='/home/user/Lezioni/kit/'
N=sys.argv[1];plan=json.load(open(B+'/plan.json'));SEQ=plan['PART'+N]
def sh(c,**k): return subprocess.run(c,check=True,**k)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def nfr(f): return int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
def conv(src,out):
    if os.path.exists(out): return
    sh(['ffmpeg','-v','error','-y','-i',src,'-vf','scale=1920:1080:flags=lanczos,fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','15','-af','aresample=48000,pan=stereo|c0=c0|c1=c1','-c:a','pcm_s16le','-ar','48000',out])
conv(K+'sigle/Sigla_Chimica_moda_15s.mp4',CL+'SIG.mkv');conv(K+'sigle/Sigla_finale_5s_con_avviso_diritti.mp4',CL+'SF.mkv')
def frame(clip,which,png):
    if os.path.exists(png): return
    if which=='first': sh(['ffmpeg','-v','error','-y','-i',clip,'-frames:v','1',png]);return
    for o in ('0.07','0.2','0.5','1.0'):
        subprocess.run(['ffmpeg','-v','error','-y','-sseof','-'+o,'-i',clip,'-frames:v','1','-update','1',png])
        if os.path.exists(png): return
    raise SystemExit('nessun fotogramma da '+clip)
def xclip(a,b,out):
    if os.path.exists(out): return
    pa=out[:-4]+'_a.png';pb=out[:-4]+'_b.png'
    frame(CL+a+'.mkv','last',pa);frame(CL+b+'.mkv','first',pb)
    sh(['ffmpeg','-v','error','-y','-loop','1','-t','0.9','-framerate','30','-i',pa,'-loop','1','-t','0.9','-framerate','30','-i',pb,'-i',K+'suoni/trans.wav',
     '-filter_complex','[0:v][1:v]xfade=transition=fade:duration=0.6:offset=0.15,format=yuv420p[v];[2:a]atrim=0:0.9,afade=t=out:st=0.7:d=0.2,volume=6dB,aresample=48000,pan=stereo|c0=c0|c1=c0[a]',
     '-map','[v]','-map','[a]','-frames:v','27','-c:v','libx264','-preset','veryfast','-crf','15','-c:a','pcm_s16le','-ar','48000',out])
lst=[];tl=[];t=0;allc=[]
for i,c in enumerate(SEQ):
    if i>0:
        x=f'X_{SEQ[i-1]}_{c}';xclip(SEQ[i-1],c,CL+x+'.mkv');lst.append(CL+x+'.mkv');t+=27/30
    f=CL+c+'.mkv';assert os.path.exists(f),f
    d=nfr(f)/30
    nm=None
    if c.startswith('TI'): nm='T'+c[2:]
    elif len(c)==2 and c[0]=='Q': nm=c
    elif c.startswith('P'): nm='D'+c[1:]
    if nm: tl.append([nm,round(t,3),round(d,3)])
    allc.append((c,round(t,2),round(d,2)));lst.append(f);t+=d
open(B+f'/lista_P{N}.txt','w').write(''.join(f"file '{f}'\n" for f in lst))
json.dump(tl,open(B+f'/timeline_Parte{N}.json','w'));json.dump(allc,open(B+f'/clipstart_P{N}.json','w'))
print('durata attesa',round(t/60,1),'min',len(lst),'clip')
