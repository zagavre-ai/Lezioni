import json, subprocess, sys
i=int(sys.argv[1]); K=json.load(open(f'/home/work/trasc/keep{i}.json'))['keep']
sel='+'.join(f'between(t,{a:.4f},{b-0.0001:.4f})' for a,b in K)
vf=(f"crop=134:134:1758:918,hqdn3d=1.2:1.2:3:3,select='{sel}',setpts=N/FRAME_RATE/TB,"
    "scale=268:268:flags=lanczos,unsharp=5:5:0.5:5:5:0.0,eq=contrast=1.04:saturation=1.06:gamma=0.98,format=yuv420p")
af=(f"highpass=f=80,afftdn=nr=8:nf=-48,aselect='{sel}',asetpts=N/SR/TB")
subprocess.run(['ffmpeg','-v','error','-y','-i',f'/home/work/mat/I.CEREALI-{i}.mp4','-filter_complex',
  f"[0:v]{vf}[v];[0:a]{af}[a]",'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','12','-r','30',
  '-c:a','pcm_s16le','-ar','48000','-ac','1',f'/home/work/master/tondo{i}.mkv'],check=True)
print('ok',i)
