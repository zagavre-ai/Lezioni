import sys,json,os,numpy as np,subprocess,soundfile as sf
from lib import *
from slides import *
from prof import *
from playwright.sync_api import sync_playwright
FPS=30
def mask():
    from PIL import Image,ImageDraw
    f=W+'/mask128.png'
    if not os.path.exists(f):
        big=Image.new('L',(512,512),0);ImageDraw.Draw(big).ellipse((0,0,511,511),fill=255);big.resize((128,128),Image.LANCZOS).save(f)
    return f
def build(pid,tag=''):
    info=json.load(open(W+'/pieces.json'))[pid];R=info['R'];P=[p for p in PL if p['id']==pid][0]
    out=W+f'/pz/{pid}';os.makedirs(out,exist_ok=True)
    dur=info['dur'];nF=int(round(dur*FPS))
    # audio
    x=X();a=np.concatenate([x[int(s*SR):int(e*SR)] for s,e in R]);n=int(nF/FPS*SR)
    a=a[:n] if len(a)>=n else np.concatenate([a,np.zeros(n-len(a),np.float32)])
    k=int(0.015*SR);a[:k]*=np.linspace(0,1,k);a[-k:]*=np.linspace(1,0,k)
    sf.write(out+'/audio.wav',a,SR,subtype='FLOAT')
    # stati
    SL=P['slides'];starts=[]
    for si,s in enumerate(SL):
        ts=[lmap(R,t-0.10) for t in s['t0']];starts.append(ts)
    def state(t):
        si=0
        for i,ts in enumerate(starts):
            if ts[0]<=t or i==0: si=i
        ts=starts[si];k=0
        for j,x_ in enumerate(ts):
            if x_<=t:k=j
        p=min(1,max(0,(t-ts[k])/0.30)) if t>=ts[k] else 0
        return si,k,p
    keys=[];
    for f in range(nF):
        si,k,p=state(f/FPS);keys.append((si,k,round(p*8)))
    need=sorted(set(keys))
    with sync_playwright() as pw:
        br=browser(pw);pg=br.new_page(viewport={'width':1920,'height':1080});cur=None
        for key in need:
            f_=out+'/s%03d_%d_%d.png'%key
            if os.path.exists(f_):continue
            si,k,p8=key;s=SL[si]
            if cur!=si:
                pg.set_content(page_html(s['kick'],s['title'],espandi(s['cards']),s['kw'],s['page'],True));pg.wait_for_timeout(150);pg.evaluate('layout()');cur=si
            pg.evaluate(f'draw({k},{p8/8})');pg.screenshot(path=f_,type='png')
        br.close()
    # lista concat
    L=[];prev=None;cnt=0
    def push():
        if prev is not None:L.append((prev,cnt))
    for key in keys:
        if key==prev:cnt+=1
        else:
            push();prev=key;cnt=1
    push()
    with open(out+'/list.txt','w') as fh:
        for key,c in L: fh.write("file '%s'\nduration %.5f\n"%(out+'/s%03d_%d_%d.png'%key,c/FPS))
        fh.write("file '%s'\n"%(out+'/s%03d_%d_%d.png'%L[-1][0]))
    # video: circle trims
    fl=[];lab=[]
    for i,(s,e) in enumerate(R):
        fl.append(f'[1:v]trim=start={s:.4f}:end={e:.4f},setpts=PTS-STARTPTS,fps=30[c{i}]');lab.append(f'[c{i}]')
    fl.append(''.join(lab)+f'concat=n={len(R)}:v=1:a=0[cc]')
    fl.append('[cc]scale=128:128:flags=lanczos,format=rgba[cr]')
    fl.append('[2:v]format=gray[m]')
    fl.append('[cr][m]alphamerge[ca]')
    fl.append(f'[0:v]fps=30,format=yuv420p[bg]')
    fl.append('[bg][ca]overlay=1591:122:format=auto,format=yuv420p,trim=end_frame=%d[v]'%nF)
    r=subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',out+'/list.txt','-i',W+'/circle.mp4','-loop','1','-i',mask(),'-filter_complex',';'.join(fl),'-map','[v]','-c:v','libx264','-preset','veryfast','-crf','16','-r','30','-an',out+'/video.mp4'],capture_output=True,text=True)
    print(pid,'frames',nF,'png',len(need),r.stderr[-300:])
if __name__=='__main__':
    for pid in sys.argv[1:]: build(pid)
