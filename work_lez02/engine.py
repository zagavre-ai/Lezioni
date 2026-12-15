import json,subprocess,os,sys
from playwright.sync_api import sync_playwright
def samples(T,events,cont=False,win=0.7):
    if cont:return [i/30 for i in range(int(T*30))]
    s={0.0}
    for e in events:
        for i in range(int(win*30)+1):
            t=e+i/30
            if t<T:s.add(round(t,4))
    return sorted(s)
def render_scene(html,P,T,events,out,cont=False,extra_js=None,fps=30):
    """rende html con window.P=P; campiona solo attorno agli eventi, il resto è fermo. out: mp4 silenzioso."""
    ss=samples(T,events,cont)
    tmp=out+'_f';os.makedirs(tmp,exist_ok=True)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.add_init_script('window.P='+json.dumps(P,ensure_ascii=False))
        pg.goto('file://'+html);pg.wait_for_timeout(600)
        pg.evaluate('Promise.all([document.fonts.load("40px Fig"),document.fonts.load("30px FigB"),document.fonts.load("40px Bri"),document.fonts.load("22px FigS")]).then(()=>{if(window.layout)window.layout();return 1})')
        lst=[]
        for i,t in enumerate(ss):
            pg.evaluate(f'render({t})');f=f'{tmp}/{i:06d}.png';pg.screenshot(path=f);lst.append(f)
        br.close()
    with open(out+'.txt','w') as fl:
        for i,t in enumerate(ss):
            d=(ss[i+1] if i+1<len(ss) else T)-t
            fl.write(f"file '{lst[i]}'\nduration {max(d,1/60):.4f}\n")
        fl.write(f"file '{lst[-1]}'\n")
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',out+'.txt','-vf',f'fps={fps},format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-t',f'{T:.3f}',out],check=True)
    subprocess.run(['rm','-rf',tmp,out+'.txt'])
    return ss
