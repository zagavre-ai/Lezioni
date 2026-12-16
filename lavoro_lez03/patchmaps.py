import subprocess,os
from lib import dur
SN='/home/user/Lezioni/kit/suoni/'
for n in [f'M{i}' for i in range(1,11)]+['MF']:
    f=f'out/{n}.wav'; 
    if os.path.exists(f+'.orig'): continue
    d=dur(f); os.rename(f,f+'.orig')
    st=int((d-3.3)*1000)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.orig','-i',SN+'trans.wav','-filter_complex',f'[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.3,adelay={st}|{st}[t];[0:a][t]amix=inputs=2:normalize=0,atrim=0:{d:.3f}[a]','-map','[a]','-ar','48000','-ac','2',f],check=True)
    print(n,d)
