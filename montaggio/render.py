import json, os, subprocess, shutil
from playwright.sync_api import sync_playwright
FPS=30
def render_scene(html, scene, dur, outdir, windows=None, img_kw=None):
    """rende i fotogrammi; windows=[(a,b)...] intervalli attivi (None=tutto). ritorna lista (file,durata_s) """
    os.makedirs(outdir,exist_ok=True)
    n=int(round(dur*FPS)); need=set()
    if windows is None: need=set(range(n))
    else:
        need.add(0)
        for a,b in windows:
            for i in range(max(0,int(a*FPS)),min(n,int(b*FPS)+1)): need.add(i)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+html); pg.wait_for_timeout(300)
        pg.evaluate('s=>setScene(s)',scene); pg.wait_for_timeout(250)
        seq=[];last=None
        for i in range(n):
            if i in need:
                f=f'{outdir}/{i:06d}.png'
                if not os.path.exists(f):
                    pg.evaluate(f'render({i/FPS})'); pg.screenshot(path=f)
                last=f
            seq.append(last)
        br.close()
    # comprimi in (file,durata)
    out=[];
    for f in seq:
        if out and out[-1][0]==f: out[-1][1]+=1
        else: out.append([f,1])
    return [(f,k/FPS) for f,k in out]
def write_concat(lst, path):
    with open(path,'w') as o:
        for f,d in lst: o.write(f"file '{f}'\nduration {d:.6f}\n")
        o.write(f"file '{lst[-1][0]}'\n")
def concat_to_mp4(lst, out, crf=12):
    c=out+'.txt'; write_concat(lst,c)
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',c,'-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf',str(crf),'-an',out],check=True)
