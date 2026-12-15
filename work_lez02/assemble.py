import json,os,subprocess,sys,re
from multiprocessing import Pool
W='/home/user/w/';O=W+'out/';SN='/home/user/Lezioni/kit/suoni/'
FD=0.35
def sh(c):subprocess.run(c,check=True)
def lufs(f):
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',r);return float(m[-1]) if m else -70
def enc(a):
    i,p,n,first,last=a
    out=O+f'F_{p["name"]}.mp4'
    if os.path.exists(out+'.ok'):return out
    T=round(p['dur']*30)/30;vf=[]
    if not first:vf.append(f'fade=t=in:st=0:d={FD}:color=black')
    if not last:vf.append(f'fade=t=out:st={T-FD:.3f}:d={FD}:color=black')
    vf.append('fps=30,format=yuv420p')
    sh(['ffmpeg','-v','error','-y','-i',p['video'],'-vf',','.join(vf),'-frames:v',str(round(T*30)),'-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-sc_threshold','0','-an',out])
    open(out+'.ok','w').write('1');return out
def main(part,TIT):
    pcs=json.load(open(W+f'prod/pcs{part}.json'))
    nm=f'Laboratori_Lez2_Parte{part}'
    n=len(pcs)
    with Pool(2) as pool:
        outs=pool.map(enc,[(i,p,n,i==0,i==n-1) for i,p in enumerate(pcs)])
    lst=O+f'{nm}_v.txt';open(lst,'w').write('\n'.join(f"file '{o}'" for o in outs))
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',O+f'{nm}_vid.mp4'])
    # audio
    gp=-16-lufs(W+'prof_clean.mkv');print('guadagno prof',round(gp,2))
    wl=[];t=0;tl=[];offs=[]
    for i,p in enumerate(pcs):
        f=p['audio'];
        if p.get('prof') and not p.get('cover'):g=gp
        elif p.get('clip'):g=0
        else:
            L=lufs(f);nm_=p['name']
            g=(-16-L) if (nm_.startswith(('P','AN','GLO','RIE','RCP','VER')) or nm_=='COV2') and L>-40 else (-3 if nm_.startswith(('T','Q')) else 0)
            if p.get('cover'):g=gp if p.get('prof') else g
        o=O+f'G_{p["name"]}.wav'
        sh(['ffmpeg','-v','error','-y','-i',f,'-af',f'volume={g}dB','-ar','48000','-ac','2',o]);wl.append(o)
        tl.append([p['name'],round(t,3),round(p['dur'],3)]);offs.append(t);t+=p['dur']
    open(O+f'{nm}_a.txt','w').write('\n'.join(f"file '{o}'" for o in wl))
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+f'{nm}_a.txt','-c','copy',O+f'{nm}_a0.wav'])
    # trans.wav a ogni cambio
    ins=['-i',O+f'{nm}_a0.wav'];fl=[];k=1
    for i in range(1,len(pcs)):
        if pcs[i]['name'] in('FIN',):s=offs[i]-0.3
        else:s=offs[i]-0.9
        ins+=['-i',SN+'trans.wav'];fl.append(f'[{k}:a]volume=0.8,aformat=channel_layouts=stereo,adelay={int(s*1000)}|{int(s*1000)}[t{k}]');k+=1
    fc=';'.join(fl)+';[0:a]'+''.join(f'[t{j}]' for j in range(1,k))+f'amix=inputs={k}:normalize=0:duration=first[m]'
    sh(['ffmpeg','-v','error','-y']+ins+['-filter_complex',fc,'-map','[m]',O+f'{nm}_a1.wav'])
    L=lufs(O+f'{nm}_a1.wav');adj=-16-L;print('LUFS mix',round(L,2),'adj',round(adj,2))
    sh(['ffmpeg','-v','error','-y','-i',O+f'{nm}_a1.wav','-af',f'loudnorm=I=-16:TP=-3.5:LRA=20','-ar','48000',O+f'{nm}_a2.wav'])
    print('LUFS finale',round(lufs(O+f'{nm}_a2.wav'),2))
    out=O+f'{nm}_1080p.mp4'
    sh(['ffmpeg','-v','error','-y','-i',O+f'{nm}_vid.mp4','-i',O+f'{nm}_a2.wav','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',out])
    json.dump(tl,open(W+f'prod/timeline{part}.json','w'))
    print(out,os.path.getsize(out)/1e6,'MB',t/60,'min')
if __name__=='__main__':
    main(int(sys.argv[1]),'Sartoria')
