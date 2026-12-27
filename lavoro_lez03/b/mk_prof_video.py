import json,sys,os,subprocess
sys.path.insert(0,'/home/user/work/b')
from prof import keep,Map,RANGE
from PIL import Image,ImageDraw
W='/home/user/work/'; SRC=W+'mat/Lezione.3.-.Gonna.mp4'
os.makedirs(W+'o',exist_ok=True)
if not os.path.exists(W+'o/mask.png'):
    m=Image.new('L',(560,560),0); ImageDraw.Draw(m).ellipse((0,0,559,559),fill=255); m.resize((140,140),Image.LANCZOS).save(W+'o/mask.png')
def run(c): subprocess.run(c,check=True)
def audio(n):
    iv=keep(n); f=[]
    for i,(a,b) in enumerate(iv): f.append(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}]')
    fc=';'.join(f)+';'+''.join(f'[a{i}]' for i in range(len(iv)))+f'concat=n={len(iv)}:v=0:a=1,aresample=48000,highpass=f=80,afftdn=nr=6:nf=-50[o]'
    open(W+f'o/a{n}.fc','w').write(fc)
    run(['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex_script',W+f'o/a{n}.fc','-map','[o]',W+f'o/prof_T{n}.wav'])
def video(n):
    iv=keep(n); S=json.load(open(W+f's/T{n}.json'))
    bgc=[]
    for k,st in enumerate(S['states']):
        cf=W+f'o/bg{n}_{k}.mp4'; d=max(0.04,st['t1']-st['t0'])
        run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',f'{d:.3f}','-i',st['png'],'-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','-g','30',cf]); bgc.append(cf)
    open(W+f'o/bg{n}.txt','w').write(''.join(f"file '{c}'\n" for c in bgc))
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+f'o/bg{n}.txt','-c','copy',W+f'o/bg{n}.mp4'])
    with open(W+f'o/l{n}.txt','w') as f:
        for st in S['states']: f.write(f"file '{st['png']}'\nduration {max(0.04,st['t1']-st['t0']):.3f}\n")
        f.write(f"file '{S['states'][-1]['png']}'\n")
    clips=[]
    for i,(a,b) in enumerate(iv):
        cf=W+f'o/tc{n}_{i}.mp4'
        run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',SRC,'-an','-vf','fps=30,crop=56:56:782:410,scale=140:140:flags=lanczos,eq=contrast=1.05:saturation=1.08,format=yuv420p','-c:v','libx264','-crf','8','-preset','veryfast',cf]); clips.append(cf)
    open(W+f'o/tc{n}.txt','w').write(''.join(f"file '{c}'\n" for c in clips))
    fc="[1:v]format=rgba[tc];[2:v]format=gray[mk];[tc][mk]alphamerge[tm];[0:v]fps=30,format=yuv420p[bg];[bg][tm]overlay=1570:260:shortest=1,format=yuv420p[o]"
    open(W+f'o/v{n}.fc','w').write(fc)
    run(['ffmpeg','-v','error','-y','-i',W+f'o/bg{n}.mp4','-f','concat','-safe','0','-i',W+f'o/tc{n}.txt','-loop','1','-i',W+'o/mask.png','-filter_complex_script',W+f'o/v{n}.fc','-map','[o]','-t',f"{S['dur']:.3f}",'-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-an',W+f'o/prof_T{n}_v.mp4'])
def lufs(f):
    r=subprocess.run(['ffmpeg','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    i=r.rfind('I:'); return float(r[i+2:].split()[0])
def mux(n):
    L=lufs(W+f'o/prof_T{n}.wav'); g=-16-L
    run(['ffmpeg','-v','error','-y','-i',W+f'o/prof_T{n}_v.mp4','-i',W+f'o/prof_T{n}.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.89:level=disabled','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest',W+f'o/prof_T{n}.mp4'])
    return L,g
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        if not os.path.exists(W+f'o/prof_T{n}.wav'): audio(n)
        video(n); print(n,mux(n),flush=True)
