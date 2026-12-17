# motore: scena HTML con render(t) -> mp4 muto (dedupe dei fotogrammi uguali)
import json,subprocess,os,hashlib
from playwright.sync_api import sync_playwright
CHROME='/opt/pw-browsers/chromium'
SIG_JS="""()=>{let s='';for(const e of document.querySelectorAll('[style],.on,.ok,.no')){s+=e.id+'|'+e.className+'|'+e.getAttribute('style')+';'};return s}"""
def render_scene(html, total, out, fps=30, crf=14, pre=None, transparent=False):
    """html: percorso file. render(t) deve esistere. total in secondi. out: mp4 muto."""
    n=int(round(total*fps))
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=CHROME,args=['--no-sandbox','--font-render-hinting=none'])
        pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+html); pg.wait_for_timeout(600)
        if pre: pg.evaluate(pre)
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-i','-','-c:v','libx264','-preset','veryfast','-crf',str(crf),'-pix_fmt','yuv420p','-r',str(fps),out],stdin=subprocess.PIPE)
        last=None;buf=None;shots=0
        for i in range(n):
            pg.evaluate(f'render({i/fps:.4f})')
            sg=pg.evaluate(SIG_JS)
            if sg!=last:
                buf=pg.screenshot(type='jpeg',quality=95); last=sg; shots+=1
            ff.stdin.write(buf)
        ff.stdin.close(); ff.wait(); br.close()
    return n,shots
def dur(path):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path],capture_output=True,text=True).stdout)
def mix_audio(items, total, out_wav):
    """items: [(file, t_start, gain_db, kind)] -> wav 48k stereo lungo total; fade 30ms ai bordi per le voci"""
    ins=[];fl=[]
    for k,(f,t,g,fade) in enumerate(items):
        d=dur(f); ins+=['-i',f]
        ch=f'[{k}:a]aresample=48000,pan=stereo|c0=c0|c1=c0' if False else f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo'
        if fade: ch+=f',afade=t=in:d=0.03,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04'
        ch+=f',volume={g}dB,adelay={int(t*1000)}|{int(t*1000)}[a{k}]'
        fl.append(ch)
    if not items:
        subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',str(total),out_wav],check=True); return
    fc=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(len(items)))+f'amix=inputs={len(items)}:normalize=0:duration=longest,apad=whole_dur={total},atrim=0:{total}[a]'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',fc,'-map','[a]','-ar','48000','-ac','2',out_wav],check=True)
def mux(video,wav,out,fadeout=0.3,fadein=0.3,total=None,crf=14):
    total=total or dur(video)
    vf=f"fade=t=in:st=0:d={fadein},fade=t=out:st={max(0,total-fadeout):.3f}:d={fadeout}"
    subprocess.run(['ffmpeg','-v','error','-y','-i',video,'-i',wav,'-vf',vf,'-c:v','libx264','-preset','veryfast','-crf',str(crf),'-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','256k','-ar','48000','-shortest',out],check=True)
