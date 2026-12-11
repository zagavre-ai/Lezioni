import sys,json,os,subprocess
sys.path.insert(0,'/tmp/w/build')
from lib import *
def render(html,P,dur,out,audio=(),fps=30,still=None):
    """html: file; P: dict passato come window.P; audio: [(wav,t,gain_db)]; still: se dato, un solo fotogramma a quel tempo"""
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.add_init_script('window.P='+json.dumps(P))
        pg.goto('file://'+os.path.abspath(html)); pg.wait_for_timeout(500)
        if still is not None:
            pg.evaluate(f'render({still})'); pg.screenshot(path=out); b.close(); return
        n=int(round(dur*fps)); vid=out.replace('.mp4','_m.mp4')
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',vid],stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f'render({i/fps})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=94))
        ff.stdin.close(); ff.wait(); b.close()
    ins=[];fl=[]
    for k,(w,t,g) in enumerate(audio):
        ins+=['-i',w]; ms=int(t*1000); d=durata(w)
        fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04,volume={g}dB,adelay={ms}|{ms}[a{k}]')
    if audio:
        fc=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(len(audio)))+f'amix=inputs={len(audio)}:normalize=0,apad,atrim=0:{dur:.3f}[a]'
        sh(['ffmpeg','-v','error','-y']+ins+['-i',vid,'-filter_complex',fc,'-map',f'{len(audio)}:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest',out])
    else:
        sh(['ffmpeg','-v','error','-y','-i',vid,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',f'{dur:.3f}','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k',out])
    os.remove(vid)
