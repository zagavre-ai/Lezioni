import json, os, re, subprocess, sys, wave, numpy as np
sys.path.insert(0,'/tmp/claude-0/s/025261202947/scratchpad/lez05/build')
import re
import pyloudnorm as pyln
from contenuti import *
B='/tmp/claude-0/s/025261202947/scratchpad/lez05/build'; R=B+'/..'
VOX='/tmp/claude-0/s/025261202947/scratchpad/wt_voci/scambio/moda-tecnologie-III-lez05/vox'
SND='/home/user/Lezioni/kit/suoni'; SIGD='/home/user/Lezioni/kit/sigle'
SR=48000; FPS=30
ORDER=['SIG','BEN','P0','P1']
for a in range(1,7): ORDER+=[f'T{a}',f'A{a}',f'AN{a}',f'R{a}',f'Q{a}']
ORDER+=['GL','RF','VF','FIN','SF','CI','CO']
PROF=lambda p: p in ('P0','P1') or re.match(r'A\d$',p)
def rdwav(f):
    w=wave.open(f); n=w.getnframes(); x=np.frombuffer(w.readframes(n),np.int16).astype(np.float32)/32768
    if w.getnchannels()==2: x=x.reshape(-1,2)
    else: x=np.stack([x,x],1)
    if w.getframerate()!=SR:
        raise SystemExit(f'{f}: {w.getframerate()} Hz')
    return x
def rdany(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2)
def sigla_pieces():
    for pid,fn,fin,fout in [('SIG','Sigla_Tecnologie_moda_15s.mp4',False,True),('SF','Sigla_finale_5s_con_avviso_diritti.mp4',True,False)]:
        out=f'{B}/pieces/{pid}_v.mp4'
        if os.path.exists(out): continue
        dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{SIGD}/{fn}'],capture_output=True,text=True).stdout)
        n=int(round(dur*FPS)); vf='fps=30,scale=1920:1080'
        if fin: vf+=',fade=t=in:st=0:d=0.3:color=white'
        if fout: vf+=f',fade=t=out:st={n/FPS-0.3:.3f}:d=0.3:color=white'
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{SIGD}/{fn}','-vf',vf,'-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-an',out],check=True)
        a=rdany(f'{SIGD}/{fn}')[:n*1600]
        np.save(f'{B}/pieces/{pid}_a.npy',a); json.dump({'id':pid,'frames':n,'sec':n/FPS},open(f'{B}/pieces/{pid}.json','w'))
def meta(p): return json.load(open(f'{B}/pieces/{p}.json'))
def main(check_only=False):
    global ORDER
    if os.environ.get('SUBSET'): ORDER=os.environ['SUBSET'].split(',')
    sigla_pieces()
    M={p:meta(p) for p in ORDER}
    off={}; t=0
    for p in ORDER: off[p]=t; t+=M[p]['frames']
    total=t; print('totale',total/FPS/60,'min',total,'frame')
    # controllo frame effettivi
    for p in ORDER:
        n=int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',f'{B}/pieces/{p}_v.mp4'],capture_output=True,text=True).stdout.strip().rstrip(',') or 0)
        if n!=M[p]['frames']: print('FRAME DIVERSI',p,n,M[p]['frames'])
    mix=np.zeros((total*1600+SR*3,2),np.float32)
    meter=pyln.Meter(SR)
    def put(x,t0,g=1.0):
        i=int(round(t0*SR)); 
        if i<0: x=x[-i:]; i=0
        mix[i:i+len(x)]+=x*g
    # prof: guadagno unico per arrivare a -16 LUFS (sulla sola voce della prof)
    parts=[]
    for p in ORDER:
        if PROF(p):
            w=wave.open(f'{B}/pieces/{p}_a.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; parts.append(x)
    allp=np.concatenate(parts); lp=meter.integrated_loudness(allp[:,None]); gp=10**((-16-lp)/20); print('prof',lp,'LUFS -> gain',20*np.log10(gp),'dB')
    ev_all=[]
    trans=rdany(f'{SND}/trans.wav'); 
    for i,p in enumerate(ORDER):
        o=off[p]/FPS
        if PROF(p):
            w=wave.open(f'{B}/pieces/{p}_a.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
            put(np.stack([x,x],1)*gp,o)
        elif p in ('SIG','SF'): put(np.load(f'{B}/pieces/{p}_a.npy'),o)
        else:
            for t0,kind,f in M[p]['eventi']:
                if kind=='jingle': x=rdany(f'{SND}/{f}'); put(x,o+t0,0.85)
                else:
                    path=f'{VOX}/{f}.wav'
                    if not os.path.exists(path): continue
                    x=rdany(path); lv=meter.integrated_loudness(x); g=10**((-16-lv)/20) if lv>-70 else 1
                    n=int(0.03*SR); x=x*g; x[:n]*=np.linspace(0,1,n)[:,None]; x[-n:]*=np.linspace(1,0,n)[:,None]
                    put(x,o+t0)
                    ev_all.append((p,f,o+t0,len(x)/SR))
        if i>0:
            nxt=PROF(p); b=o
            put(trans,(b-1.7) if nxt else (b-1.0),10**(-8/20))
    # misura e guadagno finale
    mix=mix[:total*1600]
    # misura su mono per memoria
    lm=meter.integrated_loudness(mix); print('mix',lm,'LUFS')
    from scipy.io import wavfile
    g=10**((-16-lm)/20)
    def limited(gg):
        wavfile.write(f'{B}/mix_f32.wav',SR,(mix*gg).astype(np.float32))
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{B}/mix_f32.wav','-af','alimiter=limit=0.56:attack=4:release=60:level=0','-c:a','pcm_s16le',f'{B}/mix.wav'],check=True)
        r=subprocess.run(['ffmpeg','-v','info','-i',f'{B}/mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
        I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); P=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1]); return I,P
    for it in range(3):
        I,P=limited(g); print('iter',it,'I',I,'picco',P)
        if abs(I+16)<0.25: break
        g*=10**((-16-I)/20)
    out=f'{B}/mix.wav'
    json.dump({'off':off,'frames':{p:M[p]['frames'] for p in ORDER},'total':total,'voci':ev_all,'gp_db':float(20*np.log10(gp*g)),'LUFS_mix':I,'picco_mix':P},open(f'{B}/timeline_raw.json','w'))
    # concat video
    open(f'{B}/concat.txt','w').write(''.join(f"file '{B}/pieces/{p}_v.mp4'\n" for p in ORDER))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{B}/concat.txt','-i',out,'-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',f'{B}/'+os.environ.get('OUTNAME','Tecnologie_Lez5_Parte1_1080p.mp4')],check=True)
    print('fatto')
if __name__=='__main__': main()
