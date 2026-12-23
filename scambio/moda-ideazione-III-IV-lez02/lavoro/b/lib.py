import json,os,subprocess,glob,math
from playwright.sync_api import sync_playwright
W='/tmp/claude-0/s/185325064225/scratchpad/w'; B=W+'/b'
EXE=glob.glob('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')[0]
FPS=30
class Br:
    def __enter__(s):
        s.p=sync_playwright().start(); s.br=s.p.chromium.launch(executable_path=EXE,args=['--no-sandbox'])
        s.pg=s.br.new_page(viewport={'width':1920,'height':1080}); return s
    def __exit__(s,*a): s.br.close(); s.p.stop()
    def load(s,html,data):
        s.pg.goto('file://'+html); s.pg.wait_for_timeout(250)
        s.pg.evaluate('d=>setData(d)',data); s.pg.evaluate('document.fonts.ready')
def frame_times(events,dur,anim=0.45):
    """lista di (t, durata_in_frame): frame unici durante le animazioni, uno solo di attesa fra gli eventi"""
    ev=sorted(set(round(e*FPS)/FPS for e in events if e<dur))+[dur]
    out=[]
    n=int(round(dur*FPS)); 
    f=0
    ev_f=[int(round(e*FPS)) for e in ev]
    ev_f[-1]=n
    for i in range(len(ev_f)-1):
        a,b=ev_f[i],ev_f[i+1]
        na=min(b-a,int(anim*FPS)+1)
        for k in range(na): out.append((( a+k)/FPS,1))
        if b-a>na:
            out[-1]=(out[-1][0],1+(b-a-na))  # ultimo frame dell'animazione tenuto fino all'evento successivo
    return out
def render(br,html,data,events,dur,outmp4,anim=0.45,full=False,fade=(0.3,0.3),fadecol='white'):
    """rende frame unici e li concatena a 30 fps. full=True: ogni frame"""
    br.load(html,data)
    ft=[(i/FPS,1) for i in range(int(round(dur*FPS)))] if full else frame_times(events,dur,anim)
    d=outmp4+'.fr'; os.makedirs(d,exist_ok=True)
    lst=[]
    for i,(t,n) in enumerate(ft):
        fn=f'{d}/{i:06d}.jpg'
        br.pg.evaluate(f'render({t:.4f})'); br.pg.screenshot(path=fn,type='jpeg',quality=93)
        lst.append(f"file '{fn}'\nduration {n/FPS:.5f}")
    lst.append(f"file '{fn}'")
    open(outmp4+'.txt','w').write('\n'.join(lst))
    vf=f'fps={FPS},format=yuv420p'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',outmp4+'.txt','-vf',vf,'-r',str(FPS),'-c:v','libx264','-preset','veryfast','-crf','17',outmp4],check=True)
    subprocess.run(['rm','-rf',d])
def dur(path):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path],capture_output=True,text=True).stdout)
