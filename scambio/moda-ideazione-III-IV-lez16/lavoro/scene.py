# -*- coding: utf-8 -*-
import json,os,subprocess,sys,hashlib
sys.path.insert(0,'/work/build')
from grafica import CSS
from voci import vox,dur
from multiprocessing import Pool
from playwright.sync_api import sync_playwright
O='/work/out/sc'; os.makedirs(O,exist_ok=True)
SUONI='/home/user/Lezioni/kit/suoni/'
EXTRA_CSS=open('/work/build/sc.css').read()
def html_per(cfg):
    h=open('/work/build/sc.html').read().replace('<style id="css"></style>','<style>'+CSS+EXTRA_CSS+'</style>')
    return h
def _chunk(args):
    nome,cfg,a,b,k=args
    hp=f'{O}/{nome}.html'
    out=f'{O}/{nome}_c{k}.mp4'
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+hp); pg.wait_for_timeout(300); pg.evaluate(f'setCfg({json.dumps(cfg)})'); pg.wait_for_timeout(250)
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-r','30',out],stdin=subprocess.PIPE)
        last=None
        for i in range(a,b):
            pg.evaluate(f'render({i/30:.4f})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=93))
        ff.stdin.close(); ff.wait(); br.close()
    return out
def fai(nome,cfg,total,audio=(),workers=3,fade=0.0):
    """audio: lista (inizio, percorso_wav, gain, tipo) tipo 'voce' (dissolvenze 20/40 ms) o 'suono'"""
    cfg=dict(cfg); sig=hashlib.md5(json.dumps([cfg,total,[(a[0],os.path.basename(a[1])) for a in audio]],sort_keys=True).encode()).hexdigest()[:10]
    final=f'{O}/{nome}.mp4'; mark=f'{O}/{nome}.sig'
    if os.path.exists(final) and os.path.exists(mark) and open(mark).read()==sig: return final
    open(f'{O}/{nome}.html','w').write(html_per(cfg))
    N=int(round(total*30)); step=(N+workers-1)//workers
    jobs=[(nome,cfg,i*step,min(N,(i+1)*step),i) for i in range(workers) if i*step<N]
    with Pool(len(jobs)) as pool: chunks=pool.map(_chunk,jobs)
    open(f'{O}/{nome}_l.txt','w').write(''.join(f"file '{c}'\n" for c in chunks))
    vid=f'{O}/{nome}_v.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{O}/{nome}_l.txt','-c','copy',vid],check=True)
    ins=[];fl=[];k=0
    for st,p,g,tipo in audio:
        ins+=['-i',p]; d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
        f=f'[{k+1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}'
        if tipo=='voce': f+=f',afade=t=in:d=0.03,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04'
        f+=f',adelay={int(st*1000)}|{int(st*1000)}[a{k}]'; fl.append(f); k+=1
    if k:
        fc=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(k))+f'amix=inputs={k}:normalize=0:dropout_transition=0,apad,atrim=0:{total:.3f},afade=t=in:d=0.1,afade=t=out:st={total-0.25:.3f}:d=0.25[a]'
    else: fc=f'anullsrc=r=48000:cl=stereo,atrim=0:{total:.3f}[a]'
    cmd=['ffmpeg','-v','error','-y','-i',vid]+ins+['-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{total:.3f}',final]
    subprocess.run(cmd,check=True)
    for c in chunks: os.remove(c)
    os.remove(vid); open(mark,'w').write(sig); return final
