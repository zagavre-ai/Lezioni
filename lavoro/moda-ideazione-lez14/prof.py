# Linea del tempo compressa della prof: pause >1,2 s tra due frasi accorciate a 0,6 s. Esce prof_c.wav, prof_tondo.mkv e mappa.json
import json, subprocess, re
W='/tmp/w/work/'
d=json.load(open(W+'trasc.json'))
keep=[]; start=0.0; T=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',W+'orig.mp4'],capture_output=True,text=True).stdout)
cuts=[]
for i in range(len(d)-1):
    gap=d[i+1]['inizio']-d[i]['fine']; tx=d[i]['testo'].strip()
    if gap>=1.2 and re.search(r'[.?!]$',tx) and not tx.endswith('...'):
        a=d[i]['fine']+0.3; b=d[i+1]['inizio']-0.3
        if b-a>0.1: cuts.append((a,b))
seg=[]; s=0.0
for a,b in cuts: seg.append((s,a)); s=b
seg.append((s,T))
# mappa sorgente -> compressa
out=[];acc=0.0
for a,b in seg: out.append((a,b,acc)); acc+=b-a
json.dump({'seg':out,'durata':acc,'tagli':cuts},open('/tmp/w/prod/mappa.json','w'))
print(len(seg),'segmenti, durata',round(acc,1),'su',round(T,1))
if __name__=='__main__':
    import os
    os.makedirs('/tmp/w/prod/pc',exist_ok=True); L=[]
    for i,(a,b) in enumerate(seg):
        o=f'/tmp/w/prod/pc/s{i:02d}.mkv'; L.append(f"file '{o}'")
        if os.path.exists(o+'.ok'): continue
        dd=b-a
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-t',f'{dd:.3f}','-i',W+'orig.mp4','-filter_complex',
          f"[0:v]crop=60:60:780:408,scale=280:280:flags=lanczos,hqdn3d=2:2:3:3,unsharp=5:5:0.7:5:5:0.0,eq=contrast=1.05:saturation=1.08:brightness=0.02,fps=30,setpts=PTS-STARTPTS[V];[0:a]highpass=f=70,afftdn=nr=5:nf=-45,aformat=sample_rates=48000:channel_layouts=stereo,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={max(0,dd-0.03):.3f}:d=0.03[A]",
          '-map','[V]','-map','[A]','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le',o],check=True)
        open(o+'.ok','w').close()
    open('/tmp/w/prod/pc/lista.txt','w').write('\n'.join(L))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/w/prod/pc/lista.txt','-c','copy','/tmp/w/prod/prof_tondo.mkv'],check=True)
    print('fatto')
