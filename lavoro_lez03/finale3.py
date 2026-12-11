# codifica finale: video da copie solo-video dei clip (durate esatte), audio da wav per-clip, una sola codifica x264 CRF19
import sys,os,re,subprocess
L,OUT=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]);W=OUT+'.gruppi/';os.makedirs(W+'vo',exist_ok=True);os.makedirs(W+'wav',exist_ok=True)
P=re.findall(r"file '(.+)'",open(L).read())
du=lambda f:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
fr=lambda f:int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
V=[];A=[]
for p in P:
    b=os.path.basename(p)[:-4];vo=W+'vo/'+b+'.mkv';w=W+'wav/'+b+'.wav'
    if not os.path.exists(vo): subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-an','-c:v','copy',vo],check=True)
    n=fr(vo)
    if not os.path.exists(w): subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vn','-ac','2','-ar','48000','-af','apad','-t',f'{n/30:.5f}','-c:a','pcm_s16le',w],check=True)
    V.append(vo);A.append(w)
G=[];cur=[];s=0
for v in V:
    cur.append(v);s+=du(v)
    if s>=480:G.append(cur);cur=[];s=0
if cur:G.append(cur)
for k,g in enumerate(G):
    f=W+'g%03d.mp4'%k
    if os.path.exists(f+'.ok'):continue
    open(W+'g%03d.txt'%k,'w').write(''.join("file '%s'\n"%p for p in g))
    subprocess.run(['nice','-n','5','ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'g%03d.txt'%k,'-map','0:v','-vf','scale=1920:1080:flags=lanczos',
        '-c:v','libx264','-preset','veryfast','-crf',os.environ.get('CRF','19'),'-maxrate','16M','-bufsize','32M','-pix_fmt','yuv420p','-r','30','-an',f],check=True)
    open(f+'.ok','w').write('1');print('gruppo',k+1,'di',len(G),flush=True)
open(W+'a.txt','w').write(''.join("file '%s'\n"%w for w in A))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'a.txt','-c:a','aac','-b:a','192k','-ar','48000',W+'a2.m4a'],check=True)
open(W+'v.txt','w').write(''.join("file '%sg%03d.mp4'\n"%(W,k) for k in range(len(G))))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'v.txt','-i',W+'a2.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',OUT],check=True)
nv=fr(OUT);ns=sum(fr(W+'g%03d.mp4'%k) for k in range(len(G)));tot=sum(fr(v) for v in V)
print(OUT,'fotogrammi',nv,'gruppi',ns,'somma clip',tot,'| durata',du(OUT),'audio',du(W+'a2.m4a'),'| MB',round(os.path.getsize(OUT)/2**20,1))
assert nv==tot
