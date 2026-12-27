import json, os, subprocess, sys, shutil, time
from multiprocessing import Pool
from playwright.sync_api import sync_playwright
CHR='/opt/pw-browsers/chromium'
SC='/home/user/work/build/scene/'
def _page(p,html,data):
    br=p.chromium.launch(executable_path=CHR,args=['--allow-file-access-from-files','--font-render-hinting=none'])
    pg=br.new_page(viewport={'width':1920,'height':1080})
    pg.add_init_script('window.DATA='+json.dumps(data,ensure_ascii=False))
    pg.goto('file://'+SC+html); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    pg.evaluate('window.INIT&&window.INIT()'); pg.wait_for_timeout(150)
    pg.evaluate('document.fonts.ready'); return br,pg
def _work(a):
    html,data,frames,outdir=a
    with sync_playwright() as p:
        br,pg=_page(p,html,data)
        for i in frames:
            pg.evaluate(f'render({i/30})')
            pg.screenshot(path=f'{outdir}/f{i:06d}.jpg',type='jpeg',quality=94)
        br.close()
    return len(frames)
def render_scene(html,data,dur,outdir,workers=3):
    """rende solo i fotogrammi che cambiano; scrive outdir/lista.txt per ffmpeg concat. Ritorna (n_fotogrammi, n_resi)."""
    os.makedirs(outdir,exist_ok=True); N=int(round(dur*30))
    with sync_playwright() as p:
        br,pg=_page(p,html,data)
        act=pg.evaluate('(N)=>{const r=[];for(let i=0;i<N;i++)r.push(!!ACT(i/30));return r}',N)
        meta=pg.evaluate('window.META||null')
        br.close()
    need=[];prev=True
    for i,a in enumerate(act):
        if a or prev or i==0: need.append(i)
        prev=a
    need=sorted(set(need))
    chunks=[need[k::workers] for k in range(workers)]
    if workers>1 and len(need)>40:
        with Pool(workers) as pool: pool.map(_work,[(html,data,c,outdir) for c in chunks if c])
    else: _work((html,data,need,outdir))
    # lista concat
    srcs=[];last=None;nset=set(need)
    for i in range(N):
        if i in nset: last=i
        srcs.append(last)
    lines=[];i=0
    while i<N:
        j=i
        while j+1<N and srcs[j+1]==srcs[i]: j+=1
        lines.append(f"file 'f{srcs[i]:06d}.jpg'\nduration {(j-i+1)/30:.6f}")
        i=j+1
    lines.append(f"file 'f{srcs[-1]:06d}.jpg'")
    open(f'{outdir}/lista.txt','w').write('\n'.join(lines)+'\n')
    return N,len(need),meta
def snapshot(html,data,t,out):
    with sync_playwright() as p:
        br,pg=_page(p,html,data); pg.evaluate(f'render({t})'); pg.screenshot(path=out); meta=pg.evaluate('window.META||null'); br.close(); return meta
