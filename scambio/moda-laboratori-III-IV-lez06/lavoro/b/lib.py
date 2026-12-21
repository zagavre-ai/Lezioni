import json,os,subprocess,math,shutil,hashlib
from playwright.sync_api import sync_playwright
W='/home/user/w'; B=f'{W}/b'; OUT=f'{W}/out'; os.makedirs(OUT,exist_ok=True)
FPS=30
def sh(cmd,**k):
    r=subprocess.run(cmd,shell=isinstance(cmd,str),capture_output=True,text=True,**k)
    if r.returncode: raise RuntimeError(f'{cmd}\n{r.stderr[-1500:]}')
    return r.stdout
def probe(f):
    return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def render_scene(html,data,T,events,name,anim=0.6,pre=0.05,dataFn='setData',viewport=(1920,1080),every=None):
    """Rende una scena HTML (render(t)) in un mp4 muto a 30 fps. Gli unici fotogrammi catturati sono quelli
    vicini agli eventi di animazione; gli altri riusano l'ultimo."""
    d=f'{OUT}/{name}_fr'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    n=int(round(T*FPS)); need=set([0,n-1])
    for e in events:
        for f in range(max(0,int((e-pre)*FPS)),min(n,int((e+anim)*FPS)+2)): need.add(f)
    if every: need.update(range(0,n,every))
    lst=[]; last=None
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        pg=br.new_page(viewport={'width':viewport[0],'height':viewport[1]})
        pg.goto('file://'+html); pg.wait_for_timeout(300)
        pg.evaluate("Promise.all([document.fonts.load('40px Fig'),document.fonts.load('40px FigB'),document.fonts.load('40px FigS'),document.fonts.load('40px FigM'),document.fonts.load('40px Bri')])"); pg.wait_for_timeout(400)
        pg.evaluate(f"{dataFn}({json.dumps(data)})"); pg.wait_for_timeout(300)
        for f in range(n):
            if f in need or last is None:
                pg.evaluate(f"render({f/FPS})"); path=f'{d}/f{f:06d}.png'; pg.screenshot(path=path); last=path
            lst.append(last)
        br.close()
    # raggruppa uguali
    L=[];
    for pth in lst:
        if L and L[-1][0]==pth: L[-1][1]+=1
        else: L.append([pth,1])
    with open(f'{d}/list.txt','w') as fh:
        for pth,c in L: fh.write(f"file '{pth}'\nduration {c/FPS:.5f}\n")
        fh.write(f"file '{L[-1][0]}'\n")
    out=f'{OUT}/{name}_muto.mp4'
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{d}/list.txt','-vf',f'fps={FPS},format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-frames:v',str(n),out])
    shutil.rmtree(d,ignore_errors=True)
    return out
