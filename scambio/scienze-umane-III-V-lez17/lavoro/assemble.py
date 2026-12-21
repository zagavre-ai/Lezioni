import sys,os,json,subprocess
import numpy as np
OUT='/home/user/w/out/';W='/home/user/w/asm/';os.makedirs(W,exist_ok=True)
OV=0.4;SU='/home/user/Lezioni/kit/suoni/'
def sh(c): subprocess.run(c,check=True)
def vdur(f):
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip()
    return round(float(r)*30)/30
def pcm(f,start=0,dur=None):
    c=['ffmpeg','-v','error']+(['-ss',str(start)] if start else [])+['-i',f]+(['-t',str(dur)] if dur else [])+['-vn','-f','f32le','-ac','2','-ar','48000','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,dtype=np.float32).reshape(-1,2)
seq=json.load(open(OUT+'seq.json'))['seq']
names=[s[0] for s in seq];files=[s[1] for s in seq];D=[vdur(f) for f in files];n=len(seq)
start=[0.0]
for i in range(1,n): start.append(start[-1]+D[i-1]-OV)
total=start[-1]+D[-1]
lst=[]
for i,f in enumerate(files):
    h=OV if i>0 else 0;t=OV if i<n-1 else 0
    seg=W+f'seg_{i:02d}.mp4'
    if not os.path.exists(seg):
        sh(['ffmpeg','-y','-loglevel','error','-ss',f'{h}','-t',f'{D[i]-h-t:.4f}','-i',f,'-an','-vf','scale=1920:1080,fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','12','-r','30',seg])
    lst.append(seg)
    if i<n-1:
        tr=W+f'tr_{i:02d}.mp4'
        if not os.path.exists(tr):
            sh(['ffmpeg','-y','-loglevel','error','-ss',f'{D[i]-OV:.4f}','-t',f'{OV}','-i',f,'-t',f'{OV}','-i',files[i+1],'-filter_complex','[0:v]scale=1920:1080,fps=30,format=yuv420p[a];[1:v]scale=1920:1080,fps=30,format=yuv420p[b];[a][b]xfade=transition=fade:duration=0.4:offset=0[o]','-map','[o]','-an','-c:v','libx264','-preset','veryfast','-crf','12','-r','30',tr])
        lst.append(tr)
open(W+'list.txt','w').write(''.join(f"file '{x}'\n" for x in lst))
# audio
SR=48000;A=np.zeros((int(total*SR)+SR,2),dtype=np.float32)
for i,f in enumerate(files):
    a=pcm(f);o=int(start[i]*SR);m=min(len(a),len(A)-o);A[o:o+m]+=a[:m]
tr=pcm(SU+'trans.wav',0,1.0);tr=tr*10**(-10/20);fo=int(0.3*SR);tr[-fo:]*=np.linspace(1,0,fo)[:,None]
for i in range(1,n):
    o=int((start[i]+OV/2-0.8)*SR);o=max(o,0);A[o:o+len(tr)]+=tr
A=A[:int(total*SR)]
np.save(W+'audio_raw.npy',A) if False else None
import wave
def wr(p,x):
    x=np.clip(x,-1,1);w=wave.open(p,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
wr(W+'audio.wav',A)
# livello: loudnorm a -16 LUFS, picco vero -1.5 dBTP (a due passaggi)
import re as _re
r=subprocess.run(['ffmpeg','-nostats','-i',W+'audio.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex('{'):])
af=f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
sh(['ffmpeg','-y','-loglevel','error','-i',W+'audio.wav','-af',af,'-ar','48000',W+'audio16.wav'])
sh(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',W+'list.txt','-i',W+'audio16.wav','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',OUT+'Scienze_umane_Lez17_Parte1_1080p.mp4'])
json.dump([[names[i],round(start[i],3),round(D[i],3)] for i in range(n)],open(OUT+'timeline_Parte1.json','w'))
print('totale',round(total,2),'min',round(total/60,2))
