import os, sys, subprocess, json
from PIL import Image
sys.path.insert(0,'/home/user/lav/build')
from core import *
import ui, lez
from lez import SL, BLK
# mappa pagine (come nella dispensa): copertina 1, poi nell'ordine del video
PAGE={}; _p=1
for n in (1,2,3,4):
    for s in SL:
        if s['arg']==n: _p+=1; PAGE[s['id']]=_p
    for k in ('APPROF','MAPPA','SCHEMA'): _p+=1; PAGE[f'{k}{n}']=_p
_p+=1; PAGE['GLOSS']=_p; _p+=1; PAGE['MAPPAF']=_p
def mask():
    p=TMP+'/mask.png'
    if not os.path.exists(p):
        from PIL import ImageDraw
        m=Image.new('L',(412*4,309*4),0); ImageDraw.Draw(m).rounded_rectangle((0,0,412*4-1,309*4-1),radius=18*4,fill=255)
        m.resize((412,309),Image.LANCZOS).save(p)
    return p
def prof_audio(a,b,out):
    d=b-a
    pre=f'-ss {a:.3f} -t {d:.3f} -i {SRC}'
    base='highpass=f=70,afftdn=nr=6:nf=-45'
    o=subprocess.run(f'ffmpeg -v info {pre} -af "{base},loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json" -f null -',shell=True,capture_output=True,text=True).stderr
    j=json.loads(o[o.rindex('{'):o.rindex('}')+1])
    ln=f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    sh(f'ffmpeg -y -v error {pre} -af "{base},{ln},aresample=48000,pan=stereo|c0=c0|c1=c0,afade=t=in:d=0.04,afade=t=out:st={d-0.06:.3f}:d=0.06,atrim=0:{d:.4f}" -ar 48000 {out}')
def states(s):
    ss=[(s['a'],None)]+[(t,i) for t,i in s['act']]
    return ss
def build_prof(n,rend,first_page_png=None):
    a,b=BLK[n]; N=int(round((b-a)*30)); d=N/30
    items=[]  # (frame_start, png)
    prev=None
    for s in [x for x in SL if x['arg']==n]:
        for k,(t,i) in enumerate(states(s)):
            png=f'{TMP}/p_{s["id"]}_{"n" if i is None else i}.png'
            if not os.path.exists(png): rend.slide(s,i,PAGE[s['id']],png)
            fi=int(round((t-a)*30)) if k>0 else int(round((s['a']-a)*30))
            items.append((fi,png,k==0))
    k=0
    while k+1<len(items):
        if items[k+1][0]<=items[k][0]:
            items[k+1]=(items[k][0],items[k+1][1],items[k][2] or items[k+1][2]); del items[k]
        else: k+=1
    # lista fotogrammi con dissolvenze
    seq=[]  # (png, nframes)
    for j,(fi,png,newslide) in enumerate(items):
        end=items[j+1][0] if j+1<len(items) else N
        L=end-fi
        if j>0:
            nb=min(6 if newslide else 3,L-1)
            A=Image.open(items[j-1][1]).convert('RGB'); B=Image.open(png).convert('RGB')
            for q in range(nb):
                bp=f'{TMP}/bl_{n}_{j}_{q}.png'; Image.blend(A,B,(q+1)/(nb+1)).save(bp); seq.append((bp,1))
            seq.append((png,L-nb))
        else: seq.append((png,L))
    assert sum(x[1] for x in seq)==N,(sum(x[1] for x in seq),N)
    lst=f'{TMP}/prof{n}.txt'
    with open(lst,'w') as f:
        for p,k in seq: f.write(f"file '{p}'\nduration {k/30:.5f}\n")
        f.write(f"file '{seq[-1][0]}'\n")
    wav=f'{TMP}/prof{n}.wav'; prof_audio(a,b,wav)
    fc=("[0:v]fps=30,format=rgba[base];"
        "[1:v]crop=180:135:859:342,scale=412:309:flags=lanczos,eq=contrast=1.06:saturation=1.08:brightness=0.01,unsharp=5:5:0.9:3:3:0.0,format=rgba[cam0];"
        "[2:v]format=gray[m];[cam0][m]alphamerge[cam];[base][cam]overlay=1428:148:shortest=1,trim=end_frame=%d,setpts=PTS-STARTPTS[v]"%N)
    inp=['-f','concat','-safe','0','-i',lst,'-ss',f'{a:.3f}','-t',f'{d:.3f}','-i',SRC,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',mask()]
    return enc(f'P{n}',inp,fc,'v',d,wav,fadecol='white',first=False,last=False)
if __name__=='__main__':
    with ui.R() as r:
        for n in map(int,sys.argv[1:]): print(build_prof(n,r))
