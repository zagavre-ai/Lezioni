import json,os,subprocess,shutil
from playwright.sync_api import sync_playwright
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
def sh(c): subprocess.run(c,shell=True,check=True)
def frames_times(events,dur,pre=0.12,post=0.6):
    """istanti da rendere: fitti vicino agli eventi, uno per le pause. ritorna lista (t,durata)"""
    fr=1/30; dense=set()
    for e in events:
        a=int(max(0,e-pre)*30); b=int(min(dur,e+post)*30)+1
        for k in range(a,b): dense.add(k)
    dense.add(0); dense.add(int(dur*30)-1 if dur>0 else 0)
    ks=sorted(k for k in dense if k<int(dur*30)+1)
    out=[]
    for i,k in enumerate(ks):
        nk=ks[i+1] if i+1<len(ks) else int(round(dur*30))
        out.append((k/30,max(1,nk-k)/30))
    return out
def render_track(html,events,dur,out,workdir,w=1920,h=1080,extra_js=None,crf=17):
    """html: pagina con render(t). events: istanti con cambio. out: mp4 muto, durata dur"""
    shutil.rmtree(workdir,ignore_errors=True); os.makedirs(workdir)
    ft=frames_times(events,dur)
    lst=[]
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=CH,args=['--no-sandbox']); pg=br.new_page(viewport={'width':w,'height':h})
        pg.goto('file://'+html); pg.wait_for_timeout(500)
        for i,(t,d) in enumerate(ft):
            pg.evaluate(f'render({t})'); fn=f'{workdir}/f{i:06d}.png'; pg.screenshot(path=fn)
            lst.append(f"file '{fn}'\nduration {d:.5f}")
        br.close()
    lst.append(f"file '{fn}'")
    open(workdir+'/l.txt','w').write('\n'.join(lst))
    sh(f"ffmpeg -v error -y -f concat -safe 0 -i {workdir}/l.txt -vf fps=30,format=yuv420p -c:v libx264 -preset veryfast -crf {crf} -t {dur:.4f} {out}")
    shutil.rmtree(workdir,ignore_errors=True)
