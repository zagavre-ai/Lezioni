import json,os,subprocess,shutil
from playwright.sync_api import sync_playwright
W='/tmp/claude-0/s/951941295389/scratchpad/w/'
B=W+'b/'
FPS=30
def browser(p):
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    return br,br.new_page(viewport={'width':1920,'height':1080})
def frames(pg,dur,events,d,pre=0.15,post=0.55,call='render',full=False):
    """renderizza i fotogrammi solo vicino agli eventi; restituisce lista (png,n_fotogrammi)"""
    os.makedirs(d,exist_ok=True)
    N=max(1,int(round(dur*FPS)))
    act=set()
    for e in events:
        for i in range(max(0,int((e-pre)*FPS)),min(N,int((e+post)*FPS)+1)): act.add(i)
    if full: act=set(range(0,N,3))
    act.add(0); act.add(N-1)
    out=[];last=None;cnt=0;k=0
    for i in range(N):
        if i in act or last is None:
            pg.evaluate(f'{call}({i/FPS})'); fn=f'{d}/f{k:05d}.png'; pg.screenshot(path=fn); k+=1
            if last: out.append((last,cnt))
            last=fn;cnt=1
        else: cnt+=1
    out.append((last,cnt)); return out
def seq_to_video(runs,out,extra_vf=''):
    lst=out+'.txt'
    with open(lst,'w') as f:
        for fn,n in runs: f.write(f"file '{fn}'\nduration {n/FPS:.6f}\n")
        f.write(f"file '{runs[-1][0]}'\n")
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-vf','fps=30,format=yuv420p'+extra_vf,'-c:v','libx264','-preset','veryfast','-crf','17','-r','30',out],check=True)
    return out
def dur(f):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
