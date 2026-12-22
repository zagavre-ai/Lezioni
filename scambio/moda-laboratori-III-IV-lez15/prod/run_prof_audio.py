import sys; sys.path.insert(0,'/home/user/w/prod')
import prof, frasi as F, numpy as np, subprocess, re, json
from engine import sh
# 1) audio a 0 dB di tutti i pezzi, concatenati per misurare il volume
import wave
os_=__import__('os'); os_.makedirs('/home/user/w/out/aud',exist_ok=True)
plans={}
for p in F.PEZZI:
    pl=prof.piano_pezzo(p[0]); plans[p[0]]=pl
    prof.audio_pezzo(pl,f'/home/user/w/out/aud/{p[0]}_0.wav',0.0)
lst='/home/user/w/out/aud/lista.txt'
open(lst,'w').write(''.join(f"file '/home/user/w/out/aud/{p[0]}_0.wav'\n" for p in F.PEZZI))
sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy','/home/user/w/out/aud/tutto_0.wav'])
r=subprocess.run(['ffmpeg','-i','/home/user/w/out/aud/tutto_0.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); pk=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1]
print('prof LUFS',I,'picco',pk)
gain=-16-I
json.dump({'gain':gain,'lufs0':I},open('/home/user/w/out/aud/gain.json','w'))
print('gain',gain)
for p in F.PEZZI:
    prof.audio_pezzo(plans[p[0]],f'/home/user/w/out/aud/{p[0]}.wav',gain)
# 2) controllo bordi: ultimi 50 ms e primi 50 ms
import numpy as np
for p in F.PEZZI:
    x,_=prof.leggi_wav(f'/home/user/w/out/aud/{p[0]}.wav'); n=int(0.05*48000)
    print(p[0],'ampiezza ultimi50ms %.4f primi50ms %.4f'%(np.abs(x[-n:]).max(),np.abs(x[:n]).max()))
