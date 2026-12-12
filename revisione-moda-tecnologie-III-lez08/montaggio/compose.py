import json,sys,os,subprocess
sys.path.insert(0,'/home/user/work/build')
from lib import *
M=W+'/mat'
PC=json.load(open(M+'/pieces_slides.json'))
os.makedirs(OUT+'/pz',exist_ok=True)
MASK=OUT+'/mask.png'
if not os.path.exists(MASK):
    from PIL import Image,ImageDraw
    im=Image.new('L',(CD*4,CD*4),0);ImageDraw.Draw(im).ellipse((0,0,CD*4-1,CD*4-1),fill=255);im.resize((CD,CD),Image.LANCZOS).save(MASK)
ENC=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-ac','2']
def mp_factory(ranges):
    def mp(t):
        acc=0
        for a,b in ranges:
            if t<a: return acc
            if t<=b: return acc+t-a
            acc+=b-a
        return acc
    return mp
def make_prof(i,force=False):
    p=PC[i];out=f'{OUT}/pz/prof{i:02d}.mp4'
    if os.path.exists(out) and not force: return out
    R_=p['ranges'];mp=mp_factory(R_);D=p['durata']
    # timeline stati
    ev=[]
    for sl in p['slides']:
        for j,t in enumerate(sl['t0']):
            ev.append((max(0,mp(t)-0.15),sl['states'][j]))
    ev[0]=(0,ev[0][1])
    fr=[round(t*30) for t,_ in ev];tot=round(D*30)
    lst=OUT+f'/pz/l{i:02d}.txt';L=[]
    for k,(t,pn) in enumerate(ev):
        n=(fr[k+1] if k+1<len(ev) else tot)-fr[k]
        if n<=0: continue
        L.append(f"file '{pn}'\nduration {n/30:.5f}")
    L.append(f"file '{ev[-1][1]}'")
    open(lst,'w').write('\n'.join(L))
    nr=len(R_)
    ins=['-f','concat','-safe','0','-i',lst,'-loop','1','-i',MASK]
    for a,b in R_: ins+=['-ss',f'{a}','-t',f'{b-a:.3f}','-i',M+'/lez.mp4']
    for a,b in R_: ins+=['-ss',f'{a}','-t',f'{b-a:.3f}','-i',M+'/prof_clean.wav']
    vf=''.join(f"[{2+k}:v]crop=60:60:780:407,setpts=PTS-STARTPTS[v{k}];" for k in range(nr))
    vf+=''.join(f'[v{k}]' for k in range(nr))+f'concat=n={nr}:v=1:a=0,scale={CD}:{CD}:flags=lanczos,unsharp=3:3:0.5,eq=contrast=1.05:saturation=1.08,format=yuva420p[c0];'
    vf+=f'[c0][1:v]alphamerge[c];[0:v]fps=30,format=yuv420p[bg];[bg][c]overlay={CX-CD//2}:{CY-CD//2}:format=auto,fade=t=in:st=0:d=0.3:color=white,fade=t=out:st={D-0.3:.3f}:d=0.3:color=white[v]'
    af=''.join(f"[{2+nr+k}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={max(0,b-a-0.02):.3f}:d=0.02[a{k}];" for k,(a,b) in enumerate(R_))
    af+=''.join(f'[a{k}]' for k in range(nr))+f'concat=n={nr}:v=0:a=1,aformat=sample_fmts=fltp:channel_layouts=stereo[a]'
    cmd=['ffmpeg','-v','error','-y']+ins+['-filter_complex',vf+';'+af,'-map','[v]','-map','[a]','-t',f'{D:.3f}']+ENC+[out]
    sh(cmd);return out
if __name__=='__main__':
    for i in map(int,sys.argv[1:]): print(make_prof(i,True),dur(f'{OUT}/pz/prof{i:02d}.mp4'),PC[i]['durata'])
