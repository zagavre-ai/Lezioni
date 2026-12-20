import sys,os,json,subprocess,re
W='/home/user/lav';B=W+'/build'
OUT=sys.argv[1] if len(sys.argv)>1 else B+'/Scienze_umane_Lez13_Parte1_1080p.mp4'
pcs=json.load(open(B+'/pieces.json'));os.makedirs(B+'/fv',exist_ok=True)
def sh(c): subprocess.run(c,check=True)
def nfr(f):
    return int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
COL={'w':'white','b':'0x0A1330','k':'black'}
t=0;TL=[];prev=None;vl=[];al=[]
for i,(n,f,bg) in enumerate(pcs):
    N=nfr(f); d=N/30.0; TL.append([n,round(t,3),round(d,3)])
    vf=[]
    if i>0: vf.append(f"fade=t=in:st=0:d=0.3:color={COL[bg]}")
    if i<len(pcs)-1: vf.append(f"fade=t=out:st={d-0.3:.3f}:d=0.3:color={COL[pcs[i+1][2] if False else bg]}")
    o=f'{B}/fv/{n}.mp4'
    if not os.path.exists(o):
        sh(['ffmpeg','-y','-v','error','-i',f,'-an','-vf',','.join(vf+['format=yuv420p']) if vf else 'format=yuv420p','-r','30','-frames:v',str(N),'-c:v','libx264','-preset','veryfast','-crf','22' if n.startswith('D') else '19','-g','60','-pix_fmt','yuv420p',o])
    a=f'{B}/fv/{n}.wav'
    if not os.path.exists(a): sh(['ffmpeg','-y','-v','error','-i',f,'-vn','-af',f'apad,atrim=0:{d:.4f}','-ar','48000','-ac','2','-c:a','pcm_s16le',a])
    vl.append(o);al.append(a);prev=bg;t+=d
open(B+'/fv_v.txt','w').write(''.join(f"file '{x}'\n" for x in vl));open(B+'/fv_a.txt','w').write(''.join(f"file '{x}'\n" for x in al))
json.dump(TL,open(B+'/timeline_Parte1.json','w'))
sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',B+'/fv_v.txt','-c','copy',B+'/fv_all.mp4'])
sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',B+'/fv_a.txt','-af','alimiter=limit=0.85:level=disabled','-c:a','aac','-b:a','192k','-ar','48000',B+'/fv_all.m4a'])
sh(['ffmpeg','-y','-v','error','-i',B+'/fv_all.mp4','-i',B+'/fv_all.m4a','-c','copy','-movflags','+faststart',OUT])
print('ok',OUT,round(t,2),os.path.getsize(OUT)//1048576,'MB')
