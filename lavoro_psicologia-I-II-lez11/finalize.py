import os, sys, json, subprocess, re
sys.path.insert(0,'/tmp/w/b')
SC='/tmp/w/b/sc'; OUT='/tmp/w/out'; os.makedirs(OUT,exist_ok=True)
ORDER=['SIGLA','COP','D00']
for n in range(1,5): ORDER+=[f'T{n}',f'D0{n}',f'AN{n}',f'M{n}',f'P{n}',f'Q{n}']
ORDER+=['G','RF','MF','D05','V','SIGLAF','COMPI','COMP']
def sh(c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit(1)
    return r
def vdur(f): return float(sh(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration','-of','csv=p=0',f]).stdout)
t=0; TL=[]
with open('/tmp/w/b/lista.txt','w') as f:
    for n in ORDER:
        p=f'{SC}/{n}.mp4'; d=vdur(p); TL.append([n,round(t,3),round(d,3)]); t+=d; f.write(f"file '{p}'\n")
json.dump(TL,open(f'{OUT}/timeline_Parte1.json','w'))
sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','/tmp/w/b/lista.txt','-c','copy',f'{OUT}/all.mp4'])
# volume: misura e corregge solo l'audio
a=sh(['ffmpeg','-v','info','-i',f'{OUT}/all.mp4','-vn','-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-']).stderr
j=json.loads(a[a.rfind('{'):a.rfind('}')+1]); print('misurato',j['input_i'],j['input_tp'])
af=(f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000")
V=f'{OUT}/Psicologia_Lez11_Parte1_1080p.mp4'
sh(['ffmpeg','-y','-v','error','-i',f'{OUT}/all.mp4','-map','0:v','-map','0:a','-c:v','copy','-af',af,'-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',V])
print(V, os.path.getsize(V)/2**20,'MB', vdur(V), 'tot', t)
