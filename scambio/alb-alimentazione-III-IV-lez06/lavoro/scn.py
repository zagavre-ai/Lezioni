import os, json, subprocess, shutil, math
import slide
def sh(c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-1000:]); raise SystemExit(1)
    return r
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def render_scene(html, total, windows, out, tag):
    """html: pagina con render(t). windows: [(a,b)] intervalli con animazione (tutti i fotogrammi); fuori: fotogramma fermo."""
    d=f'/tmp/claude-0/s/579334707190/scratchpad/prod/fr_{tag}'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    f=d+'/p.html'; open(f,'w').write(html)
    p=slide.pg(); p.goto('file://'+f); p.wait_for_timeout(300)
    n=int(round(total*30)); frames=[]; last=None
    def act(t): return any(a<=t<=b for a,b in windows)
    k=0; lst=[]
    i=0
    while i<n:
        t=i/30
        if act(t):
            p.evaluate(f'render({t})'); fn=f'{d}/{k:05d}.png'; p.screenshot(path=fn); lst.append([fn,1/30]); k+=1; i+=1
        else:
            j=i
            while j<n and not act(j/30): j+=1
            p.evaluate(f'render({t})'); fn=f'{d}/{k:05d}.png'; p.screenshot(path=fn); lst.append([fn,(j-i)/30]); k+=1; i=j
    with open(d+'/l.txt','w') as fh:
        for fn,du in lst: fh.write(f"file '{fn}'\nduration {du:.5f}\n")
        fh.write(f"file '{lst[-1][0]}'\n")
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',d+'/l.txt','-vf','fps=30,format=yuv420p','-t',f'{total:.3f}','-c:v','libx264','-preset','ultrafast','-crf','14',out])
    shutil.rmtree(d,ignore_errors=True)
def mux(video, audios, out, total):
    """audios: [(t_start, wav, volume)] -> aac 48k, dissolvenze 30 ms"""
    ins=[];fl=[]
    for k,(t,w,v) in enumerate(audios):
        ins+=['-i',w]; d=dur(w)
        fl.append(f'[{k+1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={v},afade=t=in:d=0.03,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04,adelay={int(t*1000)}|{int(t*1000)}[a{k}]')
    if audios:
        fc=';'.join(fl)+';'+''.join(f'[a{k}]' for k in range(len(audios)))+f'amix=inputs={len(audios)}:normalize=0:dropout_transition=0,apad,atrim=0:{total:.3f}[a]'
        sh(['ffmpeg','-v','error','-y','-i',video]+ins+['-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{total:.3f}',out])
    else:
        sh(['ffmpeg','-v','error','-y','-i',video,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{total:.3f}',out])
