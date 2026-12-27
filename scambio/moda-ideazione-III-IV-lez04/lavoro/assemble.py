import json,os,subprocess,re,sys
W='/tmp/lez/work'; O=f'{W}/out'
SIG='/tmp/lez/gonna/scambio/caputi/sigle/Sigla_Ideazione_progettazione_moda_15s.mp4'
SIGF='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
SND='/home/user/Lezioni/kit/suoni'
ORDER=['sigla_in','cover',
 'T1','D1','A1','PON1','M1','R1','Q1',
 'T2','D2a','A2a','PON2a','D2b','A2b','PON2b','D2c','M2','R2','Q2',
 'T3','D3','A3','PON3','M3','R3','Q3',
 'T4','D4a','A4','PON4','D4b','M4','R4','Q4',
 'GL','RF1','RF2','RF3','RF4','VER','SIGF','CI','COMPITI']
def path(n): return SIG if n=='sigla_in' else SIGF if n=='SIGF' else f'{O}/{n}.mp4'
def probe(p,k='duration'):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries',f'format={k}','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def lufs(wav):
    r=subprocess.run(['ffmpeg','-nostats','-i',wav,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
def prof_gain(n):
    """gain costante per i pezzi del docente verso -16 LUFS"""
    w=f'{W}/tmp/{n}_a.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',path(n),'-vn','-ac','2','-ar','48000',w],check=True)
    return -16-lufs(w)
def main(final='final.mp4'):
    os.makedirs(f'{W}/tmp',exist_ok=True)
    items=[];tl=[];t=0.0
    names=[n for n in ORDER if os.path.exists(path(n))]
    missing=[n for n in ORDER if n not in names]; print('mancano',missing)
    # trans: clip di dissolvenza tra pezzi consecutivi
    vl=[];al=[];prev=None
    for i,n in enumerate(names):
        p=path(n); d=probe(p)
        if prev is not None:
            # dissolvenza 0.8 s da ultimo fotogramma a primo fotogramma
            tp=f'{W}/tmp/tr_{i}.mp4'
            subprocess.run(['ffmpeg','-v','error','-y','-sseof','-0.1','-i',path(prev),'-frames:v','1',f'{W}/tmp/l_{i}.png'],check=True)
            subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-frames:v','1',f'{W}/tmp/f_{i}.png'],check=True)
            subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t','0.8','-i',f'{W}/tmp/l_{i}.png','-loop','1','-framerate','30','-t','0.8','-i',f'{W}/tmp/f_{i}.png','-filter_complex','[0][1]xfade=transition=fade:duration=0.8:offset=0,format=yuv420p,scale=1920:1080','-frames:v','24','-c:v','libx264','-crf','17','-preset','veryfast',tp],check=True)
            vl.append(tp); 
            ta=f'{W}/tmp/tr_{i}.wav'
            subprocess.run(['ffmpeg','-v','error','-y','-i',f'{SND}/trans.wav','-t','0.8','-af','aresample=48000,aformat=channel_layouts=stereo,volume=-4dB,afade=t=out:st=0.5:d=0.3,apad=whole_dur=0.8','-ar','48000',ta],check=True)
            al.append(ta); t+=0.8
        # pezzo
        wav=f'{W}/tmp/{n}_a.wav'
        g=0
        if n.startswith('D'): g=prof_gain(n)
        vp=f'{W}/tmp/{n}_v.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-an','-vf','fps=30,scale=1920:1080,format=yuv420p','-frames:v',str(int(round(d*30))),'-c:v','libx264','-preset','veryfast','-crf','17',vp],check=True)
        dv=probe(vp); 
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vn','-ac','2','-ar','48000','-af',f'volume={g:.2f}dB,alimiter=limit=0.89:level=disabled,apad=whole_dur={dv:.4f}','-t',f'{dv:.4f}',wav],check=True)
        tl.append([n,round(t,3),round(dv,3)]); t+=dv; vl.append(vp); al.append(wav)
        prev=n
    open(f'{W}/tmp/v.txt','w').write(''.join(f"file '{x}'\n" for x in vl))
    open(f'{W}/tmp/a.txt','w').write(''.join(f"file '{x}'\n" for x in al))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{W}/tmp/a.txt','-c','copy',f'{W}/tmp/all.wav'],check=True)
    L=lufs(f'{W}/tmp/all.wav'); gg=-16-L; print('LUFS',L,'gain',gg)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/tmp/all.wav','-af',f'volume={gg:.2f}dB,alimiter=limit=0.89:level=disabled,aresample=192000,alimiter=limit=0.84:attack=1:release=30:level=disabled,aresample=48000','-ar','48000',f'{W}/tmp/all_n.wav'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{W}/tmp/v.txt','-i',f'{W}/tmp/all_n.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',final],check=True)
    json.dump(tl,open(f'{W}/timeline.json','w'))
    print('durata',probe(final),'finale',round(t,2))
if __name__=='__main__': main(sys.argv[1] if len(sys.argv)>1 else f'{W}/final.mp4')
