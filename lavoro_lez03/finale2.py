# riprende i gruppi video di finale_a_pezzi e rifa' l'audio da wav per-clip (niente errori PCM nel concat mkv)
import sys,os,re,subprocess
L,OUT=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]);W=OUT+'.gruppi/'
P=re.findall(r"file '(.+)'",open(L).read())
du=lambda f:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
fr=lambda f:int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
os.makedirs(W+'wav',exist_ok=True);lines=[]
for p in P:
    w=W+'wav/'+os.path.basename(p)[:-4]+'.wav'
    if not os.path.exists(w):
        n=fr(p);subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vn','-ac','2','-ar','48000','-af','apad','-t',f'{n/30:.5f}','-c:a','pcm_s16le',w],check=True)
    lines.append(f"file '{w}'\n")
open(W+'a.txt','w').write(''.join(lines))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'a.txt','-c:a','aac','-b:a','192k','-ar','48000',W+'a2.m4a'],check=True)
G=sorted(f for f in os.listdir(W) if re.match(r'g\d+\.mp4$',f))
open(W+'v.txt','w').write(''.join("file '%s%s'\n"%(W,g) for g in G))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'v.txt','-i',W+'a2.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',OUT],check=True)
nv=fr(OUT);ns=sum(fr(W+g) for g in G);tot=sum(fr(p) for p in P)
print(OUT,'fotogrammi',nv,'gruppi',ns,'clip',tot,'| durata',du(OUT),'audio',du(W+'a2.m4a'),'| MB',round(os.path.getsize(OUT)/2**20,1))
