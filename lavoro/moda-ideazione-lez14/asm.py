import subprocess,sys,os,json
sys.path.insert(0,'/tmp/w/prod')
from build_all import ORDER
S='/tmp/w/prod/seg/';A='/tmp/w/prod/asm/';os.makedirs(A,exist_ok=True)
XF=12  # fotogrammi di dissolvenza (0,4 s)
def nf(i):
    return int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',S+i+'.mkv'],capture_output=True,text=True).stdout)
N={i:nf(i) for i in ORDER}
json.dump(N,open(A+'frames.json','w'))
ENC=['-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p','-r','30','-c:a','pcm_s16le','-ar','48000','-ac','2']
def run(c):subprocess.run(['ffmpeg','-y','-v','error']+c,check=True)
def body(i,k):
    f=A+f'b_{i}.mkv'
    if os.path.exists(f+'.ok'):return f
    a=0 if k==0 else XF; b=N[i]-(0 if k==len(ORDER)-1 else XF)
    run(['-i',S+i+'.mkv','-vf',f'trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS','-af',f'apad,atrim=start_sample={a*1600}:end_sample={b*1600},asetpts=PTS-STARTPTS']+ENC+[f]);open(f+'.ok','w').write('1');return f
def seam(i,j):
    f=A+f's_{i}_{j}.mkv'
    if os.path.exists(f+'.ok'):return f
    a=N[i]-XF
    run(['-i',S+i+'.mkv','-i',S+j+'.mkv','-filter_complex',
      f'[0:v]trim=start_frame={a},setpts=PTS-STARTPTS[v0];[1:v]trim=end_frame={XF},setpts=PTS-STARTPTS[v1];[v0][v1]xfade=transition=fade:duration=0.4:offset=0[v];'
      f'[0:a]apad,atrim=start_sample={a*1600},asetpts=PTS-STARTPTS[a0];[1:a]apad,atrim=end_sample={XF*1600},asetpts=PTS-STARTPTS[a1];[a0][a1]acrossfade=d=0.4:c1=tri:c2=tri[a]',
      '-map','[v]','-map','[a]']+ENC+['-frames:v',str(XF),f]);open(f+'.ok','w').write('1');return f
L=[]
for k,i in enumerate(ORDER):
    L.append(body(i,k))
    if k<len(ORDER)-1:L.append(seam(i,ORDER[k+1]))
open(A+'lista.txt','w').write(''.join(f"file '{p}'\n" for p in L))
tot=sum(N.values())-(len(ORDER)-1)*XF;print('fotogrammi attesi',tot,'durata',tot/30)
