# -*- coding: utf-8 -*-
import json,os,subprocess
from playwright.sync_api import sync_playwright
SU='/home/user/Lezioni/kit/suoni/'
def fai(pgw,html,spec,ev,dur,out,blue=True,voci=(),jingle=None,fadecol='white',bed=True,tag=None,lastpng=None,pages=None):
    d=out[:-4]+'_f'; os.makedirs(d,exist_ok=True)
    pgw.goto('file:///work/build/html/'+html); pgw.evaluate('s=>(window.setScene||window.setMap)(s)',spec); pgw.wait_for_timeout(300)
    if pages:
        for k,tp in enumerate(pages):
            pgw.evaluate(f'render({tp})')
            if blue: pgw.evaluate("document.documentElement.style.background='linear-gradient(135deg,#0B1530,#1E4A99 50%,#0B1530)'")
            pgw.screenshot(path=lastpng[:-4]+f'_{k+1}.png',omit_background=False)
        if os.environ.get('SOLO_PAGINE'): return
    ev=sorted(set([0.0]+[round(e,3) for e in ev if 0<=e<dur]))
    def shot(t,n):
        pgw.evaluate(f'render({t})'); f=f'{d}/{n}.png'; pgw.screenshot(path=f,omit_background=blue); return f
    fs=[]
    for k,e in enumerate(ev):
        for j in range(10):
            t=e+j/30
            if k+1<len(ev) and t>=ev[k+1]: break
            fs.append((t,shot(t,f'e{k}_{j}')))
        t=e+0.34
        if (k+1>=len(ev) or t<ev[k+1]): fs.append((t,shot(t,f'e{k}_h')))
    with open(f'{d}/l.txt','w') as L:
        for i,(t,f) in enumerate(fs):
            tn=fs[i+1][0] if i+1<len(fs) else dur
            L.write(f"file '{f}'\nduration {max(tn-t,1/60):.5f}\n")
        L.write(f"file '{fs[-1][1]}'\n")
    if lastpng: 
        pgw.evaluate(f'render({dur-0.1})')
        if blue: pgw.evaluate("document.documentElement.style.background='linear-gradient(135deg,#0B1530,#1E4A99 50%,#0B1530)'")
        pgw.screenshot(path=lastpng,omit_background=False)
    ins=['-f','concat','-safe','0','-i',f'{d}/l.txt']
    if blue: ins+=['-f','lavfi','-i',f'gradients=s=1920x1080:d={dur}:c0=0B1530:c1=1E4A99:c2=0B1530:nb_colors=3:speed=0.04:x0=0:y0=0:x1=1920:y1=1080:rate=30']
    n0=2 if blue else 1
    aud=[];fl=[]
    for k,(w,st) in enumerate(voci):
        ins+=['-i',w]; fl.append(f'[{n0+k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,adelay={int(st*1000)}:all=1[v{k}]'); aud.append(f'[v{k}]')
    k=len(voci)
    for (w,st,vol) in ([(SU+'trans.wav',0,0.5)]+([(jingle[0],jingle[1],1.0)] if jingle else [])):
        ins+=['-i',w]; fl.append(f'[{n0+k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},adelay={int(st*1000)}:all=1[v{k}]'); aud.append(f'[v{k}]'); k+=1
    if bed:
        ins+=['-f','lavfi','-i',f"aevalsrc='0.012*(sin(2*PI*110*t)+0.7*sin(2*PI*165*t)+0.5*sin(2*PI*220*t)+0.3*sin(2*PI*330*t))*(0.65+0.35*sin(2*PI*0.1*t))|0.012*(sin(2*PI*110.5*t)+0.7*sin(2*PI*164.5*t)+0.5*sin(2*PI*221*t)+0.3*sin(2*PI*329*t))*(0.65+0.35*sin(2*PI*0.1*t))':s=48000:d={dur}"]
        fl.append(f'[{n0+k}:a]aformat=channel_layouts=stereo,afade=t=in:d=0.5,afade=t=out:st={dur-0.7:.2f}:d=0.7[v{k}]'); aud.append(f'[v{k}]'); k+=1
    fl.append(''.join(aud)+f'amix=inputs={len(aud)}:normalize=0:duration=longest,atrim=0:{dur},aresample=48000[a]')
    fade=f'fade=t=in:st=0:d=0.35:color={fadecol},fade=t=out:st={dur-0.35:.2f}:d=0.35:color={fadecol}'
    vf=(f'[1:v]format=yuv420p[b];[b][0:v]overlay=shortest=1,format=yuv420p,{fade}[v]' if blue else f'[0:v]format=yuv420p,{fade}[v]')
    open(f'{d}/fc.txt','w').write(';'.join([vf]+fl))
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex_script',f'{d}/fc.txt','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{dur:.3f}',out],check=True)
    import shutil; shutil.rmtree(d)
