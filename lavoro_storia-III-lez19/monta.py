import json,os,subprocess,sys,shutil
sys.path.insert(0,'.')
from comp import comp
OUT='out'
K='/home/user/Lezioni/kit/'
def ffd(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def nfr(f): return int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
P1=[('SIG','S0'),('BENVENUTO','B'),('DINTRO','D0'),('T1','T1'),('DA1a','D1'),('A1','AP1'),('DA1b','D2'),('A2','AP2'),('DA1c','D3'),('M1','M1'),('R1','R1'),('Q1','Q1')]
P2=[('SIG','S0'),('SPIEGONE','SP'),('T2','T2'),('DA2','D4'),('A3','AP3'),('M2','M2'),('R2','R2'),('Q2','Q2'),('T3','T3'),('DA3a','D5'),('A4','AP4'),('DA3b','D6'),('M3','M3'),('R3','R3'),('Q3','Q3'),('GLOSSARIO','GL'),('RF','RF'),('MF','MF'),('VER','VER'),('CI','CI'),('COMPITI','COMPITI'),('SIGF','SF')]
PARTI={1:P1,2:P2}
def pezzo(n):
    v=f'{OUT}/{n}_v.mp4'; a=f'{OUT}/{n}.wav'
    if n.startswith('D'):
        comp(n,v)
        s=f'{OUT}/{n}_st.wav'
        if not os.path.exists(s): subprocess.run(['ffmpeg','-y','-v','error','-i',a,'-ac','2','-ar','48000','-c:a','pcm_s16le',s],check=True)
        a=s
    d=nfr(v)/30; fx=a[:-4]+'_fx.wav'
    if not os.path.exists(fx) or os.path.getmtime(fx)<os.path.getmtime(a):
        subprocess.run(['ffmpeg','-y','-v','error','-i',a,'-af',f'apad,atrim=0:{d:.4f}','-ac','2','-ar','48000','-c:a','pcm_s16le',fx],check=True)
    return v,fx
def ponte(x,y,i,tag):
    """0,8 s: dissolvenza tra ultimo fotogramma di x e primo di y + trans.wav"""
    p=f'{OUT}/br_{tag}_{i}'
    if os.path.exists(p+'.ok'): return p+'.mp4',p+'.wav'
    subprocess.run(['ffmpeg','-y','-v','error','-sseof','-0.1','-i',x,'-update','1','-frames:v','1',p+'_a.png'],check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i',y,'-frames:v','1',p+'_b.png'],check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-t','0.8','-i',p+'_a.png','-loop','1','-framerate','30','-t','0.8','-i',p+'_b.png','-filter_complex','[0:v][1:v]xfade=transition=fade:duration=0.8:offset=0,format=yuv420p[v]','-map','[v]','-frames:v','24','-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-pix_fmt','yuv420p',p+'.mp4'],check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i',K+'suoni/trans.wav','-t','0.8','-af','aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st=0.5:d=0.3,volume=0.8,apad,atrim=0:0.8','-c:a','pcm_s16le',p+'.wav'],check=True)
    open(p+'.ok','w').write('1'); return p+'.mp4',p+'.wav'
def monta(N,nome):
    L=PARTI[N]; vids=[];auds=[];tl=[];t=0.0
    pz=[pezzo(n) for n,_ in L]
    for i,((n,tn),(v,a)) in enumerate(zip(L,pz)):
        d=nfr(v)/30
        if i>0:
            bv,ba=ponte(pz[i-1][0],v,i,f'P{N}'); vids+=[bv];auds+=[ba]; t+=0.8; tl[-1][2]=round(tl[-1][2]+0.8,3)
        tl.append([tn,round(t,3),round(d,3)]); vids.append(v);auds.append(a); t+=d
    W=f'{OUT}/P{N}'; os.makedirs(W,exist_ok=True)
    open(W+'/v.txt','w').write(''.join(f"file '{os.path.abspath(v)}'\n" for v in vids)); open(W+'/a.txt','w').write(''.join(f"file '{os.path.abspath(a)}'\n" for a in auds))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'/v.txt','-c','copy',W+'/v.mp4'],check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'/a.txt','-c','copy',W+'/a_raw.wav'],check=True)
    # loudnorm a due passaggi: -16 LUFS, picco -1,5 dBTP
    r=subprocess.run(['ffmpeg','-v','info','-i',W+'/a_raw.wav','-af','loudnorm=I=-16:TP=-2.0:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    ln=f"loudnorm=I=-16:TP=-2.0:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    subprocess.run(['ffmpeg','-y','-v','error','-i',W+'/a_raw.wav','-af',ln,'-ar','48000','-c:a','pcm_s16le',W+'/a.wav'],check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i',W+'/v.mp4','-i',W+'/a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',nome],check=True)
    json.dump(tl,open(f'{OUT}/timeline_Parte{N}.json','w'),indent=1)
    print(nome,'durata',ffd(nome),'fotogrammi',nfr(nome),'somma',round(t*30),'MB',round(os.path.getsize(nome)/2**20,1))
if __name__=='__main__':
    N=int(sys.argv[1]); monta(N,f'{OUT}/Storia_Lez19_Parte{N}_1080p.mp4')
