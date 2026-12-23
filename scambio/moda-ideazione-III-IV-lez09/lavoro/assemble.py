import json,os,sys,subprocess
sys.path.insert(0,'/work/build')
import lesson, voices as V
from lesson import CLIPS,OUT,SND
W='/work'
SIGIN=f'{W}/sigla_in.mp4'; SIGFIN='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
VF="scale=1920:1080:flags=lanczos,fps=30,format=yuv420p,setsar=1"
def sh(c): subprocess.run(c,shell=True,check=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def std(src,out):
    if os.path.exists(out): return out
    sh(f'ffmpeg -v error -y -i "{src}" -vf "{VF}" -af "aresample=48000,aformat=channel_layouts=stereo" -c:v libx264 -preset veryfast -crf 14 -c:a pcm_s16le -ar 48000 {out}')
    return out
def mkclip(name):
    c=CLIPS[name]; out=f'{OUT}/{name}.mkv'
    d=c['dur']; ins=f'-i {c["video"]}'; fl=[];labels=[];k=1
    if c['voice']:
        ins+=f' -i {V.ensure(c["voice"])}'
        fl.append(f'[{k}:a]aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.03,areverse,afade=t=in:d=0.04,areverse,adelay={int(c["lead"]*1000)}|{int(c["lead"]*1000)}[v]');labels.append('[v]');k+=1
    if c['jingle']:
        ins+=f' -i {SND}/{c["jingle"]}'
        fl.append(f'[{k}:a]aresample=48000,volume={c["jvol"]},adelay={int(c["jt"]*1000)}|{int(c["jt"]*1000)}[j]');labels.append('[j]');k+=1
    if not labels: fl.append(f'anullsrc=r=48000:cl=mono,atrim=0:{d}[s]');labels.append('[s]')
    fl.append(''.join(labels)+f'amix=inputs={len(labels)}:normalize=0:duration=longest,apad,atrim=0:{d:.3f},aformat=channel_layouts=stereo[a]')
    sh(f'ffmpeg -v error -y {ins} -filter_complex "{";".join(fl)}" -map 0:v -map "[a]" -t {d:.3f} -c:v copy -c:a pcm_s16le -ar 48000 {out}')
    return out
SEQ=[('SIG','sigla_in'),('COV','COVER'),('DI','intro'),
 ('T1','T1'),('D1','A1'),('A1','IN1'),('R1','R1'),('Q1','Q1'),
 ('T2','T2'),('D2a','A2a'),('A2','IN2'),('D2b','A2b'),('M1','M1'),('R2','R2'),('Q2','Q2'),
 ('T3','T3'),('D3a','A3a'),('A3','IN3'),('D3b','A3b'),('M2','M2'),('R3','R3'),('Q3','Q3'),
 ('T4','T4'),('D4','A4'),('A4','IN4'),('M3','M3'),('R4','R4'),('Q4','Q4'),
 ('T5','T5'),('D5a','A5a'),('A5','IN5'),('D5b','A5b'),('M4','M4'),('R5','R5'),('Q5','Q5'),
 ('T6','T6'),('D6','A6'),('A6','IN6'),('M5','M5'),('R6','R6'),('Q6','Q6'),
 ('GL','GL'),('RF','RF'),('MF','MF'),('VER','VER'),('FIN','sigla_fin'),('CI','CINTRO'),('CO','COMPITI')]
def source(src):
    if src=='sigla_in': return std(SIGIN,f'{OUT}/sigla_in.mkv')
    if src=='sigla_fin': return std(SIGFIN,f'{OUT}/sigla_fin.mkv')
    if src=='intro' or src.startswith('A') and src[1:].rstrip('ab').isdigit() and src not in CLIPS: return f'/work/prof/{src}.mkv'
    return mkclip(src)
GAP=0.8
def gap(a,b,i):
    out=f'{OUT}/gap{i}.mkv'
    if os.path.exists(out): return out
    A=f'{OUT}/g{i}_a.png';B=f'{OUT}/g{i}_b.png'
    da=dur(a)
    sh(f'ffmpeg -v error -y -sseof -0.1 -i {a} -frames:v 1 -update 1 {A}')
    sh(f'ffmpeg -v error -y -i {b} -frames:v 1 {B}')
    sh(f'ffmpeg -v error -y -loop 1 -framerate 30 -t {GAP} -i {A} -loop 1 -framerate 30 -t {GAP} -i {B} -i {SND}/trans.wav -filter_complex "[0:v][1:v]xfade=transition=fade:duration={GAP}:offset=0,format=yuv420p[v];[2:a]atrim=0:{GAP},afade=t=out:st={GAP-0.4}:d=0.4,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{GAP}[a]" -map "[v]" -map "[a]" -t {GAP} -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p -r 30 -c:a pcm_s16le -ar 48000 {out}')
    os.remove(A);os.remove(B)
    return out
if __name__=='__main__':
    lesson.build()
    files=[];tl=[];t=0.0;prev=None
    for i,(name,src) in enumerate(SEQ):
        f=source(src); d=dur(f)
        if prev:
            g=gap(prev,f,i); files.append(g); t+=GAP
        files.append(f); tl.append([name,round(t,3),round(d,3)]); t+=d; prev=f
    open(f'{OUT}/lista.txt','w').write(''.join(f"file '{f}'\n" for f in files))
    json.dump(tl,open(f'{OUT}/timeline.json','w'))
    print('totale',round(t,1),'s',round(t/60,1),'min')
