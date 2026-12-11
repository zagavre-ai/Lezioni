import json,subprocess,os,sys
from playwright.sync_api import sync_playwright
_pw=None;_br=None
def browser():
    global _pw,_br
    if _br is None:
        _pw=sync_playwright().start(); _br=_pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    return _br
def render_scene(html,events,total,out,fps=30,win=0.5,pre=None,still=None,viewport=(1920,1080)):
    """html: file path con render(t). events: tempi in cui parte un'animazione. total: durata. out: mp4 muto."""
    N=int(round(total*fps))
    act=[False]*N
    for e in events:
        a=int(e*fps)-1; b=int((e+win)*fps)+2
        for f in range(max(0,a),min(N,b)): act[f]=True
    act[0]=True
    fr=[];i=0
    while i<N:
        if act[i]: fr.append([i,1]); i+=1
        else:
            j=i
            while j<N and not act[j]: j+=1
            # frame fermo: renderizzo il primo, tengo fino a j (se i>0 e prima era attivo uso i-? )
            fr.append([i,j-i]); i=j
    pg=browser().new_page(viewport={'width':viewport[0],'height':viewport[1]})
    pg.goto('file://'+html); pg.wait_for_timeout(500)
    if pre: pg.evaluate(pre)
    d=out+'.d'; os.makedirs(d,exist_ok=True)
    lst=[]
    for k,(f,n) in enumerate(fr):
        pg.evaluate(f"render({f/fps})")
        p=f'{d}/{k:06d}.jpg'; pg.screenshot(path=p,type='jpeg',quality=93)
        lst.append(f"file '{p}'\nduration {n/fps:.5f}")
    lst.append(f"file '{p}'")
    open(out+'.txt','w').write('\n'.join(lst))
    if still:
        pg.evaluate(f"render({still})"); pg.screenshot(path=out.replace('.mp4','.png'),type='png')
    pg.close()
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',out+'.txt','-vf',f'fps={fps},format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17',out],check=True)
    subprocess.run(['rm','-rf',d,out+'.txt'])
    return len(fr)
