import sys,os,json,subprocess;sys.path.insert(0,'/home/user/w/lib')
from multiprocessing import Pool
from PIL import Image,ImageDraw
WK='/home/user/w/work/';SRC='/home/user/w/src/video.mp4'
FPS=30
CAM='crop=184:138:865:338,scale=412:309:flags=lanczos,unsharp=5:5:0.9:3:3:0.0,eq=contrast=1.06:saturation=1.05:brightness=0.01,format=rgba'
if not os.path.exists(WK+'mask.png'):
    m=Image.new('L',(412,309),0);ImageDraw.Draw(m).rounded_rectangle((0,0,411,308),16,fill=255);m.save(WK+'mask.png')
def job(a):
    name,i,x,y,png,fi,fo,total=a
    out=f'{WK}seg/{name}_{i:03d}.mp4'
    if os.path.exists(out+'.ok'):return out
    n=round((y-x)*FPS);xs=round(x*FPS)/FPS
    vf=f"[1:v]{CAM}[c];[2:v]format=gray[m];[c][m]alphamerge[cm];[0:v][cm]overlay=1428:148,format=yuv420p"
    if fi:vf+=f",fade=t=in:st=0:d={fi}:color=white"
    if fo:vf+=f",fade=t=out:st={n/FPS-fo:.3f}:d={fo}:color=white"
    vf=vf.replace(',format=yuv420p','',0)
    r=subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',png,'-ss',f'{xs:.4f}','-i',SRC,'-loop','1','-framerate','30','-i',WK+'mask.png','-filter_complex',vf,'-frames:v',str(n),'-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60','-an',out],capture_output=True,text=True)
    if r.returncode:print(out,r.stderr[-400:]);return None
    open(out+'.ok','w').write('1');return out
if __name__=='__main__':
    plan=json.load(open(WK+'plan_prof.json'));J=[]
    only=sys.argv[1:] 
    for p in plan:
        if only and p['name'] not in only:continue
        n=len(p['segs'])
        for i,(x,y,png) in enumerate(p['segs']):
            fi=p['fi'] if i==0 else 0;fo=p['fo'] if i==n-1 else 0
            # fade only over last/first segment if long enough
            J.append((p['name'],i,x,y,png,fi,fo,n))
    with Pool(4) as pl:r=pl.map(job,J)
    print(sum(1 for x in r if x),'/',len(r))
