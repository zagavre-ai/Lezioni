import sys, os, json, re, subprocess
from montaggio import *
import prof
FINAL='Scienze_umane_Lez22_Parte1_1080p'
def clip_info(n,kind):
    if kind=='prof': return json.load(open(OUT+f'/{n}.json'))['frames']
    return json.load(open(OUT+f'/{n}.ok'))['frames']
def main():
    S=specs(); order=[s[0] for s in S]; kinds={s[0]:s[1] for s in S}
    fr={n:clip_info(n,kinds[n]) for n in order}
    # timeline
    t=0;TL=[]
    for n in order:
        TL.append([n,round(t,3),round(fr[n]/FPS,3)]); t+=fr[n]/FPS
    json.dump(TL,open(OUT+'/timeline_Parte1.json','w'))
    # video: concat copy
    with open(OUT+'/concat.txt','w') as f:
        for n in order: f.write(f"file '{OUT}/{n}.mp4'\n")
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',OUT+'/concat.txt','-c','copy',OUT+'/video_all.mp4'])
    # audio
    parts=[]
    for n in order:
        x=load_audio(OUT+f'/{n}.wav'); need=fr[n]*1600
        if len(x)<need: x=np.pad(x,((0,need-len(x)),(0,0)))
        parts.append(x[:need])
    A_=np.concatenate(parts); l=lufs(A_); g=10**((-16-l)/20); A_=A_*g
    A_.astype(np.float32).tofile(OUT+'/audio_pre.f32')
    run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i',OUT+'/audio_pre.f32','-af','acompressor=threshold=0.18:ratio=2.5:attack=8:release=120:makeup=1,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000','-c:a','pcm_s16le',OUT+'/audio_all.wav'])
    r=subprocess.run(['ffmpeg','-nostats','-i',OUT+'/audio_all.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    print('audio finale',re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1],'TP',re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
    outv=OUT+'/'+FINAL+'.mp4'
    run(['ffmpeg','-v','error','-y','-i',OUT+'/video_all.mp4','-i',OUT+'/audio_all.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',outv])
    print('fatto',outv,os.path.getsize(outv)/1e6,'MB', t/60,'min')
if __name__=='__main__':
    SPECS=specs(); main()
