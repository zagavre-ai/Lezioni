# scena2.py: rende scene.html (modalita') in mp4 con voci e suoni. Le voci mancanti diventano silenzi stimati (segnaposto).
import json,subprocess,os,io,sys
from playwright.sync_api import sync_playwright
W='/home/user/work/'; VOX=W+'vox/'   # vox/NOME.wav (voci Kore dalla master)
KIT='/home/user/Lezioni/kit/suoni/'
def dur(v):
    f=VOX+v+'.wav'
    if os.path.exists(f):
        return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    return None
def stima(txt): return max(2.0,len(txt.split())/2.45)
def fai(props,voci,out,lead=1.0,gap=0.6,coda=1.2,fixed=None,suoni=(),fps=20,testi=None):
    """voci: lista di nomi; testi: dict nome->testo per stimare i segnaposto. fixed: durata fissa (titolo/quiz). suoni: [(file,at)]"""
    steps=[];t=lead;ph=False
    for v in voci:
        d=dur(v)
        if d is None: d=stima((testi or {}).get(v,'')); ph=True
        steps.append([round(t,3),d,v]); t+=d+gap
    tot=fixed if fixed else t-gap+coda
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+W+'sc/scene.html'); pg.evaluate("Promise.all(['40px Fig','40px FigS','40px FigB','40px Bri'].map(f=>document.fonts.load(f))).then(()=>1)"); pg.wait_for_timeout(300)
        pg.evaluate("([p,s])=>init(p,s)",[props,[[s[0],s[1]] for s in steps]])
        vid=out.replace('.mp4','_m.mp4')
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-i','-','-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17',vid],stdin=subprocess.PIPE)
        for i in range(int(tot*fps)):
            pg.evaluate(f"render({i/fps})"); ff.stdin.write(pg.screenshot(type='jpeg',quality=93))
        ff.stdin.close(); ff.wait(); br.close()
    ins=[];fl=[];k=0
    for st,d,v in steps:
        f=VOX+v+'.wav'
        if os.path.exists(f):
            ins+=['-i',f]; fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04,adelay={int(st*1000)}|{int(st*1000)}[a{k}]'); k+=1
    for f,at in suoni:
        ins+=['-i',f]; fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(at*1000)}|{int(at*1000)}[a{k}]'); k+=1
    ins+=['-f','lavfi','-t',f'{tot:.3f}','-i','anullsrc=r=48000:cl=stereo']
    fl.append(f'[{k}:a]anull[a{k}]'); k+=1
    fc=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(k))+f'amix=inputs={k}:normalize=0:duration=first,atrim=0:{tot:.3f}[a]'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-i',vid,'-filter_complex',fc,'-map',f'{k}:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest',out],check=True)
    os.remove(vid); json.dump({'steps':steps,'dur':tot,'segnaposto':ph},open(out.replace('.mp4','.json'),'w'))
    return tot,ph
