import json,subprocess,os
D=json.load(open('/work/trascr.json')); F=json.load(open('/work/dati/frasi.json'))
SRC='/work/lez07/Lezione 7 - Fibre sintetiche.mp4'; OUT='/work/prof'; os.makedirs(OUT,exist_ok=True)
def run(c): 
    r=subprocess.run(c); assert r.returncode==0,c
if not os.path.exists(OUT+'/prof_full.ok'):
    run(['ffmpeg','-y','-v','error','-threads','2','-i',SRC,'-vf','crop=64:64:778:405,scale=280:280:flags=lanczos,unsharp=5:5:0.7,eq=contrast=1.05:saturation=1.08:brightness=0.02,fps=30,format=yuv420p',
     '-af','aresample=48000,highpass=f=70,afftdn=nr=6:nf=-45','-c:v','libx264','-preset','veryfast','-crf','12','-c:a','pcm_s16le',OUT+'/prof_full.mkv']); open(OUT+'/prof_full.ok','w').write('1')
bound=set(f['seg1'] for f in F)
iv=[];a=0.0
for i in range(len(D)-1):
    g=D[i+1]['inizio']-D[i]['fine']
    if g>1.2 and i in bound:
        iv.append([a,D[i]['fine']+0.3]); a=D[i+1]['inizio']-0.3
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',SRC],capture_output=True,text=True).stdout)
iv.append([a,dur]); mapt=[];t=0.0;lst=[]
for k,(s,e) in enumerate(iv):
    mapt.append([round(s,3),round(e,3),round(t,3)]); t+=e-s
    fn=f'{OUT}/seg{k:02d}.mkv'
    if not os.path.exists(fn+'.ok'):
        run(['ffmpeg','-y','-v','error','-threads','2','-ss',f'{s:.3f}','-to',f'{e:.3f}','-i',OUT+'/prof_full.mkv','-af',f'afade=t=in:d=0.01,afade=t=out:st={e-s-0.01:.3f}:d=0.01','-c:v','libx264','-preset','veryfast','-crf','12','-c:a','pcm_s16le',fn]); open(fn+'.ok','w').write('1')
    lst.append(f"file '{fn}'")
open(OUT+'/lista.txt','w').write('\n'.join(lst))
json.dump(dict(intervalli=mapt,durata=t),open('/work/dati/mappa_tempi.json','w'))
run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',OUT+'/lista.txt','-c','copy',OUT+'/prof_clean.mkv'])
open('/work/prof/FATTO','w').write('ok'); print('fatto',t)
