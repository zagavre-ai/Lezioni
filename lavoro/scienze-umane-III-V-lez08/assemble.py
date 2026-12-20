# -*- coding: utf-8 -*-
import os, sys, json, subprocess, re
sys.path.insert(0,'/home/user/lav/src')
import final, core, lib, contenuto as c
OUT=core.OUT; LAV=core.LAV
NAME='Scienze_umane_Lez8_Parte1_1080p'
def names():
    return [n for n,_ in final.sequence()]
def main():
    ns=names(); miss=[n for n in ns if not os.path.exists(OUT+n+'.mp4')]
    if miss: print('mancano',miss); sys.exit(1)
    lst=LAV+'concat.txt'; open(lst,'w').write('\n'.join(f"file '{OUT}{n}.mp4'" for n in ns))
    # timeline
    t=0; tl=[]; mark={}
    for n in ns:
        d=lib.dur(OUT+n+'.mp4'); tl.append((n,t,d))
        t+=d
    # video copy
    v=LAV+'v_only.mp4'
    core.sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-an','-c:v','copy',v])
    # audio decodificato continuo
    w=LAV+'audio_all.wav'
    vd=lambda n: float(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration','-of','csv=p=0',OUT+n+'.mp4'],capture_output=True,text=True).stdout)
    cmd=['ffmpeg','-v','error','-y']
    for n in ns: cmd+=['-i',OUT+n+'.mp4']
    fc=''.join(f'[{i}:a]aresample=48000,atrim=0:{vd(n):.5f},asetpts=PTS-STARTPTS[a{i}];' for i,n in enumerate(ns))+''.join(f'[a{i}]' for i in range(len(ns)))+f'concat=n={len(ns)}:v=0:a=1[o]'
    core.sh(cmd+['-filter_complex',fc,'-map','[o]','-ac','2','-c:a','pcm_s16le',w])
    m=subprocess.run(['ffmpeg','-hide_banner','-i',w,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',m)[-1]); TP=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',m)[-1])
    gain=max(-4,min(4,-16-I))
    print('LUFS',I,'picco',TP,'gain',gain)
    out=LAV+NAME+'.mp4'
    core.sh(['ffmpeg','-v','error','-y','-i',v,'-i',w,'-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={gain}dB,alimiter=limit=0.70:level=disabled','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out])
    json.dump(tl,open(LAV+'tl_pezzi.json','w'),indent=1)
    print(out,t,os.path.getsize(out)/1e6,'MB')
if __name__=='__main__': main()
