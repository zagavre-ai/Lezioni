import json,subprocess,re,os
W='/tmp/lez/work'
tl=json.load(open(f'{W}/timeline.json')); names=[x[0] for x in tl]
L=[];prev=None
for i,(n,t,dv) in enumerate(tl):
    if prev is not None: L.append(f'{W}/tmp/tr_{i}.wav')
    w=f'{W}/tmp/{n}_a.wav'; o=f'{W}/tmp/{n}_a2.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-af',f'apad=whole_dur={dv:.4f}','-t',f'{dv:.4f}','-ar','48000',o],check=True)
    L.append(o); prev=n
open(f'{W}/tmp/a2.txt','w').write(''.join(f"file '{x}'\n" for x in L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{W}/tmp/a2.txt','-c','copy',f'{W}/tmp/all2.wav'],check=True)
r=subprocess.run(['ffmpeg','-nostats','-i',f'{W}/tmp/all2.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
Lf=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); gg=-16-Lf; print('LUFS',Lf,'gain',gg,flush=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/tmp/all2.wav','-af',f'volume={gg:.2f}dB,alimiter=limit=0.89:level=disabled,aresample=192000,alimiter=limit=0.84:attack=1:release=30:level=disabled,aresample=48000','-ar','48000',f'{W}/tmp/all2_n.wav'],check=True)
print('ok')
