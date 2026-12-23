import json,os,subprocess,html,re,shutil
from playwright.sync_api import sync_playwright
B='/work/build'; VOX=B+'/vox'; SND='/home/user/Lezioni/kit/suoni'
FONTS='''@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;color:#0B1530}'''
MAT="IDEAZIONE, PROGETTAZIONE E INDUSTRIALIZZAZIONE DEI PRODOTTI DI MODA"
PLACEHOLDER=set()
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def voce(nome,testo=None):
    """durata della voce; se manca crea un segnaposto muto"""
    f=f'{VOX}/{nome}.wav'
    if not os.path.exists(f):
        words=len((testo or 'xx xx xx').split()); d=max(1.0,words/2.5)
        subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',f'{d:.2f}','-c:a','pcm_s16le',f],check=True)
        PLACEHOLDER.add(nome)
    return dur(f)
def states(pg,D,wins,keyfn,prefix,transparent=False):
    seq=[];cache={}
    n=round(D*30)
    for f in range(n):
        t=f/30
        anim=any(a<=t<=b for a,b in wins)
        key=('a',f) if anim else ('s',)+tuple(keyfn(t))
        if key not in cache:
            fn=f'{B}/fg/{prefix}_{f:05d}.png'
            pg.evaluate(f"render({t})"); pg.screenshot(path=fn,omit_background=transparent); cache[key]=fn
        fn=cache[key]
        if seq and seq[-1][0]==fn: seq[-1][1]+=1
        else: seq.append([fn,1])
    return seq
def concat_list(seq,lst):
    with open(lst,'w') as f:
        for fn,n in seq: f.write(f"file '{fn}'\nduration {n/30:.5f}\n")
        f.write(f"file '{seq[-1][0]}'\n")
def render_html(htmlstr,D,steps,prefix,transparent=False,extra_wins=()):
    """steps=[[start,dur],...] ; ritorna lista concat"""
    open(f'{B}/pg_{prefix}.html','w').write(htmlstr)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto(f'file://{B}/pg_{prefix}.html'); pg.wait_for_timeout(300)
        pg.evaluate(f"setSteps({json.dumps(steps)},{D})")
        wins=[(0,0.5),(D-0.5,D)]+[(s-0.1,s+0.6) for s,d in steps]+[(s+d,s+d+0.35) for s,d in steps]+list(extra_wins)
        keyfn=lambda t:[ (s<=t<s+d+0.3) for s,d in steps]+[sum(1 for s,d in steps if t>=s)]
        seq=states(pg,D,wins,keyfn,prefix,transparent); br.close()
    lst=f'{B}/fg/{prefix}.txt'; concat_list(seq,lst); return lst
def bg_blue(): return B+'/bg_blue.mp4'
def mux(lst,D,audio_items,out,bg=None,fade=True,overlay=None):
    """lst: concat png (fg); audio_items: [(file,start_s,gain)] ; bg: video loop blu o None (bianco)"""
    ins=[];fl=[]
    inputs=['-f','concat','-safe','0','-i',lst]
    idx=1
    if bg: inputs=['-stream_loop','-1','-i',bg]+inputs; fgi=1; idx=2
    else: fgi=0; idx=1
    k=0
    for f,s,g in audio_items:
        inputs+=['-i',f]; fl.append(f"[{idx+k}:a]aresample=48000,pan=stereo|c0=c0|c1=c0,volume={g},adelay={int(s*1000)}|{int(s*1000)}[a{k}]"); k+=1
    vf=(f"[0:v]fps=30,scale=1920:1080[b];[{fgi}:v]fps=30,format=rgba[f];[b][f]overlay=format=auto,format=yuv420p" if bg else f"[{fgi}:v]fps=30,format=yuv420p")
    if fade: vf+=f",fade=t=in:st=0:d=0.3,fade=t=out:st={D-0.3:.3f}:d=0.3"
    vf+="[V]"
    if k: fa=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(k))+f"amix=inputs={k}:normalize=0,apad,atrim=0:{D},afade=t=in:d=0.02,afade=t=out:st={D-0.03:.3f}:d=0.03[A]"
    else: fa=f"anullsrc=r=48000:cl=stereo,atrim=0:{D}[A]"
    fc=vf+';'+fa
    subprocess.run(['ffmpeg','-v','error','-y']+inputs+['-filter_complex',fc,'-map','[V]','-map','[A]','-t',f'{D}','-c:v','libx264','-crf','17','-preset','veryfast','-c:a','aac','-b:a','192k','-ar','48000',out],check=True)
